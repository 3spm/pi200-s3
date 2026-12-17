"""Check the two extra rows of the signed R comparison and the bottom correction.
The separate V14 d3 columns used here are supplied by the two mlrun branches.
"""
from pathlib import Path
import sys,json
here=Path(__file__).resolve().parent
sys.path[:0]=[str(here.parent/'fiber'),str(here.parents[1]/'bockstein_20261214/theory_agent')]
import v17 as v
from zipfile import ZipFile
from binary import dot,bits,apply
with ZipFile(v.HOME_ZIP) as src:v.m.init(v.Inputs(src))
def test(d,b):
    out=[]
    for p in v.m.P[199,18]:
        a=v.xor(v.m.c(q,p) for q in v.m.Q[199+d,18] if dot(b,1<<q[2]))
        assert not a-{0}
        out.append(int(0 in a))
    return sum(x<<i for i,x in enumerate(out))
assert (test(0,2),test(1,3))==(14,2)
assert v.U(199,18,3,2)==[0,2,4,4,0,0,0]
assert not any(v.U(199,18,1))
assert not any(v.U(200,17,1)+v.U(200,16,1))
assert [dot(3,x) for x in v.qcols(200,18)]==[dot(8,x) for x in v.U(200,18,2)]==[0,1,0,0,0]
import hidden_certificate as h
from family import constrained
from inputs import CERT
from r_join import R
from moore import symbols,evaluate
m,_=constrained(CERT/'wide_affine.json.gz')
r=R(m)
M=r.mat(200,18)
assert not symbols(M)
assert evaluate(M,1)==[0,0,92,0,0]
assert not any(dot(u,92) for u in [12,32])
assert not any(m.data.m[200,16,0][i][j] for i in range(4) for j in range(7))
z=(200,17,2)
assert not any(h.c(q,z)for q in h.Q[200,17])
goal={h.h((200,18,j),z)for j in (2,3)}
for a,b,i in json.loads((here/'early17hidden.json').read_text()):
    goal.symmetric_difference_update(h.mixed(tuple(a),tuple(b))[i])
assert not goal
print('PASS joint bottom correction [12], hidden R on mask 4 killed by [12]')
