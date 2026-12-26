"""Check the third obstruction for the eta cofiber with top cell 201.

Run python3 -B eta.py ARCHIVE with the extracted archive/pre-simplify tag.
"""
import gzip
import json
import sys
from collections import Counter
from functools import cache
from pathlib import Path
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
archive = Path(sys.argv[1]).resolve()
sys.path[:0] = [str(here.parent / p) for p in (
    '24-prime2-jump15', '23-prime2-compression', '20-prime2-degree177', '.')]
sys.path.insert(0, str(archive / 'bounds_20261220/proofs/resolve24'))
from wide import window
from finite_sources import Source, m
import compress as c
from p1155 import secondary

chart = c.chart


def cone():
    # In Source the degree refers to the bottom cell. Use the top-cell
    # convention of chartcalc everywhere after extracting the resolution.
    m.window = lambda: window(archive, 174, 204, 14, 8, 26)
    source = Source((0, 2), {(0, 2)}, 12, 177, 201, 10, 25)
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / 'eta.res'
        source.write(path)
        lines = path.read_text().splitlines()
    dim = Counter()
    coords = {}
    cells = []
    for line in lines[1:]:
        n, s, i, h, *row = map(int, line.split())
        n += 2
        assert i == dim[n, s] and len(row) == 2*h
        dim[n, s] += 1
        for j, mask in zip(row[::2], row[1::2], strict=True):
            a, t, b = cells[j]
            assert t + 1 == s and 1 <= n+1-a <= 12
            for k in c.bits(mask):
                key = a, t, n+1-a, b, k
                coords[key] = coords.get(key, 0) ^ (1 << i)
        cells.append((n, s, i))
    assert len(cells) == 2259
    return dim, coords, source


class EtaChart:
    def __init__(self, source):
        self.source = source

    def project(self, n, s, x):
        d = chart.P.dim[n, s]
        return self.source.project(n-2, s, {0: x >> d, 2: x & ((1 << d)-1)})

    @cache
    def inverse(self, n, s):
        # Input coordinates in the archive for each minimal cone generator.
        piv = {}
        for x in chart.raw(n, s, 2):
            z = self.project(n, s, x)
            while z:
                i = z.bit_length()-1
                if i not in piv:
                    piv[i] = z, x
                    break
                a, b = piv[i]
                z ^= a
                x ^= b
            assert z
        assert len(piv) == c.dim[n, s]
        out = []
        for i in range(len(piv)):
            z, x = 1 << i, 0
            while z:
                a, b = piv[z.bit_length()-1]
                z ^= a
                x ^= b
            out.append(x)
        return out

    @cache
    def d2(self, n, s, x):
        assert x.bit_count() == 1
        a = self.inverse(n, s)[x.bit_length()-1]
        return {k: self.project(n-1, s+2, b)
                for k, b in chart.d2(n, s, a, 2).items()}

    @cache
    def third(self, n, s):
        inputs, columns, boundaries = chart.third(n, s, 2)
        images = [{k: self.project(n-1, s+3, b) for k, b in col.items()}
                  for col in columns]
        return ([self.project(n, s, x) for x in inputs], images,
                [self.project(n-1, s+3, b) for b in boundaries])


def main():
    c.dim, c.coords, source = cone()
    c.chart = EtaChart(source)
    c.sums, first, difference = json.loads(
        gzip.decompress((here / 'eta.json.gz').read_bytes()))
    c.goals = {k: int(k == 9033) for k in range(9030, 9037)}
    assert c.chart.project(201, 18, 8192) == 512
    assert not c.chart.d2(201, 18, 512)
    inputs, columns, boundaries = c.chart.third(201, 18)
    assert not boundaries
    assert columns[inputs.index(512)] == dict(zip(
        c.goals, [1, 2, 4, 8, 16, 32, 128], strict=True))
    assert c.chart.project(200, 21, 8) == 8
    for table in (first, difference):
        for row in table:
            if row[0] != 'chart':
                assert row[2] <= 12 and row[0]+row[2] <= 204
    for table in c.sums.values():
        for row in table:
            if row[0] != 'chart':
                assert row[2] <= 11 and row[0]+row[2] <= 204 and row[0] >= 182
    V = secondary(first, False)
    L = secondary(difference, True)
    print('Secondary ranks', len(V.rows), len(L.rows), flush=True)

    @cache
    def value(t):
        side, d, n, s, i, j, k = t
        x, y = (n, s, i), (n+d-1, s+2, j)
        v = V.value(V.var(x, y, k))
        return v if side == 'u' else v ^ L.value(L.var(x, y, k))

    def evaluate(monomial):
        p = c.one
        for t in monomial:
            p = c.prod(p, value(t))
        return p

    for k, goal in c.goals.items():
        assert not c.xor(evaluate(t) for t in c.combine(k)), k
        print('p', k, '=', goal, 'from', len(c.sums[str(k)]), 'rows')
    print('Third obstruction for raw mask 8192 is pure top 8.')


if __name__ == '__main__':
    main()
