"""Projections and d3 tests in degree 198. Use the source folder as argument."""
from pathlib import Path
import sys,contextlib,io
base=Path(sys.argv[1]).resolve()
if not __debug__:raise RuntimeError('Assertions required')
sys.path.insert(0,str(base/'batch_20261215/transfer'))
from plane16check import *
with contextlib.redirect_stdout(io.StringIO()):
    t=setup()
M=t.m
P=t.P
# Primary evaluation on the suspended projective spectrum.
sys.path.insert(0,str(base/'work/secondary'))
from milnor import Algebra
A=Algebra(10)
@cache
def words(t,k=256):
 if not t:return ((),)
 return tuple((a,)+w for a in range(min(t,k),(t+1)//2-1,-1)for w in words(t-a,a//2))
@cache
def evaluate_cell(j,k,v):
 cols=[A.sq(w)for w in words(k)]
 assert len(cols)==rank(cols)==len(A.base[k])
 mask=Solver(cols).coordinates(v)
 y=0
 for i in bits(mask):
    x=j
    for d in reversed(words(k)[i]):
        if (x&d)!=d:break
        x+=d
    else:y^=1
 return y
G=[];edges=[]
for line in (base/'bockstein_20261214/left/full21.res').read_text().splitlines()[1:]:
 n,s,i,r,*v=map(int,line.split())
 G.append((n,s,1<<i))
 for a,b in zip(v[::2],v[1::2],strict=True):
   if n-G[a][0]<=8:edges.append((G[a],G[-1],b))
def projective_action(n,s,i,bottom):
 return [(z,b)for u,(z,f,b),v in edges if u==(n,s,i) and bottom<=z+1<=bottom+7 and evaluate_cell(n-bottom-1,z+1-n,v)]
assert projective_action(190,12,2,190)==[]
assert projective_action(190,13,4,190)==[(191,16),(195,8)]
for n,i in [(191,16),(194,2),(195,8),(196,4)]:assert projective_action(n,14,i,189)==[]
assert [(u,v)for u,w,v in edges if w==(197,16,2)]==[((190,15,2),5)]
assert Solver([A.sq(w)for w in words(8)]).coordinates(5)&1
print('PASS primary correction, pure representatives and final bit-2 test')
for key in [(0,192,14),(0,198,13),(0,198,14),(0,197,14),(0,196,14),(0,194,14),(1,191,12)]:
 assert not any(fixed(M[key]))
# Hidden product of mask 2 with nu.
assert not apply(P.Q(194,14,4),2)
nu=P.raw(4,198,14)[0].index(2<<P.dim[198,14])
assert not any(M[4,198,14][nu])
assert P.raw(1,191,12)[0]==[1,2,4,8,16]
print('PASS cone extension over nu and second boundary tests')
v=V(t)
assert data(t,v,0,198,13)==({1:{},2:{2086:49,2087:18,2088:20,2092:64},4:{1596:20}},[])
assert data(t,v,0,197,13)==({2:{1596:4},4:{}},[])
assert list(c.split_cols(R(m).mat(198,13)))==[{}, {37:2},{0:2}]
assert fixed(R(m).mat(197,16))==[34,0,4,0,0,32,0]
for e0 in (0,1):
 for z in range(16):
    hit=apply([49,18,20,64],z)
    if z&2 or apply([34,0,4,0,0,32,0],hit)!=e0*4:continue
    assert hit^e0*20 in (0,64)
print('PASS normalized third differential has possible image only 0 or 64')
