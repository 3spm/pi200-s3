"""Check the filtration-15 certificate with python3 -B p1155.py ARCHIVE."""
import gzip
import json
import sys
from functools import cache
from pathlib import Path

if not __debug__:
    raise RuntimeError('Enable assertions')

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / '23-prime2-compression'))
import compress as c


def secondary(table, shifted):
    system = c.Linear(shifted)
    for row in table:
        if row[0] == 'chart':
            _, n, s, i, j = row
            assert not shifted
            assert 0 <= i < c.dim[n, s] and 0 <= j < c.dim[n-1, s+2]
            col = c.chart.d2(n, s, 1 << i)
            poly = {(-1, k) if k else () for k, v in col.items() if v >> j & 1}
            system.insert(poly ^ {(0, s, n, i, j, 0)})
        else:
            system.equation(*row)
    assert len(system.rows) == len(table)
    return system


def main():
    relation, first, difference = json.loads(gzip.decompress(
        (here / 'p1155.json.gz').read_bytes()))
    assert len(relation) == 84
    assert sum(row[0] == 'chart' for row in relation) == 31
    rows = (c.spherical(*row[1:]) if row[0] == 'chart' else c.relation(*row)
            for row in relation)
    remainder = c.xor(rows) ^ c.atom('p', 1155) ^ c.one
    assert len(remainder) == 1431
    assert all(t[0] in ('u', 'v') for m in remainder for t in m)
    V = secondary(first, False)
    L = secondary(difference, True)

    @cache
    def value(t):
        side, d, n, s, i, j, k = t
        x, y = (n, s, i), (n+d-1, s+2, j)
        v = V.value(V.var(x, y, k))
        return v if side == 'u' else v ^ L.value(L.var(x, y, k))

    def substitute(m):
        p = c.one
        for t in m:
            p = c.prod(p, value(t))
        return p

    assert not c.xor(substitute(m) for m in remainder)
    inputs, columns, boundaries = c.chart.third(185, 12)
    assert columns[inputs.index(1)] == {1155: 8}
    assert columns[inputs.index(2)] == {1158: 8}
    assert not boundaries
    print('p1155 = 1 from', len(relation), 'rows and', len(first),
          '+', len(difference), 'secondary equations')
    for p1158 in (0, 1):
        # The five-dimensional domain of the jump test before any losses.
        values = [((u & (8 | (p1158 << 1))).bit_count() & 1)
                  for u in range(0, 64, 2)]
        assert values[8 // 2] == 1 and values.count(0) == 16
    print('The test has rank one for both choices of p1158')


if __name__ == '__main__':
    main()
