"""Alternate comparison of p5518 and p2099. Pass the unpacked pre-simplify archive."""
import json
import sys
from collections import defaultdict
from functools import cache
from pathlib import Path
from zipfile import ZipFile

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(sys.argv[1]).resolve()
sys.path[:0] = [str(root / "batch_20261215/fiber"), str(root / "bounds_20261220/proofs")]
import mixed17 as m
from v17 import M, columns, read_rows
from binary import apply, bits, kernel

z = ZipFile(root / "batch_20261215/fiber/v17_data.zip")
m.init(z)
J = json.loads(z.read("work/sub60/moore_d3/solution_joint.json"))["rows"]

# The two middle positions in the sphere resolution tensored with two Moore factors.
lin = root / "work/lower"
dx, groups = m.res((lin / "lin38.res").read_bytes())
def labels(file):
    index = defaultdict(list)
    for line in (lin / file).read_text().splitlines():
        n, s, j, c, k = map(int, line.split())
        assert j == len(index[n, s])
        index[n, s].append((c,k))
    return index


S, T = labels("lin38.ids"), labels("m200.ids")
for n, s, label, b, t in [(193,12,376,1,4), (192,15,378,2,32)]:
    assert len(S[n,s]) == len(groups[n,s])
    i = S[n,s].index((0,label))
    assert 1 << T[n,s].index((0,label)) == b
    assert 1 << T[n+1,s].index((1,label)) == t
    assert columns(1, groups, dx, n, s)[i] == 0
    assert all(not (v >> i & 1) for v in columns(1, groups, dx, n, s-1))

# The signed entries at (193,12) and (194,12) giving D2(1,4)=0
# are those of Y and S^(-1) in detector.py.
assert not M(193,12,1)[0]
r = J["193,12"]
assert r["source_D2_fixed"] and r["target_B2_is_exact"] and not r["target_B2_upper"]
assert r["quotient_tests"] == [1 << i for i in range(10)]
column = r["columns_hex"][r["source_cycles"].index(1)]
assert [v for v,c in zip(r["quotient_tests"], column) if int(c,16)] == [2,8,64,128,512]
assert [apply(M(192,15,1), x) for x in [2,8,64,128,512]] == [0,16,0,0,0]

# Top test on the third target of (1,4) and on the third target of (8,0).
goals = []
for n,s,j in [(193,13,5), (194,14,10)]:
    assert all(not (v >> j & 1) for v in M(n,s+1,1))
    r = J[f"{n+1},{s-1}"]
    assert all(not (v >> j & 1) for v in r["target_B2_upper"])
    q = m.Q[n+4,s+3][j]
    for x in kernel(M(n,s,1)):
        inputs = {m.Q[n+4,s+1][i] for i in bits(x)}
        assert not any(p in inputs for g,_,_ in m.QD[q] for p,_,_ in m.QD[g])
        goals.append({("m",1,n,s,i,j,0) for i in bits(x)})
rows = read_rows(z, "m", set().union(*goals))
@cache
def reduce_entry(t):
    if t in rows:
        return frozenset(m.xor(reduce_entry(v) for v in rows[t]))
    return frozenset([t])


assert len(goals) == 12 and not any(m.xor(reduce_entry(t) for t in L) for L in goals)
print(len(goals), "degree-one signed tests using", len(rows), "triangular equations")

# Coextension and extension of eta. At the third targets only the bit 1024 is used.
assert apply(M(193,12,3,2),1) ^ apply(M(194,12,2),4) == 16
assert (apply(M(193,12,2),1), apply(M(193,12,3,3),1)) == (8,0)
assert sum(1 << i for i,v in enumerate(M(193,15,2)) if v & 1024) == 32
for x in [2,64,128,512]:
    assert not apply(M(192,15,3,2),x) & 1024
    assert bool(apply(M(192,15,3,3),x) & 1024) == (x == 2)


# The q comparison in the Moore source. Parameter 1983 is zero by v17.md.
def q(n,s,x,d=0):
    out = 0
    for u in m.Q[n+d,s]:
        a = m.xor(m.c(u,m.P[n,s][j]) for j in bits(x))
        a.discard(1983)
        assert a in (set(), {0})
        if a:
            out |= 1 << u[2]
    return out


def pair(n,s,x):
    b,t = divmod(x,1 << len(m.P[n,s]))
    return q(n-1,s,b), q(n,s,t) ^ q(n-1,s,b,1)


assert pair(199,14,4353) == (8,0)
assert all(pair(198,17,x) == (0,0) for x in [34,4,8,7344,256])
assert pair(198,17,8192) == (0,1024)
from chartcalc import D, d2, B
assert not d2(199,14,4353,1) and not B(199,14,1)
assert D(199,14,4353,1) == {7292:34,7293:4,1966:8,7167:8,2093:7344,2094:256,2099:8192}
print("The swap and the two eta maps identify p5518 with p2099.")
