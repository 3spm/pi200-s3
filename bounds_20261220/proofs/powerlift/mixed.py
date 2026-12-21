"""Mixed naturality using an ordinary and a Moore comparison. Run in this directory."""
if not __debug__:raise RuntimeError('Run with assertions')
from check import run as compute
from pathlib import Path
import sys,os
base23=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(base23/'source/batch_20261215/transfer'))
from plane16check import *
with contextlib.redirect_stdout(io.StringIO()):
 t=setup()
for i in [2251,2257,2433]:t.tx.add((1<<i)^1)
P=t.P
import gzip,json
from collections import defaultdict
def load(file):
 data=json.loads(gzip.decompress(open(file,'rb').read()))
 w,l,s,r=data['window']
 C={(d,n,f,i,j):tuple(x)for d,n,f,i,j,a,x in data['data'] if not a and d in [0,1,2,4,8]}
 return C,w,l,s,r
def action(key,C,W=-1,F=0):
 k,n,s=key
 h=n+W;f=s+F
 D=defaultdict(list)
 for v in P.raw(k,n,s)[0]:
    y=defaultdict(int)
    def use(src,d,inp,shift):
       for i in bits(inp):
        for j in range(P.dim[src+d+W,f]):
            for a in C.get((d,src,s,i,j),()):y[a]^=1<<(shift+j)
    m=P.dim[n,s]
    use(n,0,v&((1<<m)-1),0)
    if k and v>>m:
        use(n-k,0,v>>m,P.dim[h,f])
        use(n-k,k,v>>m,0)
    for a in y:
        if a not in D:D[a]=[0]*len(P.raw(*key)[0])
    idx=P.raw(*key)[0].index(v)
    for a,r in y.items():D[a][idx]=P.project(k,h,f,r)
 D.setdefault(0,[0]*len(P.raw(*key)[0]))
 return D
def commute(file,W=-1,F=0):
 C,width,low,lo,hi=load(file)
 count=0;old=len(t.piv),len(t.new)
 for key in t.alloc:
    k,n,s=key;a=k,n+W,s+F
    if s+3>hi or s<lo or k>width or n-1-k<low or a not in t.alloc:continue
    M=action(key,C,W,F)
    N=action((k,n-1,s+3),C,W,F)
    U=t.source(*key);V0=t.source(*a)
    X=t.target(k,n-1,s+3);Y=t.target(k,n-1+W,s+3+F)
    inputs=U.reps+U.boundaries
    H=annihilator(V0.reps+V0.boundaries,P.dim2(*a))
    D=[M[z] for z in M if z]
    inputs=compose(inputs,kernel([sum(apply(q,v)<<(i*40)for i,q in enumerate(D))^(sum(dot(g,apply(M[0],v))<<i for i,g in enumerate(H))<<(40*len(D)))for v in inputs]))
    tests=annihilator(Y.boundaries+compose(N[0],X.boundaries)+[b for z in N if z for b in compose(N[z],X.reps+X.boundaries)],P.dim2(k,n-1+W,s+3+F))
    for x in inputs:
     y=V0.project(apply(M[0],x))
     for a0 in tests:
        v=sum(dot(a0,b)<<i for i,b in enumerate(compose(N[0],X.reps)))
        u=sum(dot(a0,b)<<i for i,b in enumerate(Y.reps))
        eq=t.eq(key,U.project(x),v)^t.eq(a,y,u)
        if eq:count+=1;t.add(eq,0,('R',k,n,s,x,a0))
 print('R',old,'now',len(t.piv),len(t.new),count)
commute(base23/'source/bockstein_20261214/left/r16.txt.c.gz')
vals=V(t)
from itertools import product
def get(k,n,s):
 return data(t,vals,k,n,s)
def testcol(D,x,h):
 v=0
 for j in bits(x):
    for a,y in D[1<<j].items():
        if dot(y,h):v^=1<<a
 return v
D,B=get(0,201,20)
C,E=get(1,201,20)
assert not B and E==[34] and set(C)==set(units(10))
assert testcol(D,1,4)==testcol(D,4,4)==1<<2434
assert [testcol(C,x,4)for x in units(10)]==[1<<2434,0,1<<2434]+[0]*7
assert all(v in (1,2,4)for x in C for v in C[x].values())
assert all(y==1 for y in C[64].values()) and all(y==2 for y in C[128].values())
assert not C[256] and not C[512]
assert D[8].get(0)==16 and set(D[8])<={0,2447}
Q,Bq=get(0,200,23)
assert Bq==[16] and Q=={1:{0:4},2:{2360:32},4:{2249:32},8:{0:32},16:{}}
assert P.dim[201,20]==6 and P.dim[200,23]==5
assert set(P.Q(200,22,1))<={0,8,16,24}
assert all(not t.m[0,200,23][i][j] for i in range(5)for j in range(P.dim[199,25]))
D1,B=get(0,201,27)
C1,E=get(1,201,27)
assert B==[64] and E==[2080] and D1[8]=={0:16}
assert P.dim[201,27]==4 and P.dim[200,30]==7
assert all(not dot(x,16)and not dot(x,2080)for x in P.Q(200,29,1))
assert C1[4]==C1[512]=={0:32} and C1[8]=={0:16}
assert C1[1024]=={2276:16,0:32,2277:32}
D2,B=get(0,199,26)
assert not B and D2[9]=={2276:2,2277:4}
print('Ordinary and Moore source checks complete')
import tempfile
with tempfile.TemporaryDirectory()as work:
 a=compute(Path(work),True,12,31)
def col(n,s,i):
 m=P.dim[n,s]
 return [a[n,s,1000+j,i]for j in range(m)]+[a[n,s,j,i]for j in range(P.dim[n-1,s])]
def read_symbol(n,s,i,h):
 z=0
 for bit in bits(h):z^=col(n,s,i)[bit]
 return z
u=a[201,20,1000,0]
assert col(201,20,0)[:5]==[u,1,1,0,0] and col(201,20,0)[6:]==[1,1,0,0]
assert [read_symbol(200,23,i,4)for i in range(5)]==[0,0,u,0,0]
assert col(201,27,3)==[0,0,1,u^1,0,0,0,0,0,1,1]
for i in [4,6]:
 assert read_symbol(200,30,i,16)==(u if i==4 else 0)
 assert read_symbol(200,30,i,2080)==(1 if i==4 else 0)
sol=[]
for v,w,p,r,q in product(range(2),repeat=5):
 z=198^(32*w)^v
 if ((v&p)^((v^1)&p)):continue
 if v!=(1^v^r) or 1!=(1^q):continue
 sol.append((p,r,q))
assert sol==[(0,1,0)]*4
print('PASS p2434 = 0 and d3 U(199,26)[9] = 2')
