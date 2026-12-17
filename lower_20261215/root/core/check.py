"""Local numerical inputs to the factorization of x61 eta in pi62(S^3)."""
import sys,json,hashlib,contextlib,io
from pathlib import Path
if not __debug__: raise SystemExit("Run with assertions.")
here=Path(__file__).resolve().parent
L=here.parents[1]; W=L.parent/'work'
sys.path[:0]=[str(L/'bockstein'),str(L/'geometry'),str(W/'baer')]
from cone_d2 import pull
from primary import Chart
from order_gate import Solve
from ranks import variables
D=Path(sys.argv[1]) if len(sys.argv)>1 else here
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
qchecks=[(55,13),(55,16),(55,19),(56,13),(56,15),(62,11),(62,13),(62,15),(62,16),(62,18),(63,15)]
for n,f in qchecks:
 assert cmp(n,f)==([1,1] if (n,f)==(62,11) else [1])
assert row(55)==dict.fromkeys([13,14,16,19,22,26,27],1)
assert row(57,0,7)=={6:1} and dim(56,9)==1 and d2(57,6)==[1]
assert d2(55,14)==[1]
one(51,12,322,9996)
one(51,21,437,9998)
one(51,25,531,9000)
one(51,26,552,9000)
assert (55+13)//5+1==14
assert all(not ss(51,f)for f in range(27,52))
# Earlier targets in the unstable rows must be empty, the indicated stable
# arrow nonzero and the unstable source a comparison isomorphism.
arrows=[(56,13,3,330,349),(56,15,4,350,392),
        (62,13,3,414,444),(62,15,4,445,503),(62,16,3,470,502),
        (63,15,3,471,504)]
for n,f,r,i,j in arrows:
 assert cmp(n,f)==[1]
 for a in range(2,r):
  assert not dim(n-1,f+a) or (a==2 and d2(n,f)==[0])
 assert dim(n-1,f+r)>0
 x,=ss(n-4,f-1)
 assert x[0]==i and x[1]=='0' and x[3]==10000-r
 assert (j,x[2],'0',r) in ss(n-5,f+r-1)
assert row(62,8,19)=={9:1,11:2,12:2,13:1,15:1,16:1,18:1}
assert op(62,9,4)==[2] and row(66,0,8)=={8:1} and d2(66,8)==[4]
one(58,10,380,9000)
assert not any(ss(59,f) for f in range(8))
one(59,8,369,9000)
assert op(56,9,4)==[1] and op(59,10,4)==[3,0]
assert d2(62,12)==[2,0]
assert '4 20 1' in (D/'bar.dims').read_text().splitlines()
assert '42 8 0 4 24' in (D/'bar.cov').read_text().splitlines()
assert [x for x in (D/'bar.prod').read_text().splitlines() if x.startswith('42 8 0 20 4 ')]==['42 8 0 20 4 0 1']
def inject(n):
 i,j=[(k+13)//5+1 for k in (n,n+1)]
 for r in range(2,5):
  i,j=max(i,j+r),max(j,i-r)
 assert 5*(i-1)>=(n-4)+25
 return i
assert inject(55)<=26 and inject(62)==20
checks=dict(
 sha256={s.name:digest(s) for s in [D/'cmp76.txt',D/'bar.prod',D/'d2.json',W/'baer/q198.res',W/'secondary/power28.alg']},
 U55=row(55),U62=row(62),
 comparison={f'{n},{f}':cmp(n,f)for n,f in qchecks},
 d2={f'{n},{f}':d2(n,f)for n,f in [(57,6),(55,14),(62,15),(66,8),(62,12)]},
 arrows_n_f_r_Msource_Mtarget=arrows,
 E5_inject_from={n:inject(n) for n in (55,62)},
 U62_11_Y56_nu_square=3,U62_12_Y42_bar_kappa=2,
 eta_factorization_coefficients='existential in F2; no choice among four required')
print(json.dumps(checks,indent=2))
