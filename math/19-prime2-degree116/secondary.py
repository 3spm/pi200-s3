"""Check the eleven-cell calculation at 116 and the Moore lift.

python3 -B secondary.py PATH_TO_UNPACKED_ARCHIVE OUTPUT_DIRECTORY
Requires a C++17 compiler. All generated files stay in OUTPUT_DIRECTORY.
"""
from collections import Counter, defaultdict
from functools import cache
from pathlib import Path
import os
import subprocess
import sys

if not __debug__:
    raise ValueError("Enable assertions.")
archive = Path(sys.argv[1]).resolve()
work = Path(sys.argv[2]).resolve()
work.mkdir(parents=True, exist_ok=True)
proofs = archive / "bounds_20261220/proofs"
sys.path.insert(0, str(proofs / "resolve24"))
import triad as m

# Convert the low part of the ordinary presentation from the Milnor basis
# to admissible words before forming the diagonal tensor. The maximum
# required degree here is width + cell spread, at most 21.
@cache
def ordinary():
    alg = m.Algebra(21)

    @cache
    def convert(d, vector):
        s = m.Solver()
        for i, word in enumerate(m.words(d)):
            s.add(alg.sq(word), 1 << i)
        return s.lift(vector)

    dim = Counter()
    rows = defaultdict(list)
    index = []
    with (archive / "bockstein_20261214/left/full21.res").open() as f:
        next(f)
        for line in f:
            n, s, i, length, *pairs = map(int, line.split())
            if s > 20:
                break
            index.append((n, s, i))
            if not 65 <= n <= 156:
                continue
            assert dim[n, s] == i and len(pairs) == 2 * length
            dim[n, s] += 1
            for v, vector in zip(pairs[::2], pairs[1::2]):
                p, t, j = index[v]
                if p >= 65:
                    d = n + 1 - p
                    assert t == s-1 and 1 <= d <= 21
                    rows[n, s, i].append((p, j, convert(d, vector)))
    return dim, rows

m.window = ordinary


sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from finite_sources import Source, Signed

# The two summands at degree 11 occur in separate pieces. Add their
# primary differentials on cell 12 before testing for a cycle.
edges = {(0, 2), (2, 6), (4, 6), (4, 8), (4, 12), (7, 8), (7, 11),
         (8, 10), (11, 13)}
H = {6: 3, 10: 2, 12: 1, 13: 4}
W = Source((0, 2, 4, 6, 7, 8, 10, 11, 12, 13), edges, 8, 111, 117, 13, 18)
J = Source((11, 12), {(11, 12)}, 8, 111, 117, 13, 18)
assert W.differential(116, 14, {0: 1, 4: 16, 7: 1, 11: 7}) == {12: 8}
assert J.differential(116, 14, {11: 2}) == {12: 8}
assert [x for Q in (W, J) for x, z in Q.boundaries(114, 18)
        if sum((H.get(i, 0) & b).bit_count() for i, b in z.items()) % 2] == [(0, 2)]
print("Primary cycle and connecting functional verified.", flush=True)

subprocess.run([os.environ.get('CXX', 'c++'), '-O3', '-std=c++17',
                proofs / 'low/batch.cpp', '-o', work / 'batch'], check=True)

S = Source((0,), set(), 21, 70, 153, 3)
R = Signed("ordinary", S, proofs, work)
for n, s, x in ((116, 14, 1), (120, 14, 16), (123, 14, 1), (116, 15, 1)):
    R.column(n, s, {0: x}, {})
assert S.dim(116, 15) == 1
R.save()

for k in (1, 2, 4):
    K = Source((0, k), {(0, k)}, 17, 90, 133)
    R = Signed('cone'+str(k), K, proofs, work)
    for u, gap, mask, reading in [(2, 4, 3, {4: 1}), (8, 2, 2, {0: 1}),
                                   (11, 2, 4, {}), (11, 1, 1, {})]:
        if gap != k:
            continue
        n = 115+u
        f = K.functional(n-1, 18, {k: mask})
        h = K.functional(n, 16, reading)
        for i, x in enumerate(K.basis(n, 16)):
            R.test(n, 16, x, f, (h >> i) & 1)
        print("Quotient branch", u, k, "dual masks", f, "->", h, flush=True)
    if k == 1:
        assert list(K.basis(115, 16)) == [{1: 1}, {1: 2}, {0: 2}]
        R.column(116, 14, {1: 1}, {1: 3})
        for f in (3, 4):
            R.test(116, 14, {0: 1}, f, 0)
    R.save()

P = Source((0, 2, 4, 6, 7, 8), {(i, j) for i, j in edges if j <= 8},
           13, 99, 130, 9)
R = Signed("six", P, proofs, work)
F = P.functional(115, 16, {6: 1, 8: 1})
R.test(116, 14, {0: 1, 4: 16, 7: 1}, F, 1)
R.save()
print("The weight-2 bit at U(115,17) is one.")
