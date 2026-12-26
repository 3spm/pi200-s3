"""Double Hopf comparison and ordinary chart entries for the three losses.

Pass the archive/pre-simplify tree, optionally followed by a saved
primary matrix file computed for the window below.
"""
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
base = Path(sys.argv[1]).resolve()
proofs = base / 'bounds_20261220/proofs'
folder = proofs / 'projective'
res = base / 'bockstein_20261214/left/full21.res'


def read_lifts(file):
    # One independent bit per unsolved scalar. Bit 0 is the constant.
    t = {0: 1}
    count = 0
    lifts = {}
    for line in file.read_text().splitlines():
        idx, n, s, j, i, *terms = map(int, line.split())
        if not terms:
            count += 1
            v = 1 << count
        else:
            assert terms.pop() == idx
            v = 0
            for k in terms:
                v ^= t[k]
        t[idx] = lifts[n, s, j, i] = v
    return lifts


if len(sys.argv) > 2:
    lifts = read_lifts(Path(sys.argv[2]))
else:
    with TemporaryDirectory() as work:
        exe = Path(work) / 'left'
        out = Path(work) / 'coefficients'
        subprocess.run([os.getenv('CXX', 'c++'), '-O3', '-std=c++17',
                        folder / 'left_moore.cc', '-o', exe], check=True)
        # Mode 4 orders by degree without imposing a comparison gauge.
        subprocess.run([exe, folder / 'power21.alg', res, res,
                        '203', '18', '18', '4', '1', '220', out], check=True)
        lifts = read_lifts(out)

sys.argv = [sys.argv[0], str(base)]
sys.path.insert(0, str(proofs))
from chartcalc import B, D, P, Q, d2, r, rank, u, xor


def col(n, s, x, side):
    return [xor(lifts[n, s, j + 1000 * side, i] for i in u.bits(x))
            for j in range(P.dim[n + 1 + side, s + 1])]


def image(n, s, x):
    # Apply the Moore coextension of eta without specializing any lift.
    vals = [0] * P.dim[n + 3, s + 2]
    for a, op in [(0, Q(n + 1, s + 1, 3, 2)), (1, Q(n + 2, s + 1, 2))]:
        for e, mask in zip(col(n, s, x, a), op, strict=True):
            for j in u.bits(mask):
                vals[j] ^= e
    assert all(v in (0, 1) for v in vals)
    return sum(v << j for j, v in enumerate(vals))


def possible(raw_col, v, choices=0):
    for j, bit in enumerate(raw_col):
        if not (1 << j) & choices:
            assert bit == (v >> j) & 1


possible(col(198, 14, 1, 0), 256, 128)
possible(col(198, 14, 1, 1), 64 | 128, 32 | 256)
assert image(198, 14, 1) == 16
assert D(198, 14, 1) == {2093: 114, 2094: 4, 1251: 32, 2099: 128}
assert not d2(198, 14, 1) and not B(198, 14)
for mask in [114, 4, 32, 128]:
    possible(col(197, 17, mask, 0), 8 if mask == 128 else 0)
    possible(col(197, 17, mask, 1), 64 if mask == 128 else 0)
    assert image(197, 17, mask) == (4 if mask == 128 else 0)
assert D(201, 16, 16) == {2424: 4}
assert not d2(201, 16, 16) and not B(201, 16)
assert r(201, 16) == [1, 0, 2, 4, 0]
assert all(not d2(201, 16, 1 << j) for j in range(5))
print('Z16[16] is in the kernel of the primary split tests.')
print('The composite identifies p2424 with p2099.')

assert d2(199, 14, 1) == {5: 32, 6: 1024}
assert d2(200, 15, 128) == {6: 8}
assert d2(200, 15, 1) == {0: 8}
assert Q(200, 15, 2) == [0] * 7 + [16, 0]
assert not d2(200, 14, 2)
assert D(200, 14, 2) == {2315: 6} and B(200, 14) == [8]
assert r(200, 17) == [11, 4, 0, 4, 12, 4, 8]
assert rank(r(200, 17) + [8, 6]) == rank(r(200, 17) + [8]) + 1
print('Both second-cycle cases at 15 have the same eta image.')
print('The new boundary 6 misses the primary R image even modulo 8.')
assert not d2(200, 17, 4)
assert r(200, 18) == [0, 0, 92, 0, 0]
assert not any(d2(200, 16, x) for x in (1, 2, 4, 8))
assert not B(200, 15)
assert Q(199, 18, 2) == [0, 12, 4, 8, 0, 0, 4]
assert all((92 & j).bit_count() % 2 == 0 for j in (32, 70))
