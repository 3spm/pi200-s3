"""Transport the degree-136 test to p2330 in the ordinary S^3 chart.

Use python3 -B signed.py ARCHIVE with the extracted pre-simplification tree.
"""
import gzip
import json
from pathlib import Path
import sys
from functools import cache

if not __debug__:
    raise RuntimeError('Enable assertions')
here = Path(__file__).resolve().parent
root = Path(sys.argv[1])
sys.path[:0] = [str(here.parent / s) for s in (
    '23-prime2-compression', '20-prime2-degree177')]
from wide import window
import compress as c
from compress import chart, atom, one, xor, prod, bits, pair, middle, path
from compress import pairs, ops, secondary, spherical, delta
from right29 import words

# Supply the interval helpers with the extended primary window before the
# first call to delta. The four-grade sums reach operation degree 23.
A = c.A = c.Algebra(27)
dim, rows = window(root, 65, 204, 27, 4, 20)
c.dim = dim
c.coords = coords = {}
for (n, s, j), entries in rows.items():
    for m, i, y in entries:
        d = n + 1 - m
        v = 0
        for k in bits(y):
            v ^= A.sq(words(d)[k])
        for h in bits(v):
            z = m, s-1, d, i, h
            coords[z] = coords.get(z, 0) ^ (1 << j)
del rows
data = json.loads(gzip.decompress((here / 'rows.json.gz').read_bytes()))


def relation(n, s, d, i, j, k):
    """Equation (1) of compression.md with the extended degree range."""
    x, y = (n, s, i), (n+d-2, s+4, j)
    assert 0 <= i < dim[x[:2]] and 0 <= j < dim[y[:2]]
    assert 0 <= d <= 23 and 0 <= k < len(A.base[d]) and not path(x, y)
    assert 114 <= n and n+d <= 205 and 8 <= s <= 16
    row = xor(p for a, b, p in pairs(x, y) if A.mul(a, b) >> k & 1)
    for t in (s+2, s+3):
        for m in range(n-2, y[0]+2):
            for h in range(dim[m, t]):
                z = (m, t, h)
                for a, f in ops(z, y):
                    for u, w, p in secondary(x, z):
                        if A.obstruction(a, [(u, w)]) >> k & 1:
                            row ^= prod(f, p)
    return row


def combine(table, goal):
    r = goal
    for v in table:
        if v[0] == 'chart':
            _, n, s, x, j = v
            assert 0 <= j < dim[n-1, s+3]
            r ^= spherical(n, s, x, j)
        else:
            r ^= relation(*v)
    assert all(t[0] in ('u', 'v') for m in r for t in m)
    return r


class Linear(c.Linear):
    """Same signed secondary and shift-difference equations in the wider band."""
    def equation(self, n, s, d, i, j, k):
        x, y = (n, s, i), (n+d-2, s+3, j)
        assert (73 <= n and n+d <= 77 and 11 <= s <= 12) or (
            114 <= n and n+d <= 205 and 8 <= s <= 17)
        assert 1 <= d <= 26 and 0 <= k < len(A.base[d])
        assert 0 <= i < dim[x[:2]] and 0 <= j < dim[y[:2]]
        row = set()
        for z in middle(x, y, s+2):
            for a in delta(z, y):
                if not self.diff and A.obstruction(a, pair(x, z)) >> k & 1:
                    row ^= {()}
                for h, b in enumerate(A.base[z[0]+1-n]):
                    if A.mul(a, b) >> k & 1 and (q := self.var(x, z, h)):
                        row ^= {q}
        for z in middle(x, y, s+1):
            for b in delta(x, z):
                for h, a in enumerate(A.base[y[0]+1-z[0]]):
                    if A.mul(a, b) >> k & 1 and (q := self.var(z, y, h)):
                        row ^= {q}
        self.insert(row)

    def build(self, specs):
        for v in specs:
            if v[0] == 'chart':
                _, n, s, i, j = v
                assert not self.diff and 0 <= i < dim[n, s] and 0 <= j < dim[n-1, s+2]
                q = chart.d2(n, s, 1 << i)
                self.insert({(-1, k) if k else () for k, x in q.items() if x >> j & 1}
                            ^ {(0, s, n, i, j, 0)})
            else:
                self.equation(*v)
        assert len(self.rows) == len(specs)
        return self


def check(name, goal=None):
    table, first, second = data[name]
    V = Linear(False).build(first)
    L = Linear(True).build(second)
    print(name, 'secondary ranks', len(V.rows), len(L.rows), flush=True)
    if name == '136':
        # The identity loop from bit 2 to bit 1 on the adjacent
        # zero entry toggles this degree-one coordinate. No other
        # normalization has been imposed.
        k = (1, 12, 145, 1, 1, 0)
        assert k not in V.rows
        assert not delta((145, 12, 1), (145, 13, 0))
        assert delta((145, 13, 0), (145, 14, 1)) == tuple(A.base[1])
        V.rows[k] = ()

    @cache
    def value(a):
        side, d, n, s, i, j, k = a
        x, y = (n, s, i), (n+d-1, s+2, j)
        v = V.value(V.var(x, y, k))
        if side == 'v':
            v ^= L.value(L.var(x, y, k))
        return v

    def vanish(n, s, indices=None, d=0, out=None):
        for i in indices if indices is not None else range(dim[n, s]):
            assert i < dim[n, s]
            for j in out if out is not None else range(dim[n+d-1, s+2]):
                assert j < dim[n+d-1, s+2]
                for side in 'uv':
                    assert not value((side, d, n, s, i, j, 0))

    if name == '73':
        assert dim[72, 13] == 0 and dim[73, 11] == dim[72, 14] == 2
        vanish(73, 12)
        vanish(73, 11, [0], d=1)
        return
    if name == '136':
        vanish(136, 12, [0, 2])
        vanish(136, 13, out=[3])
    if name in ('136', '165'):
        vanish(165, 13, [0])
        vanish(165, 14, out=[1])
    r = combine(table, goal)
    print(name, 'four-grade and chart rows', len(table), 'terms', len(r), flush=True)
    z = set()
    for m in r:
        if not m:
            z ^= one
        elif len(m) == 1:
            z ^= value(m[0])
        else:
            assert len(m) == 2
            a, b = map(value, m)
            if a and b:
                z ^= prod(a, b)
    assert not z, (name, len(z))
    value.cache_clear()
    V.value.cache_clear()


def main():
    low = atom('W', 0, 136, 12, 0, 3, 0) ^ atom('W', 0, 136, 12, 2, 3, 0)
    mid = atom('W', 0, 165, 13, 0, 1, 0)
    high = atom('p', 2330)
    check('73')
    check('136', low ^ mid)
    check('165', mid ^ high)
    check('square', high ^ atom('p', 1011) ^ atom('p', 1012))

    assert chart.third(200, 16) == ([1, 2, 4, 8], [{2330: 8}, {}, {}, {}], [])
    assert not chart.B(201, 16)
    assert chart.D(201, 16, 1) == {2330: 2}
    assert chart.D(201, 16, 16) == {2424: 4}
    print('The degree-136 test equals p2330 and p1011 + p1012.')
    print('At p2330 = p2424 = 1 the outgoing and incoming ranks are at least 1 and 2.')


if __name__ == '__main__':
    main()
