"""Audit the saved 12-dimensional result by ranks in the unquotiented cell space."""
import hashlib
import json
from functools import cache
from binary import apply, compose, rank, units, kernel, Solver
from inputs import ROOT, CERT, SNAPSHOT


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_span(dimension, basis):
    assert all(x < 1 << dimension for x in basis)
    assert rank(basis) == len(basis)


def replay():
    snap = ROOT / SNAPSHOT
    raw_path = snap / 'beta_homology_raw.json'
    raw = json.loads(raw_path.read_text())
    saved = json.loads((snap / 'beta_homology_result.json').read_text())
    assert digest(raw_path) == saved['raw_sha256']
    assert not saved['failures']
    for name, sha in raw['input_sha256'].items():
        assert digest(ROOT / 'work' / name) == sha
    h0 = raw['primary_h0']
    secondary = raw['secondary_maps']
    for m in secondary.values():
        assert m['constant_columns'] == [
            sum(1 << k for k, e in enumerate(col) if [] in e) for col in m['affine_entries']
        ]

    def dimensions(n, s):
        obj = raw['Moore_E2_spaces'][f'{n},{s}']
        return obj['raw_bottom_dimension'], obj['raw_top_dimension']

    def h(n, s):
        return h0[f'{n},{s}']['columns']

    def d(n, s, t=0):
        return secondary[f'{n},{s},{t}']['constant_columns']

    # Use ambient V_n + V_(n+1), without choosing a quotient basis.
    @cache
    def cells(n, s):
        a, b = dimensions(n, s)
        cycles = kernel(h(n, s)) + [1 << (a + k) for k in range(b)]
        relations = [x << a for x in h(n + 1, s - 1)]
        obj = raw['Moore_E2_spaces'][f'{n},{s}']
        reference = obj['bottom_kernel_basis'] + [x << a for x in obj['top_quotient_representatives']]
        assert rank(relations + reference + cycles) == len(cycles)
        assert rank(relations + reference) == rank(relations) + len(reference) == len(cycles)
        assert rank(obj['top_primary_boundary_basis'] + h(n+1, s-1)) == rank(relations)
        assert rank(obj['top_primary_boundary_basis']) == rank(relations)
        assert len(reference) == obj['dimension']
        return cycles, relations, reference

    def differential(n, s, value):
        a = dimensions(n, s)[0]
        b = dimensions(n - 1, s + 2)[0]
        x = value & ((1 << a) - 1)
        y = value >> a
        return apply(d(n, s), x) | ((apply(d(n, s, 1), x) ^ apply(d(n + 1, s), y)) << b)

    def beta(n, s, value):
        return (value & ((1 << dimensions(n, s)[0]) - 1)) << dimensions(n-1, s)[0]

    counts = {}
    for group, op, step in [('Moore_d2_maps', differential, 2), ('beta_maps', beta, 0)]:
        counts[group] = 0
        for matrix in raw[group].values():
            n, s = matrix['source']
            assert matrix['target'] == [n-1, s+step]
            cyc, rel, ref = cells(n, s)
            dst, mod, rep = cells(n-1, s+step)
            tests = Solver(mod)
            assert (len(ref), len(rep)) == (matrix['source_dimension'], matrix['target_dimension'])
            assert all(tests.contains(op(n, s, v)) for v in rel)
            for v, w in zip(ref, matrix['columns'], strict=True):
                assert tests.contains(op(n, s, v) ^ apply(rep, w))
                counts[group] += 1

    @cache
    def e3(n, s):
        cyc, rel, base = cells(n, s)
        # im d2 plus primary ambiguity
        incoming = rel + [differential(n+1, s-2, z) for z in cells(n+1, s-2)[0]]
        image = [differential(n, s, z) for z in cyc]
        target_rel = cells(n-1, s+2)[1]
        assert rank(target_rel + [differential(n, s, b) for b in incoming]) == rank(target_rel)
        dim = len(cyc) - rank(incoming) - rank(image + target_rel) + rank(target_rel)
        obj = raw['Moore_E3_spaces'][f'{n},{s}']
        lifts = compose(base, obj['representatives'])
        assert dim == obj['dimension'] == len(lifts)
        assert rank(lifts + incoming) == rank(incoming) + dim
        assert rank(target_rel + [differential(n, s, v) for v in lifts]) == rank(target_rel)
        for key in ('boundaries', 'cycles'):
            exp = incoming + (lifts if key == 'cycles' else [])
            vals = rel + compose(base, obj[key])
            assert rank(exp) == rank(vals) == rank(exp + vals)
        return dim, lifts, incoming, image, target_rel

    # rank [d2;beta] modulo two independent relation spaces minus rank d2.
    def beta_rank(n, s, archived):
        dim, lifts, incoming, image, target_rel = e3(n, s)
        dest_dim, dest_lifts, dest_boundaries, *_ = e3(n-1, s)
        shift = sum(dimensions(n-1, s+2))
        stacked = [u | (beta(n, s, v) << shift)
                   for u, v in zip(image, cells(n, s)[0], strict=True)]
        joint = stacked + target_rel + [v << shift for v in dest_boundaries]
        r = rank(joint) - rank(image + target_rel) - rank(dest_boundaries)
        test = Solver(dest_boundaries)
        assert all(test.contains(beta(n, s, v)) for v in incoming)
        assert all(test.contains(beta(n, s, v) ^ apply(dest_lifts, w))
                   for v, w in zip(lifts, archived, strict=True))
        assert rank(archived) == r
        counts['E3_beta_columns'] = counts.get('E3_beta_columns', 0) + len(lifts)
        return r

    result = []
    assert [r['s'] for r in saved['rows']] == list(range(14, 25))
    for row in saved['rows']:
        s = row['s']
        a = row['beta_incoming_columns']
        b = row['beta_outgoing_columns']
        dim = e3(200, s)[0]
        assert (e3(201, s)[0], dim, e3(199, s)[0]) == (
            row['incoming_space_dimension'], row['middle_dimension'], row['outgoing_space_dimension'])
        ri, ro = beta_rank(201, s, a), beta_rank(200, s, b)
        assert (ri, ro) == (row['rank_incoming'], row['rank_outgoing'])
        assert not any(compose(b, a))
        z, i, q = row['kernel_basis'], row['image_basis'], row['beta_homology_basis']
        for part in (z, i, q):
            check_span(dim, part)
        assert len(z) == dim - ro and not any(compose(b, z))
        assert rank(i + a) == len(i) == ri
        assert len(q) == row['beta_homology_dimension'] == dim - ro - ri
        assert rank(i + q) == len(z) == rank(i + q + z)
        assert row['Moore_E2_lifts_of_homology_basis'] == compose(
            raw['Moore_E3_spaces'][f'200,{s}']['representatives'], q)
        result.append([s, dim, ri, ro, len(q)])
    totals = [sum(t) for t in list(zip(*result))[1:]]
    assert totals == [95, 39, 44, 12]
    assert totals == [saved['totals'][k] for k in ('middle_dimension','rank_incoming',
                                                 'rank_outgoing', 'beta_homology_dimension')]
    receipt = dict(verified_inputs=len(raw['input_sha256']), raw_sha256=digest(raw_path),
                   result_sha256=digest(snap/'beta_homology_result.json'),
                   method='ambient block ranks over F2 before quotienting either cell',
                   checks=counts, columns=['filtration', 'E3', 'incoming', 'outgoing', 'homology'],
                   rows=result, totals=totals, global_changes=[0,0,0,0])
    (CERT/'checkpoint.json').write_text(json.dumps(receipt, indent=2) + '\n')
    print('Independently audited', counts, totals)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    replay()
