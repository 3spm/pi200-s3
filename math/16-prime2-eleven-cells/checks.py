"""Small secondary operation identities in corrections.md.
Run python3 -B checks.py /path/to/unpacked/archive/pre-simplify
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(sys.argv[1]) / "bockstein_20261214/inputs/work/secondary"))
from milnor import Algebra

if not __debug__:
    raise ValueError("Run with assertions")
A = Algebra(8)

def parity(xs):
    ans = set()
    for t in xs:
        ans.symmetric_difference_update((t,))
    return ans

def product(c, a):
    return set(A.vec(A.mul(c, a), A.deg[c]+A.deg[a]))

def secondary(c, a):
    """Coefficients of ca - binary_lift(reduction(ca)) in ker reduction."""
    d = A.deg[c]+A.deg[a]
    out = [(-1, m) for m in A.vec(A.two.get((c, a), 0), d)]
    for u, v in A.ycomponent(c, a):
        out.extend((u, m) for m in A.vec(v, d-A.corr_deg(u)))
    return out

class Test:
    def __init__(self, source, degrees, edges):
        self.source = source
        self.deg = degrees
        self.action = {**edges, **{(x, x): 0 for x in degrees}}
        for (x, y), t in self.action.items():
            assert degrees[y]-degrees[x] == A.deg[t]
        # Multiplication on the portion of cohomology used here.
        for x in degrees:
            for y in degrees:
                d = degrees[y]-degrees[x]
                for i in range(d+1):
                    for a in A.base[i]:
                        for b in A.base[d-i]:
                            count = sum(self.action.get((x, z)) == a and
                                        self.action.get((z, y)) == b for z in degrees)
                            assert (count & 1) == (self.action.get((x, y)) in product(b, a))

    def check(self, label, rows, target, predicted):
        terms = set()
        value = 0
        for B, c, a, ca, bc, bit in rows:
            d = self.deg[self.source]+A.deg[a]
            e = d+A.deg[c]
            assert all(self.deg[y]+1-e == A.deg[b] for y, b in B)
            assert product(c, a) == set(ca)
            assert parity((y, t) for y, b in B for t in product(b, c)) == set(bc)
            # Both right inputs vanish and both left factors kill tested loops.
            for x, n in self.deg.items():
                k = self.action.get((self.source, x))
                assert k != a and k not in ca
                for h, left in ((d, bc), (e, B)):
                    if h-1 == n:
                        assert not sum(self.action.get((x, y)) == b for y, b in left) % 2
            # The two coefficient products agree in the Steenrod algebra.
            line = parity([(y, b, k) for y, b in B for k in ca] +
                          [(y, b, a) for y, b in bc])
            assert not parity((y, t) for y, b, k in line for t in product(b, k))
            terms.symmetric_difference_update(line)
            val = 0
            for y, b in B:
                m = self.action.get((self.source, y))
                if m is not None:
                    val ^= bool(A.obstruction(b, secondary(c, a)) & A.code(m))
            assert val == bit
            value ^= val
        assert terms == set(target)
        assert value == predicted
        print(label, value)
        return value

I, J, h = "I", "J", "h"
U = [(J, 1), (h, 0)]
P = Test("D", {"D":3, I:7}, {("D", I):4})
Q = Test("c", {"c":2, "E":3, h:6, J:7},
         {("c", "E"):1, ("c", h):4, ("E", J):4, (h, J):1, ("c", J):5})
C = Test("c", {"c":2, h:6}, {("c", h):4})

def first(y):
    return [
        ([(y, 3)], 1, 1, [], [(y, 65)], 0),
        ([(y, 2)], 2, 1, [64, 3], [(y, 65)], 0),
    ]

p = P.check("R_P", first(I) + [
    ([(I, 1)], 3, 1, [65], [], 0),
    ([(I, 2)], 1, 2, [3], [(I, 64), (I, 3)], 0),
    ([(I, 1)], 2, 2, [65], [(I, 3)], 1),
], [(I, 64, 2), (I, 2, 64)], 1)

q = Q.check("R_Q", [
    ([(J, 64)], 1, 2, [3], [(J, 65)], 0),
    ([(J, 2)], 2, 2, [65], [(J, 65)], 1),
], [(J, 64, 3), (J, 2, 65)], 1)

extra = [(h, 2, 3), (h, 2, 64)]
r = Q.check("R'_Q + extra", [
    ([(h, 2)], 1, 2, [3], [(h, 64), (h, 3)], 0),
    ([(J, 2)], 2, 2, [65], [(J, 65)], 1),
    (U, 3, 2, [], [(h, 3)], 1),
    (U, 64, 2, [66], [(h, 64), (J, 65)], 0),
    ([(J, 2)], 1, 64, [65], [(J, 64), (J, 3)], 0),
    (U, 2, 64, [66], [(h, 2), (J, 3)], 0),
], [(J, 64, 64)] + extra, 0)
r ^= C.check("extra", first(h), extra, 0)
assert [p ^ q ^ r, 0, 0, 0, p] == [0, 0, 0, 0, 1]
