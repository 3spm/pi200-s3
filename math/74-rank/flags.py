"""Verify the joint obstruction coordinates and all rows of the rank projection."""
from collections import Counter
from pathlib import Path
import csv
import gzip

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
math = here.parent
x = {18: (8,), 21: (2,), 30: (1,), 32: (5,), 34: (2,)}
y = {21: (2, 8), 28: (6,), 29: (4,), 30: (1,), 32: (2,)}


def dot(b, v):
    return (b & v).bit_count() % 2


def image(rows, v):
    return sum(dot(b, v) << i for i, b in enumerate(rows))


def span(columns):
    result = {0}
    for v in columns:
        result |= {u ^ v for u in result}
    return result


def test_rows():
    # Representative on X, and the earlier symbols to remove.
    for t, m, previous in [(18, 8, ()), (21, 18, (8,)), (30, 3, (4, 16, 32, 64)),
                           (32, 1, (13, 8, 64, 256)), (34, 6, (1, 12))]:
        assert {image(x[t], v) for v in span(previous)} == {0}
        assert image(x[t], m) == 1
    assert {v for v in range(32) if not image(y[21], v) and not dot(30, v)} == span([1, 20])
    assert {v for v in range(32) if not image(y[28], v)} == span([1, 8, 16, 6])
    for t, m, previous in [(29, 4, (8,)), (30, 3, (16,)), (32, 6, (1, 12))]:
        assert {image(y[t], v) for v in span(previous)} == {0}
        assert image(y[t], m) == 1
    print('PASS eleven binary tests on the permitted representatives')


def primary():
    # Read only the columns of operation degree 1 and 2. Both have
    # one Milnor coordinate. The file formats and ordering are checked
    # independently in section 60-targets15/upper.py.
    rows = []
    for name in ['57-moore/lower.res.gz', '60-targets15/upper.res.gz']:
        rows += gzip.decompress((math / name).read_bytes()).decode().splitlines()
    assert len(rows) == 10721
    groups, counts, cols = [], Counter(), Counter()
    for row in rows:
        n, s, i, k, *terms = map(int, row.split())
        assert len(terms) == 2*k and i == counts[n, s]
        for j, b in zip(terms[::2], terms[1::2]):
            m, t, h = groups[j]
            assert t == s-1
            if n+1-m in (1, 2):
                assert b == 1
                cols[n, s, n+1-m, h] ^= 1 << i
        counts[n, s] += 1
        groups.append((n, s, i))

    def matrix(n, t, d):
        return [cols[n, t, d, i] for i in range(counts[n+1-d, t-1])]

    for n, probes in [(200, x), (199, y)]:
        for t, masks in probes.items():
            assert all(v < 1 << counts[n, t] for v in masks)
            for d in ([1, 2] if n == 200 else [1]):
                assert not any(image(masks, z) for z in matrix(n, t, d))
    assert matrix(200, 30, 1) == [0, 0, 64, 0, 0]
    assert matrix(200, 30, 2) == [0, 0, 64, 0]
    assert matrix(200, 32, 2) == [0, 0, 128, 0, 0, 0, 256]
    assert matrix(199, 29, 1) == [0, 0, 0, 8, 0]
    print('PASS joint primary ranks zero on all eleven Sq^1 tests and five X Sq^2 tests')


def ranks():
    pairs = {}
    flags = set()
    current = set()
    records = 0
    with (math / '74-global/signatures.csv').open() as f:
        for row in csv.DictReader(f):
            a, b, r, U, B, S = (int(row[k]) for k in ('a', 'b', 'r', 'U', 'B', 'S'))
            A = tuple(int(row[f'A{t}']) for t in list(y)[1:])
            w = row['state']
            i = sum((c == 'I') << j for j, c in enumerate(w))
            c = sum((c == 'C') << j for j, c in enumerate(w))
            assert not (i & c) and len(w) == 5
            assert (i.bit_count(), c.bit_count(), 5-(i|c).bit_count()) == (B, b, S)
            ry = r-1 + sum(A)
            assert ry == U
            p, q = ry+i.bit_count(), ry+(i|c).bit_count()
            assert 0 <= p <= q <= 11
            assert (34-2*q+p, q-p) == (a, b)
            assert (p, q) == pairs.setdefault((a, b), (p, q))
            flags.add((i, i|c, r, A))
            if r == 1:
                current.add((p, q))
            records += 1
    assert records == len(flags) == 3128
    assert len(set(pairs.values())) == len(pairs) == 49
    assert Counter(q for p, q in pairs.values()) == dict(enumerate([2,3,4,5,5,6,6,6,5,4,3], 1))
    print('PASS 3128 signatures, 49 distinct pairs of ranks')
    print('Q  P  number of pairs')
    assert len(current) == 40
    for q, low in enumerate((0, 0, 0, 0, 1, 1, 2, 4, 6), 1):
        ps = sorted(i for i, j in current if j == q)
        assert ps == list(range(low, q+1))
        print(q, ','.join(map(str, ps)), len(ps))
    print('PASS 40 pairs of ranks after r = 1')


if __name__ == '__main__':
    test_rows()
    primary()
    ranks()
