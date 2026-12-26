"""Finite calculations for detector.md. Pass the unpacked pre-simplify archive."""
import json
import math
import sys
from functools import cache
from pathlib import Path
from zipfile import ZipFile

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(sys.argv[1]).resolve()
sys.path[:0] = [str(root / "batch_20261215/fiber"), str(root / "bounds_20261220/proofs")]
import mixed17 as m
from v17 import read_rows
from right29 import Solver, bits, normal, words, xor

archive = ZipFile(root / "batch_20261215/fiber/v17_data.zip")
A = m.A
dx, groups = m.res(archive.read("work/lower/m200.res"))
short, short_groups = m.res(archive.read(m.h + "secondary_extension/m_v8.res"))
for n in range(192, 201):
    for s in range(12, 18):
        assert groups[n, s] == short_groups[n, s]
        for q in groups[n, s]:
            assert sorted(r for r in dx[q] if r[2] <= 8) == sorted(r for r in short[q] if r[2] <= 8)


def dot(x, y):
    return (x & y).bit_count() % 2


def pack(x):
    assert all(0 <= k < 11 and 0 <= v < 65536 for k, v in x.items())
    return sum(v << (16 * i) for i, v in x.items())


def span(cols):
    B = Solver()
    for i, c in enumerate(cols):
        B.add(c, 1 << i)
    return B


def residue(B, x):
    """Linear choice of quotient coordinates by eliminating all pivot bits."""
    y = 0
    while x:
        i = x.bit_length() - 1
        if i in B.piv:
            x ^= B.piv[i][0]
        else:
            x ^= 1 << i
            y |= 1 << i
    return y


class Space:
    def __init__(self, degrees, edges):
        self.d = degrees
        self.edges = edges
        self.cells = tuple(range(len(degrees)))
        assert all(degrees[j] - degrees[i] in (1, 2, 4, 8) for i, j in edges)
        for i in self.cells:
            for a in range(1, 10):
                for b in range(1, 10 - a):
                    if a < 2*b:
                        assert self.act((a, b), i) == xor(
                            self.act(words(a+b)[j], i) for j in bits(normal((a, b))))

    @cache
    def square(self, d, i):
        if d == 0:
            return 1 << i
        u = d & -d
        if d == u:
            return sum(1 << j for p, j in self.edges if p == i and self.d[j] - self.d[i] == d)
        c = d - u
        return self.act((u, c), i) ^ xor(self.act((d-j, j), i) for j in range(1, u//2+1)
                                          if math.comb(c-j-1, u-2*j) & 1)

    @cache
    def act(self, word, i):
        if not word:
            return 1 << i
        return xor(self.square(word[0], j) for j in bits(self.act(word[1:], i)))

    @cache
    def operations(self, i, j):
        """Milnor basis elements with nonzero coefficient from cell i to j."""
        d = self.d[j] - self.d[i]
        if d < 0:
            return ()
        B = span(A.sq(w) for w in words(d))
        return tuple(a for k, a in enumerate(A.base[d]) if
                     xor((self.act(words(d)[t], i) >> j) & 1 for t in bits(B.lift(1 << k))))

    def gens(self, cells, n, s):
        # Stem 201 is omitted only for computing incoming first boundaries.
        # Such a generator would have to be on a top cell with zero outgoing action.
        for i in cells:
            a = n + self.d[i]
            if a > 200:
                assert a == 201 and self.d[i] == 7
                continue
            for _, _, k in groups[a, s]:
                yield {i: 1 << k}

    def first(self, cells, n, s, x):
        assert all(v < 1 << len(groups[n + self.d[i], s]) for i, v in x.items())
        out = {}
        for j in cells:
            b = n - 1 + self.d[j]
            assert b <= 200
            t = xor(1 << q[2] for q in groups[b, s+1] for (a, _, k), op, _ in dx[q]
                    for i, v in x.items() if n + self.d[i] == a and v >> k & 1
                    and op in self.operations(i, j))
            if t:
                out[j] = t
        return out

    def boundaries(self, cells, n, s):
        return span(pack(self.first(cells, n+1, s-1, x)) for x in self.gens(cells, n+1, s-1))


# Index cells in the order displayed in geometry.md.
W = Space([0,1,1,2,3,3,4,5,6,7,7],
          [(0,1),(0,3),(1,4),(2,5),(3,5),(3,6),(3,8),(4,6),(4,9),(5,10),(7,9),(8,10)])
PP = Space([-2,-1,0,1,1,3,5,7], [(0,1),(0,2),(1,4),(2,3),(3,5),(1,5),(4,6),(5,7),(6,7)])
QQ = Space([-1,0,1,2,3,6,7], [(0,1),(0,2),(1,3),(2,4),(3,4),(3,5),(4,6),(5,6)])
P, Q = (0,1,4,7,9), (0,2,3,5,8,10)
marked = (0,2,7)
V = tuple(i for i in W.cells if i not in marked)
w = {0:8, 2:16, 7:8}
lam = {6:9, 9:15, 10:44}
assert not W.first(W.cells, 194, 13, w)
assert all(not dot(pack(lam), x) for x, _ in W.boundaries(V, 192, 17).piv.values())
J = json.loads(archive.read("work/sub60/moore_d3/solution_joint.json"))["rows"]
for u, test, wanted in zip(marked, [37,1536,39], [[],[5518],[6065,6067]]):
    n = 194 + W.d[u]
    assert test == sum(x[u] for x in W.gens([u], 193, 16)
                       if dot(pack(lam), pack(W.first(V, 193, 16, x))))
    r = J[f"{n},13"]
    assert r["source_D2_fixed"] and r["target_B2_is_exact"]
    assert all(not dot(test, b) for b in r["target_B2_upper"])
    column = r["columns_hex"][r["source_cycles"].index(w[u])]
    factors = span(r["quotient_tests"]).lift(test)
    assert list(bits(xor(int(column[i], 16) for i in bits(factors)))) == wanted
    if n == 195:
        assert r["target_B2_upper"] == [12]
        assert [int(column[r["quotient_tests"].index(t)], 16) for t in (512, 1024)] == [0, 1 << 5518]
    print("Connecting test", n, test, wanted)


# Signed coefficients, retaining all paths before restriction to the two branches.
goals = []
def check_signed(T, n, s, x, y, bit, paths=()):
    row, found = set(), []
    for c, v in x.items():
        a = n + T.d[c]
        for i in bits(v):
            p = (a, s, i)
            for t, mask in y.items():
                d = T.d[t] - T.d[c]
                for j in bits(mask):
                    q = (a+d-1, s+2, j)
                    found.extend((c, 1<<i, t, 1<<j, g, left, right)
                                 for g, left, _ in dx[q] for z, right, _ in dx[g] if z == p)
                    row.symmetric_difference_update(("m",d,a,s,i,j,A.base[d].index(op))
                                                    for op in T.operations(c, t))
    assert sorted(found) == sorted(paths)
    goals.append(row ^ ({()} if bit else set()))


def singles(T, cells, n, s, x, wanted, free):
    B = T.boundaries(cells, n-1, s+2)
    for y in T.gens(cells, n-1, s+2):
        i, b = next(iter(y.items()))
        if free.get(i, 0) & b:
            continue
        assert all(not z & pack(y) for z, _ in B.piv.values())
        check_signed(T, n, s, x, y, dot(wanted.get(i, 0), b))


p0 = {4:16}
q0 = {3:64, 5:16, 8:532, 10:66}
def extension(T, Y, S, x, y, free, wanted):
    L = tuple(i for i in T.cells if i not in Y)
    assert len(L) == len(S) and [T.d[i] for i in L] == [W.d[j] for j in S]
    assert all(T.operations(i,j) == W.operations(p,q) for i,p in zip(L,S) for j,q in zip(L,S))
    assert not T.first(Y, 195, 12, x)
    # Exclude only the unknown stem-201 top when checking the first connection.
    assert T.first(L[:-1], 195, 12, x) == {i:w[j] for i,j in zip(L,S) if j in w}
    singles(T, Y, 195, 12, x, y, free)
    B = T.boundaries(L, 193, 15)
    d = T.first(L, 194, 14, y)
    assert not residue(B, pack(d) ^ pack({i:wanted[j] for i,j in zip(L,S) if j in wanted}))
    for i, v in free.items():
        for k in bits(v):
            assert not residue(B, pack(T.first(L, 194, 14, {i:1<<k})))
    print("Second connection", {j:d[i] for i,j in zip(L,S) if i in d}, "represents", wanted)


extension(PP, (0,1,4), P, {0:1}, {1:1024}, {4:22}, p0)
extension(QQ, (0,), Q, {0:4}, {0:1024}, {}, q0)
singles(W, W.cells, 194, 13, w, {}, {i:(65535 ^ 9 if i == 6 else 65535) for i in W.cells})

# Solve for the adjusted cochain on V.
v0 = {1:8, 3:1344, 4:18, 5:2, 8:100}
changes = [{6:2}, {4:2}, {3:2,8:2}, {4:16,9:64}]
bp, bq = (W.boundaries(S, 193, 15) for S in (P, Q))
def equations(x):
    parts = [pack(W.first(V, 193, 15, x)), x.get(6, 0) & 9]
    for S, B in [(P,bp), (Q,bq)]:
        parts.append(residue(B, pack({i:x[i] for i in S if i in x})))
    return sum(v << (176*i) for i, v in enumerate(parts))


E = Solver()
for x in W.gens(V, 193, 15):
    E.add(equations(x), pack(x))
assert (len(E.piv), len(E.zero)) == (38,21)
assert equations(v0) == (residue(bp, pack(p0)) << 352) ^ (residue(bq, pack(q0)) << 528)
B = W.boundaries(W.cells, 193, 15)
assert len(B.piv) == 17
for x in changes:
    assert not equations(x) and B.add(pack(x), 0)
assert all(not residue(B, y) for y in E.zero)
print("59 cochain entries, 38 conditions, 17 first boundaries, 4 remaining directions")

# The path lists below use left and right operation numbers as in corrections.md.
p, pp, q, qp = (197,16,6), (197,16,7), (198,16,1), (198,16,5)
d_paths = [(4,16,t,4,g,b,a) for t in (9,10) for g,b,a in [(p,64,2),(q,2,64)]]
c_paths = [(3,v,t,4,g,b,a) for t in (9,10)
           for v,g,b,a in [(64,p,64,3),(1024,p,64,64),(64,q,2,65)]]
pair = [(3,2,t,4,g,64,3) for t in (9,10) for g in (p,pp)]
pair += [(3,2,9,2,pp,64,3), (3,2,9,2,qp,2,65)]
for x, bit, paths in zip([v0]+changes, [1,0,0,0,1], [c_paths+d_paths, [], [], pair, d_paths]):
    check_signed(W, 193, 15, x, lam, bit, paths)

rows = read_rows(archive, "m", set().union(*goals))
@cache
def reduce_entry(t):
    if t in rows:
        return frozenset(m.xor(reduce_entry(v) for v in rows[t]))
    return frozenset([t])


# Last signed Moore identity of the filtration-17 proof in v17.md.
known_zero = ("m",0,174,10,2,0,0)
for i, row in enumerate(goals):
    rem = m.xor(reduce_entry(t) for t in row)
    assert rem == ({known_zero} if i == len(goals)-2 else set()), (i, rem)
print(len(goals), "signed tests using", len(rows), "triangular equations")
print("Signed values 1 0 0 0 1. Path counts 10 0 0 6 4.")
