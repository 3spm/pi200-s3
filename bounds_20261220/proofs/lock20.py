"""Check the moving parts of the filtration-20 argument against Pi200-New-Chat."""
from pathlib import Path
import sys
root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]/"source"
sys.path.insert(0, str(root/"batch_20261215"/"transfer"))
from jumpcones import *
from verify import R, fixed

def product_d2(k, n, s, bottom):
    """Apply d2 on the two-cell source, with zero top correction."""
    key = (k,n,s)
    target = (k,n-1,s+2)
    v = P.project(*key, bottom << P.dim[n,s])
    assert apply(P.raw(*key)[0], v) == bottom << P.dim[n,s]
    col = combination(M[key], v, P.dim2(*target))
    return {j: apply(P.raw(*target)[0], sum(((a >> j) & 1) << i for i,a in enumerate(col)))
            for j in bits(symbols([col])|1) if any((v>>j)&1 for v in col)}

def third_zero(n,s,x):
    rec = chart[f"{n},{s}"]
    assert rec["target_B2_is_exact"] and not rec["target_B2_upper"]
    assert rank(rec["quotient_tests"]) == rec["target_dimension"]
    assert x in rec["source_cycles"]
    assert all(chart_value(rec,x,h) == 0 for h in rec["quotient_tests"])

with ZipFile(here/'seven-inputs.zip') as a, ZipFile(here/'cells.zip') as b, tempfile.TemporaryDirectory() as name:
    class Join:
        def read(self,key): return b.read(key)
        def open(self,key): return (a if key in a.namelist() else b).open(key)
    sec.HERE=Path(name)
    P=c.Primary(Join())

M=coeffs()
r=R(m)
def d2(n,s): return fixed(M[0,n,s])
def eta(n,s): return P.Q(n,s,2)

# The normalized coextension on the Moore source with top cell 201.
assert fixed(r.mat(201,14))[:2] == [67,56]
assert rank([67,56,68,2,8,16]) == 6
assert kernel(d2(200,14)) and rank(kernel(d2(200,14))) == 6
assert not any(compose(d2(200,14), [67,56,68,2,8,16]))
co = next(op for name, op in sec.mixedops() if name == "co2C1")
A=P.raw(1,201,14)[0]
B=P.map(co,201,14)
assert P.dim[201,14] == 7
D=fixed(M[1,201,14])
assert A == [1,2,4,8,16,32,64,256,640,1024,2048,4096,8320]
assert B == [0,0,0,32,64,0,0,0,16,0,0,0,0]
assert [A[j] for j,v in enumerate(D) if v] == [16]
allowed=compose(kernel(D),kernel([apply(A,x) >> 7 & ~26 for x in kernel(D)]))
assert basis(compose(B,allowed)) == [32]
print("PASS normalized Moore coextension lands in <32>")

# A partial lift on Y14 and the nu product with symbol 32.
assert not any(M[0,199,14][5])
third_zero(199,14,32)
assert P.Q(199,14,4)[5] == 32
print("PASS Y14[32] lifts through 17 and has nu symbol W15[32]")

# R on the eta cofiber forces p180 = 0.
assert d2(202,16) == [64,64,64,0]
assert not any(eta(202,16) + eta(202,17))
assert not any(fixed(r.mat(202,16)))
assert not any(d2(203,16))
assert apply(fixed(r.mat(203,18)),8) == 24
assert eta(201,17) == [0,32,0]
assert not Solver(eta(201,17)).contains(24)
assert kernel(d2(202,16)) == [3,5,8]
assert [product_d2(2,204,16,x) for x in (3,5,8)] == [{180:8},{180:8},{}]
print("PASS R on Ceta forces p180 = 0 and kills the hidden eta of every W16 second cycle")

# The tested symbol at X20 and the primary data for lock20boundary.
assert fixed(r.mat(200,20)) == [0,0,4,4]
assert eta(200,20) == [0,0,2,0]
assert product_d2(2,202,20,2) == {0:8}
assert not any(dot(10,v) for v in eta(200,21)+d2(202,20))
assert kernel(d2(201,22)) == [2,4,8,16]
assert not any(eta(201,22))
assert [product_d2(2,203,22,x) for x in (2,4,8,16)] == [{0:8},{},{0:8},{}]
assert not any(dot(8,v) for v in eta(201,23)+d2(203,22))
assert eta(202,18) == [0,0,0,0,0,1]
assert eta(202,19) == [4,8,8,0,16] and not any(d2(202,19))
assert not any(d2(204,18))
print("PASS hidden tests on X20[2], Z22 and the primary columns at W18 and W19")
eq=promoted()[0]
for group in ("core","fiber_wide","r_join","hidden_right","compatibility_joint",
              "fiber_sigma","fiber_left","beta","mixed196","direct694"):
    for row in json.loads((old/"swarm"/(group+".json")).read_text())["xor"]:
        eq.add(int(row,16))
for s in (20,21):
    rec=chart[f"203,{s}"]
    assert rec["source_cycles_exact"] and rec["target_B2_is_exact"]
    assert rec["source_cycles"] == units(P.dim[203,s])
    assert 8 in rec["quotient_tests"] and all(not dot(8,v) for v in rec["target_B2_upper"])
    for x in rec["source_cycles"]:
        assert eq.reduce(chart_value(rec,x,8)) == int(s == 20 and x in (1,2))
        if s == 20:
            assert rank(rec["quotient_tests"]) == rec["target_dimension"]
            assert all(eq.reduce(chart_value(rec,x,h))==dot(h,8 if x in (1,2) else 0)
                       for h in rec["quotient_tests"])
print("PASS U(203,20) third cycles <3,4,8,16> and U(203,21) third images miss bit 8")
