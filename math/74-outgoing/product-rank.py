"""Project the finite product alternatives onto the verified endpoint table."""
import csv
from itertools import product
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

here = Path(__file__).resolve().parent
with (here.parent / "74-global" / "signatures.csv").open() as f:
    rows = list(csv.DictReader(f))

def span(*vectors):
    values = {0}
    for vector in vectors:
        values |= {x ^ vector for x in values}
    return values


# These are the established product columns of the cited comparisons.
moore = span(24, 38, 20, 4, 0)
normalizers = span(1, 4, 16)
assert len(moore) == 16 and moore & normalizers == span(4, 16)
assert span(24, 38, 20, 4, 32) == set(range(0, 64, 2))
assert span(1, 4, 16, 24, 38, 32) == set(range(64))

# Test the maximum-rank projection for every possible first coordinate.
# Bit 2 is fixed by [30], and the line of mask 20 occurs in the image.
cycles = {x for x in range(32) if (x & 30).bit_count() % 2 == 0}
line = span(20)
eta = {x for x in cycles - line if x & 3 == 0}
assert eta == {12, 24}
for mask in range(4):
    W = span(20, 6 + (mask & 1), 10 + (mask >> 1))
    assert len(W) == 8 and W <= cycles and W & span(1, 2) == {0}
    assert len(W & {10, 11}) == 1
    assert {x for x in W if x & 10 == 0} == line
    for x in W & eta:
        assert all(y & 2 for y in W - span(20, x))
    for x, y in product((W & eta) | {0}, W):
        if y & 3 == 1:
            assert x == 0 and len(span(20, y)) == 4

images = {v: set() for v in (1, 2, 3)}
for row in rows:
    pair = int(row['a']), int(row['b'])
    r = int(row['r'])
    assert sum(int(row['A' + str(j)]) for j in (28, 29, 30, 32)) + r - 1 == int(row['U'])
    images[r].add(pair)

assert [len(images[i]) for i in (1, 2, 3)] == [40, 40, 35]
both = images[2] | images[3]
either = images[1] | images[2]
all_pairs = both | either
assert len(all_pairs) == 49
assert all_pairs - both == {(33, 0), (32, 1), (30, 2), (28, 3), (26, 4), (23, 5)}
assert all_pairs - either == {(23, 0), (22, 1), (21, 2)}
assert either - images[1] == {(24, 0), (23, 1), (22, 2), (21, 3), (21, 4), (21, 5)}

for h, f, q in product(range(2), repeat=3):
    r = len(span(2 * h, f + 2 * q)).bit_length()
    assert r == (2 + h if f else 1 + max(h, q))
    assert (r == 3) == (f == h == 1)
    assert images[r] <= (both if f else either)

# Enumerate every rank and intersection allowed by the two product bounds.
for a, b, c in ((0, 1, 0), (0, 2, 0), (1, 1, 0), (1, 2, 0), (1, 2, 1)):
    r = a + b - c
    assert c <= min(a, b - 1)
    print(f"eta {a}, Moore {b}, intersection {c}, r {r}, pairs {len(images[r])}")
print("PASS vanishing of either late product leaves at most 46, nonvanishing at most 43")

# Binary arithmetic in the rank-one proof. The column identities themselves
# are checked by the signed and primary replays linked in rank-one.md.
def dot(mask, vector):
    return (mask & vector).bit_count() % 2


# The bottom product cannot be cancelled by a second image.
bottom_eta = span(2, 1280, 292, 256)
assert len(bottom_eta) == 16 and bottom_eta & span(105, 104, 72) == {0}

# Each representative of the remaining nonzero coset is detected.
comparison = {0: 0, 20: 0, 12: 20, 24: 20}
assert set(comparison) == line | eta
assert all(dot(25, comparison[v]) == int(v in eta) for v in comparison)

# After the removals at 11 and 12, the allowed grade-13 mask is m.
# Bit 8 is excluded by the test at 17. The test at 16 is [8+16] and
# vanishes by the bridge. Bit 4 is removed by the connecting change.
prescriptions = set()
for m, u in product(range(64), range(2)):
    if dot(8, m) or dot(24, m):
        continue
    v14, v15 = 8*dot(16, m), 2*u
    # Gamma reads zero on 8 at 14, one on 2 at 15, zero on corrections.
    if not dot(2, v15):
        prescriptions.add((v14, v15))
assert prescriptions == {(0, 0)}
later = span(4, 15, 2, 17)
assert later == {v for v in range(32) if not dot(25, v)}
possible = {y for y in comparison if comparison[y] in later}
assert possible == line
assert len(images[1]) == 40
print("PASS rank one, image {0, 20}, six exclusions and 40 remaining pairs")
