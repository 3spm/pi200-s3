"""Finite arithmetic of the filtration-eight degree-61 test."""
import sys,json,hashlib,contextlib,io
from pathlib import Path
if not __debug__: raise SystemExit("Run with assertions.")
here=Path(__file__).resolve().parent
L=here.parent; W=L.parent/'work'
sys.path[:0]=[str(L/'bockstein'),str(L/'geometry'),str(W/'baer')]
from cone_d2 import pull
from primary import Chart
from order_gate import Solve
from ranks import variables
D=Path(sys.argv[1]) if len(sys.argv)>1 else L/"root/core"
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
db=pull("C2_AdamsSS_t200.db")
def ss(k,s):
 return list(db.execute('select id,base,diff,level from C2_AdamsE2_ss where t-s=? and s=? order by id',(k,s)))
def one(k,s,i,l):
 assert ss(k,s)==[(i,'0','0' if l!=9000 else None,l)],(k,s,ss(k,s))
U=Chart(3,65,D/'u')
def dim(n,f):return len(U.row(n,f))
def row(n,a=0,b=65):return {f:dim(n,f) for f in range(a,b+1) if dim(n,f)}
def op(n,f,k):return U.op(n,f,k)
sec=Solve(D/'d2.json')
def d2(n,f):
 out=[]
 for i in range(dim(n,f)):
  c=0
  for j in range(dim(n-1,f+2)):
   a=sec.reduce([(n,f,i,0,j)])
   assert not a or a=={()},(n,f,i,j,a)
   if a:c|=1<<j
  out.append(c)
 return out
with contextlib.redirect_stdout(io.StringIO()):
 Q=variables([D/'cmp76.txt'])
def cmp(n,f):
 L=Q[n,f]
 assert max(L.values())<=1
 h=len(ss(n-4,f-1))
 assert len(L)==h*dim(n,f)
 return [sum(L[j,i]<<j for j in range(h)) for i in range(dim(n,f))]
assert row(62,0,6)=={} and dim(61,8)==1
assert row(60,10,19)=={10:2,11:1,12:1,13:1,14:1,15:1,17:1,18:1,19:1}
assert dim(62,10)==dim(60,16)==0
assert dim(61,12)==dim(61,10)==dim(61,13)==dim(61,17)==1
z={(61,8):[0],(61,9):[0,0],(61,10):[0],(61,13):[0],(61,14):[0,0],
 (61,17):[1],(62,12):[2,0],(60,8):[0,0],(60,11):[0],(60,9):[0],
 (59,11):[0,0],(60,12):[0]}
for a,b in z.items(): assert d2(*a)==b,(a,b,d2(*a))
eta={(61,8):[0], (60,11):[1], (60,8):[0,2], (59,11):[1,0]}
for a,b in eta.items(): assert op(*a,2)==b
q={(61,8):[0], (61,9):[0,1], (60,8):[0,1], (59,11):[1,0],
   (61,10):[1],(60,13):[1],(60,14):[1],(60,15):[1],
   (61,13):[1],(61,14):[1,2],(60,17):[1],(60,18):[1],
   (60,12):[0], (61,12):[0], (62,7):[0]}
for a,b in q.items(): assert cmp(*a)==b,(a,b,cmp(*a))
moore=[(56,7,3,326,340),(57,9,3,357,378),(56,14,3,411,441),
       (57,12,4,398,443),(57,13,4,413,468),(57,8,5,342,397),
       (58,6,4,334,367)]
for n,f,r,i,j in moore:
 x,=[v for v in ss(n,f)if v[0]==i]
 assert x[1]=='0' and x[3]==10000-r,(n,f,x)
 assert (j,x[2],'0',r) in ss(n-1,f+r)
assert ss(57,13)==[(412,'1','0',2),(413,'0','0',9996)]
i,j=[(n+13)//5+1 for n in [60,61]]
for r in (2,3,4): i,j=max(i,j+r),max(j,i-r)
assert (i,j)==(19,15) and 5*(i-1)>=56+25
# Shifted fiber G. Only the coefficient of Sq^1 Sq^2 modulo Sq^2 Sq^1
# in the a -> row 379 comparison equation will be used.
h0={(61,8):[0], (59,11):[0,0], (60,12):[0]}
for a,b in h0.items(): assert op(*a,1)==b
assert dim(61,11)==0 and ss(58,7)==ss(58,8)==[]
for v in [(58,6,334,9996),(57,8,342,9995),(57,9,357,9997),
          (57,10,367,4),(58,9,368,9000),(57,11,379,9000),
          (55,10,340,3),(56,13,397,5)]:
 one(*v)
assert list(db.execute('select d2 from C2_AdamsE2_basis where id=368'))==[('',)]
sys.path.insert(0,str(W/'secondary'))
from milnor import Algebra
A=Algebra(4)
assert A.base[1]==[1] and A.base[2]==[2] and A.base[3]==[3,64]
sq12,sq21=A.mul(1,2),A.mul(2,1)
assert (sq12,sq21)==(1,3)
mr=W/'baer/q198.res'
keys=[]; arrows={}
with mr.open() as stream:
 next(stream)
 for l in stream:
  n,f,k,r,*terms=map(int,l.split())
  if f>11:break
  assert len(terms)==2*r
  if (n,f,k)==(57,11,0):
   arrows={keys[a]:b for a,b in zip(terms[::2],terms[1::2])}
  keys.append((n,f,k))
assert arrows[55,10,0]==sq12^sq21 and arrows.get((57,10,0),0)==0
assert [(u,v) for u in range(2) for v in range(2)
        if (sq12*u)^(sq21*v)==arrows[55,10,0]]==[(1,1)]
def pack(x):return {f'{a[0]},{a[1]}':b for a,b in x.items()}
print(json.dumps(dict(U60=row(60,10,19),U62incoming=row(62,0,6),d2=pack(z),eta=pack(eta),
 q=pack(q),moore=moore,injective_from=i,h0=pack(h0),
 moore_res_sha256=digest(mr),milnor_340_to_379=arrows[55,10,0],
 milnor_367_to_379=0,shifted_fiber_h0_w=379,
 shifted_fiber_61_10=0,shifted_fiber_61_11_d2=0,
 conclusion='U(61,8) survives under the tower and chart hypotheses'),indent=2))
