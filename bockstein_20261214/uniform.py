"""Exact simultaneous rank ranges on a containing family of Moore-source E3 data."""
from collections import Counter
from itertools import product
import argparse
import hashlib
import json

from binary import bits, rank, compose, kernel, apply
from moore import Moore, evaluate, symbols
from family import source_constraints, restrict
from source_data import Family, CERT, DATA


def points(mask):
    a = mask
    while True:
        yield a | 1
        if not a:
            break
        a = (a-1) & mask


def columns(point, maps):
    return [evaluate(mat, point) for mat in maps]


def quotient_rank(d, beta, incoming):
    return rank(incoming + compose(beta, kernel(d))) - rank(incoming)


def local(moore, s):
    maps = [moore.differential(n,t) for t in (s,s-2) for n in (200,201)]
    mask = 0
    for m in maps:
        mask |= symbols(m)
    into, out = moore.beta(201,s), moore.beta(200,s)

    def calculation(point):
        d, dplus, bminus, b = columns(point, maps)
        assert not any(compose(d,b))
        dim = len(d) - rank(d) - rank(b)
        ri = quotient_rank(dplus, into, b)
        ro = quotient_rank(d, out, bminus)
        assert ri + ro <= dim
        return dim, ri, ro, dim-ri-ro

    return mask, {p:calculation(p) for p in points(mask)}


def group_ranges(local_values, fs, guard=0):
    # Connected components have disjoint support in the free coordinates.
    components = []
    for s in fs:
        mask = local_values[s][0] & ~guard
        filters = [s]
        disjoint = []
        for old, other in components:
            if mask & old:
                mask |= old
                filters += other
            else:
                disjoint.append((old,other))
        components = disjoint + [(mask, sorted(filters))]
    minima = [[0,1] for _ in range(4)]
    maxima = [[0,1] for _ in range(4)]
    receipt = []
    for mask, filters in components:
        assert mask.bit_count() < 24, ('split component',filters)
        results = {}
        counts = Counter()
        for point in points(mask):
            contributions = [local_values[s][1][(point & local_values[s][0]) | 1] for s in filters]
            contribution = tuple(map(sum, zip(*contributions)))
            counts[contribution] += 1
            results[contribution] = point
        for i in range(4):
            for agg, op in ((minima,min), (maxima,max)):
                selected = op(results, key=lambda x:x[i])
                agg[i][0] += selected[i]
                agg[i][1] |= results[selected]
        receipt.append(dict(filtrations=filters, bits=list(bits(mask)),
                            assignments=sum(counts.values()), distinct_totals=len(counts)))
    for agg in [minima,maxima]:
        for j,(v,p) in enumerate(agg):
            assert sum(local_values[s][1][(p & local_values[s][0]) | 1][j] for s in fs) == v
    return dict(components=receipt,
                ranges=[[a[0], b[0]] for a,b in zip(minima,maxima)],
                extremizers_reduced_point_hex=[[hex(a[1]),hex(b[1])] for a,b in zip(minima,maxima)])


def details(m, point, fs):
    p = m.at(point)
    data = []
    for s in fs:
        cells = []
        for n in range(199,202):
            space = p.space(n,s)
            cells.append(dict(n=n, h_kernel=m.bottom(n,s), h_cokernel=m.top(n,s).reps,
                              d2=p.d2(n,s), incoming_d2=p.d2(n+1,s-2),
                              E3_basis=space.reps, E3_boundaries=space.boundaries,
                              k=p.k(n,s), j_from_next=p.j(n+1,s)))
        incoming = p.beta(201,s)
        outgoing = p.beta(200,s)
        assert not any(compose(outgoing,incoming))
        data.append(dict(s=s,spaces=cells, beta_in=incoming,beta_out=outgoing))
    return data


def run(file=DATA, last=32, name='uniform'):
    data = Family(file)
    constraints, square_rank = source_constraints(Moore(data))
    point = constraints.extend()
    assert data.columns(201,30,0,point) in ([269,8,0,320,0],[77,8,0,320,0])
    moore = Moore(restrict(data,constraints))
    results, rows = {}, []
    for s in range(12,last+1):
        mask, table = local(moore,s)
        results[s] = mask,table
        bounds = [[min(x),max(x)] for x in zip(*table.values())]
        row = dict(s=s, E2_rank=rank(moore.beta(200,s)), assignment_1=table[1],
                   uniform_ranges=bounds, bits=list(bits(mask)), assignments=len(table),
                   counts=[[*values,count] for values,count in sorted(Counter(table.values()).items())])
        rows.append(row)
        print(s,row['E2_rank'],bounds,len(table))
    # The additional zero guards define the no-extra-loss branch at the two ordinary
    # maps based at filtration 12. This is a separate conditional subfamily.
    guard = symbols(data.m[200,12,0]) | symbols(data.m[201,12,0])
    assert not any(data.columns(200,12,0) + data.columns(201,12,0))
    delta = data.m[200,15,0][7][3]
    assert delta.bit_count() == 1 and delta > 1
    groups = {}
    for lo,hi in sorted({(14,24),(12,26),(12,32),(12,last)}):
        for label,mask in [('full',0), ('guard12',guard), ('guard12_delta0',guard|delta)]:
            group = group_ranges(results, range(lo,hi+1),mask)
            group['E2_rank'] = sum(row['E2_rank'] for row in rows if lo<=row['s']<=hi)
            groups[f'{lo}-{hi}_{label}'] = group
            print(lo,hi,label,group['E2_rank'],group['ranges'])
    obj = dict(conditional_scope='Exact extrema on this necessary family. No geometric realization assumed.',
               source_sha256=hashlib.sha256(file.read_bytes()).hexdigest(),
               ordinary_and_Moore_square_rank=square_rank, equations=constraints.homogeneous(),
               point_before_reduction=hex(point), ordering=['E3_M_200','beta_in','beta_out','beta_homology'],
               rows=rows,groups=groups,selected_matrices=details(moore,1,range(12,last+1)))
    (CERT / (name+'.json')).write_text(json.dumps(obj,indent=1)+'\n')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    run()
