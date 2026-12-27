"""Check the two-layer tests on R from stem 201 and add the grade inequalities."""
from collections import defaultdict
import json
from pathlib import Path
import sys
import tempfile

HERE = Path(__file__).resolve().parent


def add(rows, model):
    extra, ends, acc = (model[name] for name in ('extra', 'ends', 'acc'))
    extra(rows, 'R on the last unit at 13', -2, ['z12'],
          (-1, ['a14', 'I13', 'I14']))
    extra(rows, 'joint R from 13 and 14', -5, ['z12'],
          (-1, ['a13', 'a14', 'I13', 'I14']))
    extra(rows, 'R on the fourth unit at 16', -3, (-1, ['a17', 'I16']))
    extra(rows, 'joint R at 16 and 17', -4, (-1, ['a16', 'a17', 'I16']))
    for s, rank in [(15, 2), (18, 3), (19, 3), (30, 1), (32, 1)]:
        terms = ends(s) + [f'a{s}', f'i{s}']
        if s != 32:
            terms.append(f'I{s}')
        extra(rows, f'R from stem 201 at {s}', -rank, (-1, terms))
    for s in range(12, 20):
        start = s + (4 if s >= 18 else 2)
        extra(rows, f'separate incoming sources {s} to 19 and 30', -6,
              acc('I', s, 19) + ['I30'], (-1, acc('i', start, 37)))
    extra(rows, 'only remaining target from 30', 0, ['I30'], (-1, ['i34']))


def add_late(rows, model):
    """Charge d7 at 26 at both ends, including its source in ker R."""
    extra, ends = model['extra'], model['ends']
    extra(rows, 'seventh differential out of grade 19', -1, (-1, ['I19']))
    extra(rows, 'seventh differential into grade 26', -2, (-1, ['i26']))
    extra(rows, 'noncycle in the kernel of R at grade 19', -4,
          (-1, ['a19', 'i19', 'I19'] + ends(19)))


def add28(rows, model):
    """Charge the sixth differential at 22 and eliminate the loss from 30."""
    extra = model['extra']
    extra(rows, 'sixth differential out of grade 22', -1, (-1, ['z22']))
    extra(rows, 'no further images from 30', 0, ['I30'])


def add30(rows, model):
    """Charge a fourth independent incoming direction at X30."""
    extra, acc = model['extra'], model['acc']
    extra(rows, 'fourth image in grade 30', -1, (-1, ['i30']))
    for s in range(12, 20):
        start = s + (4 if s >= 18 else 2)
        extra(rows, f'seven later images separate from {s} through 19', -7,
              acc('I', s, 19), (-1, acc('i', start, 37)))


def add_nu20(rows, model):
    """Test the top class on the nu cone in two relative towers."""
    extra, ends = model['extra'], model['ends']
    e19 = ends(19) + ['i19']
    extra(rows, 'third nu test at 20', 4, e19, (-1, ['I12']))
    extra(rows, 'three nu tests at 20 together', 6, e19 + ends(18) + ['i18'],
          (-1, ['I12', 'I13']))


def add_sigma20(rows, model):
    """Remove the grade-14 top using the lift of D14[32]."""
    extra, ends = model['extra'], model['ends']
    extra(rows, 'three nu tests after the Moore comparison', 5,
          ends(18) + ends(19) + ['i18', 'i19'], (-1, ['I12', 'I13']))


def add_sigma12(rows, model):
    """Remove the remaining ambiguity from grade 12 in the nu tests."""
    for s, bound in [(18, 2), (19, 3)]:
        model['extra'](rows, f'absolute nu tests on doubles at {s}', bound,
                       model['ends'](s) + [f'i{s}'])


# Source grade, zero-based column, target test mask and value.
TESTS = [(13, 5, 4, 1), (16, 3, 1, 0), (16, 3, 10, 0), (16, 3, 48, 0)]


def mixed(L, directory):
    # Use the signed relation with a fresh independent variable for every
    # ordinary secondary entry. Both shifted copies use the same dictionary.
    assert L.U is L.M
    L.U.clear()
    sums = json.loads((HERE / 'mixed.json').read_text())
    obligations = []
    for terms, (s, i, mask, target) in zip(sums, TESTS, strict=True):
        residual = {L.h((201, s+1, j), (201, s, i)) for j in L.bits(mask)}
        if target:
            residual.add(0)
        for n, t, d, k, j, a in terms:
            x, y = (n, t, k), (n+d-1, t+2, j)
            assert 196 <= n <= 201 and 12 <= t <= 16 and 1 <= d <= 5
            assert n+d <= 204 and 0 <= a < len(L.A.base[d])
            assert x in L.P[n, t] and y in L.Q[y[:2]]
            residual.symmetric_difference_update(L.mixed(y, x)[a])
        by_parameter = defaultdict(set)
        for v in residual:
            assert 0 <= v < L.HBASE
            a, b = divmod(v, L.envelope)
            assert a < 20000
            if b in L.unknown:
                tag, key = L.unknown[b]
                assert tag == 'u'
                by_parameter[a].add(key)
            else:
                assert b < 20000 and not a
                by_parameter[b].add((-1, 0, 0, 0, 0, 0))
        for p, coeff in sorted(by_parameter.items()):
            obligations.append((s, mask, p, sorted(coeff)))
    with (directory / 'mixed.inc').open('w') as f:
        for s, mask, p, coeff in obligations:
            terms = ','.join('{' + ','.join(map(str, x)) + '}' for x in coeff)
            print('{', s, ',', mask, ',', p, ',{', terms, '}},', file=f)


def columns(chart):
    _, dims = chart.primary()
    assert all(not dims.get((201, s), 0) for s in range(12))
    assert dims[201, 12] == 2
    assert chart.nu(200, 18) == [0, 1, 1, 0, 0]
    assert chart.nu(200, 19) == [4, 0, 0, 0, 24]
    assert [chart.hidden(200, 18, 4, x) for x in (1, 8, 16)] == [{}, {}, {0: 3}]
    # The two successive sigma products on a class starting at U(189,17).
    assert chart.sig(189, 17) == [0, 0, 0]
    assert chart.P.dim[197, 17] == 8
    for x in (1, 2, 4):
        assert chart.hidden(189, 17, 8, x) == {}
    assert chart.sig(189, 18) == [0, 0, 0, 0, 0, 2, 0, 0]
    assert chart.sig(196, 19) == [24, 0]
    assert not any(chart.d(197, 17))
    print('PASS three hidden sigma products and both indeterminacies', flush=True)

    assert chart.r(201, 13) == [16, 16, 4, 0, 0, 0]
    assert chart.r(201, 14) == [67, 56, 0, 0, 0, 0, 0]
    assert chart.r(201, 15) == [276, 40, 256, 0, 256]
    assert chart.r(201, 16) == [1, 0, 2, 4, 0]
    assert chart.r(201, 17) == [0, 112, 0]
    assert chart.r(201, 18) == [17, 0, 24, 16, 0, 0, 0, 0]
    assert chart.r(201, 19) == [0, 8, 8, 0, 8]
    for s in (13, 16, 17, 18, 19):
        assert not any(chart.d(201, s))
    assert chart.d(201, 14) == [0, 0, 0, 0, 4, 0, 0]
    assert chart.d(201, 15) == [10, 0, 0, 0, 0]
    assert not chart.equal3(201, 13) and not chart.equal3(201, 18)
    assert chart.equal3(201, 14) == {8: {1251: 4, 0: 64}}
    assert set(chart.D(201, 16, 8).values()) <= {4}
    assert chart.equal3(201, 19) == {1: {0: 4}}
    assert not any(chart.Q(201, 13, 1))
    assert not any(chart.Q(200, 16, 1))
    assert not any(chart.Q(201, 16, 1)[3:])

    # For the two high grades project only the required columns.
    u = chart.u
    for s in (30, 32):
        assert u.fixed([chart.R.mat(201, s)[2]]) == [4]
        assert u.fixed([u.u.m[201, s, 0][2]]) == [0]
    for s, allowed in [(12, [2, 8, 32]), (28, [64]), (30, [13, 8, 64, 256])]:
        d = u.u.m[201, s, 0]
        for p in u.points(u.symbols(d)):
            assert set(u.evaluate(d, p)) <= chart.span(allowed)

    # Read through the paid boundaries with p1251=1. A sum of 34
    # with 4 is denoted by 38. Only these two cosets can occur.
    tests = (1, 10, 48, 16)
    allowed = {v for v in range(128)
               if tuple(chart.parity(v, j) for j in tests) == (0, 1, 1, 0)}
    assert allowed == {x ^ b for x in (34, 38) for b in chart.span([10, 68])}


def main(archive):
    if not __debug__:
        raise RuntimeError('Use assertions')
    sys.path.insert(0, str(archive / 'bockstein_20261214'))
    sys.argv = ['', 'r16', '-1', '0', '8', '180', '203', '12', '27']
    import left_hidden as L
    sys.path.insert(0, str(archive / 'bounds_20261220/proofs'))
    sys.argv = ['', str(archive)]
    import chartcalc as chart
    sys.path.insert(0, str(HERE.parent / '41-incoming37'))
    import high_driver
    from primary214 import install
    from milnor import Algebra, bits

    columns(chart)
    algebra = Algebra(22)
    coords, dims = chart.primary()
    install(coords, dims, algebra)
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp)
        mixed(L, path)
        (path / 'check.hpp').write_bytes((HERE / 'check.hpp').read_bytes())
        with (path / 'input').open('w') as f:
            high_driver.tables(f, algebra)
            vertices = sorted((s, n, v) for (n, s), v in dims.items()
                              if 178 <= n <= 208 and 10 <= s <= 22 and v)
            print(len(vertices), file=f)
            for s, n, v in vertices:
                print(n, s, v, file=f)
            edges = defaultdict(int)
            for (n, s, d, i, k), mask in coords.items():
                if n >= 178 and n+d-1 <= 208 and 10 <= s < 22:
                    assert 1 <= d <= 21
                    for j in bits(mask):
                        edges[n, s, i, n+d-1, j] |= 1 << k
            print(len(edges), file=f)
            for key, v in sorted(edges.items()):
                print(*key, v, file=f)
            print(-1, -1, file=f)
        high_driver.run(path / 'input', path / 'check.hpp', stems=(178, 208),
                        grades=(10, 22), widths=(18, 17, 14), max_gap=3)


if __name__ == '__main__':
    main(Path(sys.argv[1]).resolve())
