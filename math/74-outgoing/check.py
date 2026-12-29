"""Arithmetic for the adjacent filtration quotient, using the proved rank bounds."""
import csv
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

here = Path(__file__).resolve().parent
with (here.parent / "74-global" / "signatures.csv").open() as f:
    signatures = list(csv.DictReader(f))
pairs = set()
for row in signatures:
    a, b, u, v, s = (int(row[key]) for key in ("a", "b", "U", "B", "S"))
    assert a + 2*b == 34 - u - v
    assert 5 == s + b + v
    assert a + b - 23 == s + 6 - u
    pairs.add((a, b))
assert len(signatures) == 3128 and len(pairs) == 49
bounds = ((2, 3, 1, 1, 3, 3, 3, 4), (4, 2, 2, 3, 3), (2, 5, 3, 4, 3))
assert list(map(sum, bounds)) == [20, 14, 17]
raw = sum(map(sum, bounds))
assert raw == 51
prior = 1 + 2 + 3
later = 1
baseline = 35 + 17 - prior - later
assert baseline == 45
assert raw - baseline == 6
counts = [sum(a + b >= 23 + t for a, b in pairs) for t in range(7)]
assert counts == [49, 46, 42, 37, 31, 25, 19]
print("PASS adjacent interval bound, compulsory arrivals and conditional pair counts", counts)

with (here.parent / "74-global" / "late_signatures.csv").open() as f:
    final = list(csv.DictReader(f))
assert len(final) == 981
assert all(int(row["r"]) == 1 and int(row["U"]) <= 4 for row in final)
counts = [len({(row["a"], row["b"]) for row in final if 6-int(row["U"]) >= t})
          for t in range(2, 7)]
assert counts == [40, 36, 31, 25, 14]
print("PASS adjacent interval counts after rank one and the late incoming bound", counts)
