"""New five-cell calculation. Pass the bounds_20261220 directory to read chartcalc's affine columns."""
import sys
from pathlib import Path

root = Path(sys.argv[1]).resolve()
sys.argv = [sys.argv[0], str(root / "source")]
sys.path[:0] = [str(root / "proofs"), str(root / "source/work/secondary"),
                str(Path(__file__).resolve().parents[1] / "14-prime2-mixed-tests")]
from chartcalc import P, D, B, app, d2, span, ops, op
from coaction import coaction

if not __debug__:
    raise ValueError("Enable assertions.")
K = coaction({0, 4, 6, 8, 10}, {(0, 4), (0, 8), (4, 6), (6, 10), (8, 10)})
b = coaction({0, 4, 6, 7}, {(0, 4), (4, 6), (6, 7)})
t = coaction({0, 1, 3}, {(0, 1), (1, 3)})
G = coaction({0, 8, 12, 14}, {(0, 8), (8, 12), (12, 14)})
assert [K[d, 10] for d in (0, 4, 6, 8)] == [5, 4, 1, 1]
assert b[0, 6] == 5 and b[0, 7] == 15
assert t[0, 3] == 2 and t[1, 3] == 1
assert [G[d, e] for d in (0, 8) for e in (12, 14)] == [17, 277, 1, 5]
ops["dual14"] = (8, 2, 5, 1, ((0, 0, 5), (1, 0, 277), (0, 1, 1), (1, 1, 17)))

Q = P.Q
def on(n, s, h, x, mask=1):
    return app(Q(n, s, h, mask), x)

assert not d2(182, 15, 64, 4)
assert not d2(186, 15, 128, 8)
assert D(182, 15, 64, 4) == {727: 258}
assert span(B(182, 15, 4)) == {0, 4}
r = D(186, 15, 128, 8)
assert r == {727: 2048, 11222: 1, 11223: 16, 11224: 32}
assert span(B(186, 15, 8)) == {0, 4}
assert op(186, 15, "dual14", 128) == 0
assert not B(191, 16, 2)
assert [op(185, 18, "dual14", j) for j in (1, 4, 16, 32, 2048)] == [1, 0, 0, 0, 1]
print("The dual map forces p11222 = p727.")
assert (P.dim[182, 15], P.dim[186, 15], P.dim[181, 18], P.dim[185, 18]) == (4, 5, 3, 6)
assert [d2(178, 16, x) for x in (1, 2, 4)] == [{0: 38}, {}, {}]
assert Q(178, 16, 8) == [16, 0, 0]
assert Q(178, 17, 8) == [0, 14, 8, 0]
assert on(178, 15, 4, 4) == on(178, 15, 8, 4) == 0
assert on(178, 15, 6, 4, 5) == on(178, 15, 7, 4, 15) == 0
assert Q(183, 17, 3, 2) == [2, 32, 40, 0, 4, 8, 0, 0, 0]
assert Q(184, 17, 2) == [16, 0, 0, 32]
assert on(178, 15, 10, 4, 5) == 4
assert not d2(187, 16, 4)
assert Q(183, 17, 4) == [0, 16, 2, 0, 0, 0, 0, 0, 0]
kernel = [1, 8, 16, 32, 64, 128, 256]
assert [d2(187, 17, x << 8, 4) for x in kernel] == [{0: 16}, {0: 16}, {}, {0: 3072}, {}, {}, {}]
assert on(177, 18, 10, 32, 5) == 1
assert Q(181, 18, 6, 4) == [0, 1, 0]
assert Q(183, 18, 4) == [8, 64, 0, 0, 0]
assert Q(185, 18, 2) == [32, 64, 64, 0, 0, 0]
assert D(187, 16, 4) == {1316: 8, 1322: 32}
assert span(B(187, 16)) == {0, 64}
print("The five-cell comparison identifies p1322 with p727.")
