"""Extract one signed James–Hopf comparison equation at X17[4]."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
base = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(base / 'bockstein_20261214'))
sys.argv = ['', 'r16', '-1', '0', '5', '192', '203', '14', '27']
import left_hidden as L

L.U.clear()  # Keep all ordinary secondary coefficients formal.
src = (200, 17, 2)
assert not any(L.c(q, src) for q in L.Q[200, 17])
assert not any(p == src and d == 1 for q in L.P[200, 18] for p, b, d in L.PD[q])

row = L.mixed((201, 19, 2), src)[0]
other = set(row) ^ {L.h((200, 18, j), src) for j in L.bits(70)}
indices = []
for term in other:
    assert term < L.HBASE
    scalar, idx = divmod(term, L.envelope)
    tag, (degree, n, s, i, j, op) = L.unknown[idx]
    assert scalar < 20000 and tag == 'u'
    assert (degree, n, s, i, op) == (0, 200, 17, 2, 0)
    indices.append(j)
# Each of these scalar secondary entries is zero because d2 X17[4] = 0.
assert sorted(indices) == [1, 3, 4, 4, 4]
print('The hidden R value on X17[4] pairs to zero with 70.')
