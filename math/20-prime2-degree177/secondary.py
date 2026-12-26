"""Run the degree-177 finite-source tests. Pass ARCHIVE OUTPUT_DIRECTORY."""
from pathlib import Path
import os
import subprocess
import sys
from wide import window

if not __debug__:
    raise ValueError('Enable assertions.')
archive = Path(sys.argv[1]).resolve()
work = Path(sys.argv[2]).resolve()
work.mkdir(parents=True, exist_ok=True)
proofs = archive / 'bounds_20261220/proofs'
sys.path[:0] = [str(proofs / 'resolve24'), str(Path(__file__).resolve().parents[1])]
from finite_sources import Source, Signed, m
m.window = lambda: window(archive)

subprocess.run([os.environ.get('CXX', 'c++'), '-O3', '-std=c++17',
                proofs / 'low/batch.cpp', '-o', work / 'batch'], check=True)

T = Source((0, 2, 6), {(0, 2), (2, 6)}, 18, 169, 191, 12, 21, limit=36)
R = Signed('triangle', T, proofs, work)
R.column(177, 16, {0: 1}, {})
R.save()

Kedges = {(0, 2), (2, 3), (2, 6), (3, 7), (6, 7)}
K = Source((0, 2, 3, 6, 7), Kedges, 16, 168, 187, 13, 21, limit=36)
x = {0: 1, 7: 2}
assert K.project(177, 16, x) == 514
R = Signed('five', K, proofs, work)
a = {7: 1, 6: 177, 2: 6, 0: 16}
b = {7: 2, 6: 145, 2: 2, 0: 16}
p, q = [K.project(176, 18, v) for v in (a, b)]
assert p & 3 == 1 and q & 3 == 2
for i in range(2, K.dim(176, 18)):
    f = 1 << i | ((p >> i) & 1) | (((q >> i) & 1) << 1)
    R.test(177, 16, x, f, 0)
R.save()
r, t = [T.project(176, 18, {d: j for d, j in v.items() if d != 7}) for v in (a, b)]
assert r and t and r != t
print('The two remaining possibilities restrict independently to T.', r, t, flush=True)

# Compute only paths that end on 13, 14 or 15. The extra cells D, F, N
# of the first branch have no such paths of power-of-two squares.
edges = Kedges | {(0, 1), (1, 5), (3, 5), (5, 13), (7, 9), (9, 13),
                  (6, 14), (7, 15), (10, 11), (10, 14), (11, 15), (14, 15)}
cells = (0, 1, 2, 3, 5, 6, 7, 9, 10, 11, 13, 14, 15)
W = Source(cells, edges, 8, 174, 179, 15, 20, limit=36)
assert not W.differential(177, 16, {**x, 10: 4})
H = {13: 2, 14: 6, 15: 60}
def read(v):
    return sum((h & v.get(i, 0)).bit_count() for i, h in H.items()) % 2

# Add the raw weight-16 boundary reading on cell 11. It is zero on
# the input cycles of the Moore summand and cancels the other raw terms.
hits = [u for u, v in W.boundaries(175, 20) if read(v) ^ bool(v.get(11, 0) & 16)]
assert set(hits) == {(6, 32), (0, 8), (0, 32)}, hits
targets = list(K.basis(176, 19))
assert targets == [{7: i} for i in (1, 2, 4, 8)] + [{6: i} for i in (1, 4, 16, 32)]
assert [read(W.differential(176, 19, v)) for v in targets] == [0]*7 + [1]
print('The connecting map reads precisely bit 32 on the 6-cell.', flush=True)

V = Source((1, 3, 4, 5, 6, 9, 13), {(1, 3), (1, 5), (3, 4), (4, 6),
            (5, 6), (5, 13), (9, 13)}, 16, 168, 187, 13, 21, limit=36)
R = Signed('seven', V, proofs, work)
h = V.functional(175, 20, {13: 2})
assert h and V.dim(176, 18) == 20
for v in V.basis(176, 18):
    R.test(176, 18, v, h, 0)
R.save()
print('All second images on the seven-cell quotient miss the test.')
