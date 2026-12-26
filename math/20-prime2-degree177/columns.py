"""Ordinary and Moore readings used in degrees 177 and 200. Pass ARCHIVE."""
from pathlib import Path
import sys

if not __debug__:
    raise ValueError('Enable assertions.')
base = Path(sys.argv[1]).resolve() / 'bounds_20261220'
sys.argv[1] = str(base / 'source')
sys.path[:0] = [str(base / 'proofs'), str(base / 'source/work/secondary'),
                str(Path(__file__).resolve().parents[1] / '14-prime2-mixed-tests')]
from chartcalc import P, D, B, d2, span, raw, hidden, parity
from coaction import coaction

# The Moore summand in the subcomplex. Top bits come first.
assert P.dim[188, 16] == 9 and 4 << 9 in raw(188, 16, 1)
assert not d2(188, 16, 4 << 9, 1)

# The Moore summand in the quotient. Its bottom and top masks are 6,60.
assert P.dim[190, 20] == 7
assert not any(P.Q(190, 19, 1))
for x in raw(191, 18, 1):
    assert all(not parity(v, (6 << 7) | 60) for v in d2(191, 18, x, 1).values())

# The lift of sigma onto the 6-cell of T.
L = coaction({0, 2, 6, 14}, {(0, 2), (2, 6), (6, 14)})
assert L[0, 14] == 256 and L[6, 14] == 1
assert P.Q(177, 16, 14, 256)[0] == 2
assert P.Q(182, 19, 8) == [2, 0, 0, 0, 0, 4]
assert not d2(190, 17, 2) and not B(190, 17)
assert D(190, 17, 2) == {1316: 4}
print('The weight-32 test on cell 6 agrees with p1316.')

# The unreduced columns, before applying the mixed and five-cell tests.
assert not d2(200, 17, 16) and not d2(201, 17, 2)
assert D(200, 17, 16) == {2225: 4, 2226: 4, 2229: 4, 2332: 4}
assert span(B(200, 17)) == {0, 1}
assert D(201, 17, 2) == {2225: 8, 2226: 8, 2229: 8}
assert not B(201, 17)
print('The sum forces distinct outgoing and incoming ranks.')

assert P.Q(200, 20, 2) == [0, 0, 2, 0]
assert hidden(200, 20, 2, 8) == {0: 10}
assert set(P.Q(200, 21, 2)) == {0, 16}
assert not any(P.Q(201, 22, 2))
assert [hidden(201, 22, 2, i) for i in (2, 4, 8, 16)] == [{0: 8}, {}, {0: 8}, {}]
print('The hidden eta on the incoming 8 gives zero after the second test.')

# The omitted cells D, F, N can be reached from the given cochain only
# from cell zero. Its sole degree-four term pairs with Sq^4.
from coaction import A
for d in (3, 6):
    assert not any(P.Q(177, 16, d, 1 << i)[0] for i in range(len(A.base[d])))
assert A.sq((4,)) == 1 and len(A.base[4]) == 2
assert [P.Q(177, 16, 4, i)[0] for i in (1, 2)] == [8, 0]
assert [d2(202, 20, i) for i in raw(202, 20)] == [{0: 10}, {}, {}]
assert d2(201, 22, 1) == {0: 57}
print('The extra cells permit the lift and the obstruction 10 is a boundary.')
