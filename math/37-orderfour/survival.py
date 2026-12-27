"""Verify the page-five class in filtration 12 with python3 -B survival.py ARCHIVE."""
from functools import lru_cache
import gzip
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError('Enable assertions')

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / '25-prime2-filtration24'))
import fourth as f
from compress import A, Linear, atom, bits, chart, delta, dim, pair, path

data = json.loads(gzip.decompress((here / 'rows.json.gz').read_bytes()))


def equation(spec, difference, gauge):
    """One component of delta K + K delta, or of the signed secondary equation.

    The loop K has operation degree m-n, the track V has degree m+1-n.
    The earlier checker uses a narrower stem range.
    """
    n, s, d, i, j, k = spec
    shift = 0 if gauge else 1
    m = n+d-1-shift
    x, y = (n, s, i), (m, s+2+shift, j)
    assert 165 <= n and m <= 204-shift and 10 <= s <= 26-shift
    assert 0 <= i < dim[x[:2]] and 0 <= j < dim[y[:2]]
    assert 1 <= d <= 17+shift and 0 <= k < len(A.base[d])
    row = set()

    def allowed(u, v):
        return not difference or (delta(u, v) if gauge else path(u, v))

    for h in range(n-shift, m+1):
        for z in f.cells(h, s+1+shift):
            for a in delta(z, y):
                if not (difference or gauge) and A.obstruction(a, pair(x, z)) >> k & 1:
                    row ^= {()}
                if not allowed(x, z):
                    continue
                for l, b in enumerate(A.base[h-n+shift]):
                    if A.mul(a, b) >> k & 1:
                        row ^= {(h-n+shift, s, n, i, z[2], l)}
    for h in range(n, m+1+shift):
        for z in f.cells(h, s+1):
            for b in delta(x, z):
                if not allowed(z, y):
                    continue
                for l, a in enumerate(A.base[m-h+shift]):
                    if A.mul(a, b) >> k & 1:
                        row ^= {(m-h+shift, s+1, h, z[2], j, l)}
    return row


def secondary(key, difference):
    loops, system = Linear(difference), Linear(difference)
    choices = data[key+'.zero']
    for spec in choices:
        n, s, d, i, j, k = spec
        loops.insert(equation(spec, difference, True))
        v = system.var((n, s, i), (n+d-1, s+2, j), k)
        assert v is not None and v not in system.rows
        system.rows[v] = ()
    assert len(loops.rows) == len(choices)
    del loops
    for spec in data[key+'.sums']:
        if spec[0] == 'chart':
            _, n, s, i, j = spec
            assert not difference and 10 <= s <= 26 and 165 <= n <= 204
            assert 0 <= i < dim[n, s] and 0 <= j < dim[n-1, s+2]
            col = chart.d2(n, s, 1 << i)
            row = {(-1, k) if k else () for k, v in col.items() if v >> j & 1}
            row ^= {(0, s, n, i, j, 0)}
        else:
            row = equation(spec, difference, False)
        system.insert(row)
    assert len(system.rows) == len(choices)+len(data[key+'.sums'])
    print(key, len(choices), 'independent normalizations and',
          len(data[key+'.sums']), 'equations', flush=True)
    return system


@lru_cache(32)
def four(difference, n, s, d, i, j):
    """Equation (3) of the filtration-24 proof through operation degree 17."""
    x, y = (n, s, i), (n+d-2, s+4, j)
    assert 177 <= n and n+d <= 205 and 10 <= s <= 16 and 1 <= d <= 17
    assert 0 <= i < dim[x[:2]] and 0 <= j < dim[y[:2]]
    assert not path(x, y)
    out = [f.zero]*len(A.base[d])
    for shift in range(1+int(difference)):
        for a, b, c in f.pairs(x, y, shift):
            for k in bits(A.mul(a, b)):
                out[k] ^= c
    if difference:
        return out
    for t in (s+2, s+3):
        for m in range(n-2, y[0]+2):
            for z in f.cells(m, t):
                if t == s+2 and not path(x, z):
                    continue
                for a, c in f.ops(z, y):
                    for u, w, q in f.section(x, z):
                        for k in bits(A.obstruction(a, [(u, w)])):
                            out[k] ^= f.prod(c, q)
    return out


def signed():
    systems = [secondary('vs', False), secondary('ls', True)]

    def invoke(side, d, s, n, i, j, k):
        assert side in (0, 1, 2)
        v = systems[bool(side)].value((d, s, n, i, j, k))
        if side != 2:
            return v
        return frozenset(((2, *m[0][1:]),) for m in v)

    f.invoke = invoke
    w = f.WSystem()
    for diff, key in enumerate(('w.sums', 'h.sums')):
        for spec in data[key]:
            if spec[0] == 'chart':
                assert not diff
                row = f.sphere(*spec[1:])
            else:
                *r, k = spec
                assert 0 <= k < len(A.base[r[2]])
                row = four(diff, *r)[k]
            w.add(row)
        print(key, len(data[key]), 'equations', flush=True)

    for k in (2294, 2295, 2301):
        assert not w.tests.red(w.sub(atom(3, k)))
    print('p2294 = p2295 = p2301 = 0', flush=True)

    # One further substitution checks that each remaining monomial vanishes.
    assert list(map(len, data['five'])) == [2, 5, 18, 21, 30, 3, 3]
    for j, selected in enumerate(data['five']):
        q = f.Z(200, 12, 2, 1 << j)
        for *r, k in selected:
            assert 0 <= k < len(A.base[r[2]])
            q ^= f.relation(5, False, *r)[k]
        assert all(x[0] != 7 for m in q for x in m)
        remainder = w.tests.red(w.sub(q))
        assert all(any(not w.tests.red(atom(*x)) for x in m) for m in remainder)
    print('The first seven scalar Z entries vanish')


def sphere():
    assert not chart.d2(200, 12, 2)
    assert chart.third(200, 12) == (
        [2], [{2294: 361, 2295: 2, 2182: 4, 2184: 8, 2301: 128}], [])
    # p2182 and p2184 were proved zero in the compression argument.
    assert all(not chart.d2(200, 13, x) for x in chart.raw(200, 13))
    assert chart.third(200, 13) == (
        [1, 2, 4, 8, 16, 32], [{1508: 136}]+[{}]*5, [256])
    # The inherited actual involution in filtration 13 forces p1508 = 0.
    assert not any(delta((200, 12, 1), z) for z in f.cells(200, 13))
    assert dim[199, 16] == 9
    assert not any(delta(z, (199, 16, j))
                   for z in f.cells(199, 15) for j in range(7))
    assert chart.d2(199, 16, 128) == {0: 4}
    assert not chart.d2(199, 16, 256)
    assert chart.d2(200, 14, 1) == {0: 256}


if __name__ == '__main__':
    sphere()
    signed()
    print('U(200,12)[2] reaches page five')
