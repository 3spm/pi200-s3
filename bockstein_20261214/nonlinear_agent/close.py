"""Rebuild the nonlinear subsystem without historical point specializations.

An ANF equation is a set of terms. 0 denotes 1, 1..65535 variables, and
(j<<16)+i means p_i p_j where 0<i<j. Affine XOR masks use bit zero for one.
"""
import sys,json,itertools,hashlib,collections
from pathlib import Path
from functools import cache
from zipfile import ZipFile
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from inputs import BASE,ROOT,PROMOTED,HOME_ZIP
from family import Affine,promoted,chart_rows
from binary import bits,dot,Solver,basis,rank,annihilator,kernel,apply,rows
SWARM=BASE/'swarm'
MAX=1<<16;M=(1<<6383)-1;CMP=12000
def read(name):
 p=ROOT/name
 if p.exists():return json.loads(p.read_text())
 with ZipFile(HOME_ZIP)as z:return json.loads(z.read(name))
def mul(a,b):
 if a>b:a,b=b,a
 if not a or a==b:return b
 assert b<MAX
 return (b<<16)|a
def product(a,b):
 if not a or not b:return set()
 if a==1 or a==b:return set(bits(b))
 if b==1:return set(bits(a))
 q=set()
 for i in bits(a):
  for j in bits(b):q.symmetric_difference_update((mul(i,j),))
 return q
def symbols(p):
 return {x for k in p for x in (k&(MAX-1),k>>16)if x}
def val(p,x):return sum(((x>>(k&(MAX-1)))&1)*((x>>(k>>16))&1)for k in p)&1
def combine(C,x):
 r=0
 for i in bits(x):r^=C[i]
 return r
def decode(r):return [[int(a,16)for a in c]for c in r['columns_hex']]
def evaluate(C,p):return [sum(dot(x,p)<<i for i,x in enumerate(c))for c in C]
def split(s,x):
 y,z=0,0
 while x:
  if x&-x in s.pivots:
   v,c=s.pivots[x&-x];x^=v;y^=c
  else:z^=x&-x;x^=x&-x
 return y,z
def affine_hull(vals,d):
 it=iter(vals);o=next(it,None)
 if o is None:raise ValueError('empty affine hull')
 return [h<<1|dot(h,o)for h in annihilator(basis(x^o for x in it),d)]
def complete(r):return r.get('source_cycle_domain_complete',r.get('source_cycles_exact'))
def matrix_read(tag):return read('work/sub60/'+('operations/d3_joint_solution.json'if tag=='U'else'moore_d3/solution_joint.json'))['rows']
def matset():return {tag:matrix_read(tag)for tag in ('U','M')}
def rawimages():return read('filtration20_26_workspace/audit_higher/constant_boundary_projection.json')['raw_image_requirements']
def comparison():return read('work/global_rank_20261213/coherence/global_exact_nu_d3.json')['equations']
def capmap():
 return {'200,21':1,'200,23':1,'200,24':1,'200,25':1,'200,27':2,'200,29':1,'200,30':1,'200,31':1,'201,14':1,'201,19':1,'201,20':2,'201,21':1,'201,23':1,'201,24':2,'201,25':2,'201,27':2,'201,29':1}

class System:
 def __init__(self,files=(),ep=False,stats=True):
  self.P,self.old=promoted()
  self.poly=[];self.xors=[];self.ep=ep
  self.cnt=collections.Counter()
  self.count=13000
  self.tags=[];self.stats=stats;self.files=files
  self.legacy=self.old
  for filename in files:
   data=json.loads((SWARM/(filename+'.json')).read_text())
   for x in data.get('xor',[]):self.add(int(x,16),filename)
   for poly in data.get('poly',[]):
    p=set()
    for mon in poly:
     assert len(mon)<=2
     k=mul(*mon)if len(mon)==2 else mon[0]
     p.symmetric_difference_update((k,))
    self.push(p,filename)
  self.check('inputs')
  self.snapshot=set(self.P.pivots)
 def log(self,*a):
  if self.stats:print(*a,flush=True)
 def check(self,tag):
  self.log(tag,'linear',len(self.P.pivots),'polys',len(self.poly),'chart rank',sum(k<=6382 for k in self.P.pivots),'aux',self.count-13000)
 def var(self):
  self.count+=1
  assert self.count<MAX
  return 1<<self.count
 def push(self,p,tag):
  if not p:return
  if max(p)<MAX:self.add(sum(1<<i for i in p),tag)
  else:self.poly.append(p);self.tags.append(tag)
 def add(self,x,tag):
  if x and self.P.add(x):
   self.xors.append((tag,x));self.cnt[tag]+=1
 def read(self):
  self.data=matset()
  self.C={t:{k:decode(r)for k,r in rs.items()}for t,rs in self.data.items()}
 def q2(self):
  r=self.data['U']['201,24'];C=self.C['U']['201,24']
  Q=Solver(r['quotient_tests']);K=Solver(r['source_cycles']);test=Q.coordinates(1)
  a,b=[combine([combine(col,test)for col in C],K.coordinates(x))for x in (4,8)]
  self.push(product(a^1,b^1),'Q2')
  for a,b in [(3128,3129),(3362,3363)]:self.push(product((1<<a)^1,(1<<b)^1),'OR')
 def endpoints(self):
  for k,C in self.C['U'].items():
   n,s=map(int,k.split(','))
   if n not in (200,201)or not(11<=s+(3 if n==201 else 0)<=36):continue
   cap=capmap().get(k,0)
   if not cap:
    for c in C:
     for x in c:self.add(x,'zero-'+k)
   elif cap==1:
    for a,b in itertools.combinations(C,2):
     for i,j in itertools.combinations(range(len(a)),2):
      self.push(product(a[i],b[j])^product(a[j],b[i]),'minors-'+k)
  self.check('cap1')
 def local_ranks(self):
  for k,cap in capmap().items():
   C=self.C['U'][k]
   if not C or not C[0]:continue
   s=Solver();z=[]
   for c in C:
    for x in c:
     x=self.P.reduce(x)
     if not s.contains(x&~1):s.append(x&~1)
     z.append((s.coordinates(x&~1)<<1)|(x&1))
   d=len(s)
   if d==0:
    assert rank(evaluate(C,self.P.extend()))<=cap
    continue
   assert d<=15,(k,d)
   m=len(C[0]);n=len(C)
   p=[(1<<i,1<<j)for i,j in itertools.combinations(range(d),2)]
   def vals():
    for t in range(1<<d):
     v=sum(dot(x,(t<<1)|1)<<i for i,x in enumerate(z))
     if rank([(v>>(i*m))&((1<<m)-1)for i in range(n)])>cap:continue
     yield t|sum((bool(t&a)and bool(t&b))<<(d+i)for i,(a,b)in enumerate(p))
   for e in affine_hull(vals(),d+len(p)):
    poly={0}if e&1 else set()
    for i in bits(e>>1):
     if i<d:poly^=set(bits(s.original[i]))
     else:
      a,b=p[i-d];poly^=product(apply(s.original,a),apply(s.original,b))
    self.push(poly,'rank-'+k)
  self.check('caps')
 def squares(self):
  # Exact rank test E(ker R) subset J iff E=T R + J Y for auxiliary T,Y.
  pairs=collections.Counter()
  for t,rs in self.data.items():
   for k,r in rs.items():
    mid=','.join(map(str,r['target']))
    if mid not in rs:continue
    nxt=rs[mid];K=nxt['source_cycles'];B=r['target_B2_upper'];Q=r['quotient_tests']
    full=complete(nxt);exact=r['target_B2_is_exact'];h=len(nxt['quotient_tests'])
    if not(full or all(Solver(K).contains(x)for x in B)):
     assert h==0;continue
    pairs[t]+=1
    L=[sum(dot(q,x)<<i for i,q in enumerate(Q))for x in K]
    s=Solver(L);S=[];R0=[]
    for i in range(len(Q)):
     a,b=split(s,1<<i)
     assert apply(L,a)^b==1<<i
     S.append(a);R0.append(b)
    A=[[self.P.reduce(x)for x in c]for c in self.C[t][k]]
    C=[[self.P.reduce(x)for x in c]for c in self.C[t][mid]]
    J=[[combine([c[j]for c in C],x)for j in range(h)]for x in s.kernel]
    if exact:
     for col in J:
      for x in col:self.add(x,'B2-'+t)
     J=[]
    J=[c for c in J if any(c)]
    R=[[combine(c,x)for x in rows(R0,len(Q))]for c in A]
    if full:
     for col in R:
      for x in col:self.add(x,'im-'+t)
     R=[[]for c in A]
    T=[[self.var()for _ in range(h)]if any(c)else[0]*h for c in zip(*R)]
    for i,c in enumerate(A):
     u=[combine(c,x)for x in rows(S,len(C))]
     Y=[self.var()for j in J]
     for j in range(h):
      p=set()
      for a,b in zip(u,C):p^=product(a,b[j])
      for a,b in zip(R[i],T):p^=product(a,b[j])
      for a,b in zip(Y,J):p^=product(a,b[j])
      self.push(p,'square-'+t)
  assert pairs==dict(U=813,M=1632)
  self.check('squares')
 def compare(self):
  eqs=comparison();assert len(eqs)==14321
  for eq in eqs:
   poly=set()
   for k,c in eq['symbolic_d3_coefficients_hex'].items():
    v=self.P.reduce(int(c,16));q=1 if not int(k)else(1<<(CMP+int(k)))
    poly^=product(v,q)
   self.push(poly,'comparison')
  self.check('comparison')
 def images(self):
  count=0
  for k,r in rawimages().items():
   for y in r['target_quotient_masks']:
    count+=1
    C=decode(r);assert C==self.C['M'][k]or all(self.P.reduce(a^b)==0 for c,d in zip(C,self.C['M'][k],strict=True)for a,b in zip(c,d,strict=True))
    V=[self.var()for c in C]
    for j in range(len(r['quotient_tests'])):
     p={0}if y>>j&1 else set()
     for x,c in zip(V,C):p^=product(x,self.P.reduce(c[j]))
     self.push(p,'image-'+k)
  assert count==91
  self.check('images')
 def linearize(self):
  residual=self.poly
  for turn in range(40):
   old=len(self.P.pivots);basis={}
   @cache
   def reduce(i):return self.P.reduce(1<<i)
   @cache
   def mon(k):return set(bits(reduce(k)))if k<MAX else product(reduce(k&(MAX-1)),reduce(k>>16))
   for orig in residual:
    p=set()
    for k in orig:p^=mon(k)
    while p:
     top=max(p)
     if top<MAX:
      self.add(sum(1<<k for k in p),'degree2');break
     if top not in basis:
      basis[top]=p;break
     p^=basis[top]
   residual=list(basis.values())
   self.log('linearization',turn,len(self.P.pivots)-old,'remain',len(residual))
   if old==len(self.P.pivots):break
  self.remain=residual
  self.check('linearized')
 def go(self):
  self.read();self.q2()
  if self.ep:self.endpoints()
  self.squares();self.compare();self.images()
  if self.ep:self.local_ranks()
  self.linearize()
  return self
DEFAULT=['core','fiber_check','mixed','compatibility','compatibility_joint','tail_next','fiber_wide','r_join']
if __name__=='__main__':
 files=[s for s in sys.argv[1:]if not s.startswith('--')]or DEFAULT
 S=System(files,'--ep'in sys.argv).go()
 print('rank effects',S.cnt)
 for j,v in sorted(S.P.pivots.items()):
  if j<=6382 and j not in S.snapshot: print(j,list(bits(v)))
