"""Regenerate finite-source secondary checks from the original sphere resolution."""
import sys,os,subprocess,json,tempfile
from pathlib import Path
from collections import defaultdict,Counter
from functools import cache
if not __debug__:raise RuntimeError('Use assertions')
here=Path(__file__).resolve().parent
base=Path(sys.argv[1]).resolve()
sphere=base/'bockstein_20261214/left/full21.res'
sys.path.insert(0,str(base/'work/secondary'))
from milnor import Algebra,sub,bits,add
A=Algebra(21)
def parity(v,x):return (v&x).bit_count()%2
@cache
def words(t,k=256):
 if not t:return ((),)
 return tuple((a,)+w for a in range(min(t,k),(t+1)//2-1,-1)for w in words(t-a,a//2))
class CellModule:
 def __init__(self,kind):
    self.kind=kind
    self.deg=list(range(8)) if kind=='projective' else [0,1,3]
 @cache
 def sq(self,d,x):
    if not d:return x
    value=0
    for j in bits(x):
      n=self.deg[j]
      if self.kind=='projective':
        if n+d<=7 and ((n-1)&d)==d:value^=1<<(n+d)
      elif (j,d)==(0,1):value^=2
      elif (j,d)==(1,2):value^=4
    return value
 @cache
 def chi(self,d,x):
    return x if d==0 else add(self.sq(i,self.chi(d-i,x))for i in range(1,d+1))
 def act(self,w,x):
    for d in reversed(w):x=self.sq(d,x)
    return x
@cache
def cod(k,i,j):
 if not k:return int(i==j)
 B={}
 for w in words(k):
  v=A.sq(w);u=(M.act(w,1<<i)>>j)&1
  while v:
   b=v.bit_length()-1
   if b not in B:B[b]=(v,u);break
   v^=B[b][0];u^=B[b][1]
 y=0
 for b,(v,u) in sorted(B.items()):
  if parity(y,v)!=u:y|=1<<b
 return y
@cache
def delta(r,t,i,j):
 k=M.deg[j]-M.deg[i]
 if k<0 or k>t:return 0
 v=0
 for a in A.vec(r,t):
  for b in A.vec(cod(k,i,j),k):
   x=sub(a,b)
   if x>=0:v^=A.code(x)
 return v
def work(tag,cells,tmax=200,cref=190,smax=16,low=180,smin=10):
 S=max(M.deg[i]for i in cells)
 dx={};cyc={};orig={};rows=defaultdict(list)
 with sphere.open()as f:
  next(f)
  for r,l in enumerate(f):
   n,s,i,z,*w=map(int,l.split());assert len(w)==2*z
   for j in cells:
    t=n+s+S-M.deg[j];x=(s,t,-M.deg[j],j,i)
    if n<low-S or s<smin-1 or n>tmax or s>smax+1:continue
    cyc[x]=(n,s,i,j);orig[r,j]=x;rows[s,t].append(x)
    row=dx[x]={}
    for a,v in zip(w[::2],w[1::2]):
     for k in cells:
      b=orig.get((a,k))
      if b is None:continue
      z=t-b[1]+M.deg[j]-M.deg[k]
      if z>21:continue
      u=delta(v,z,k,j)
      if u:row[b]=u
 gone={}
 def plus(q,b,v):
  if not v:return
  q[b]=q.get(b,0)^v
  if not q[b]:del q[b]
 def addprod(q,t,v,k,value):
  for b,u in value.items():
   if t-b[1]<=14:plus(q,b,A.mulvec(v,u,t-k,k-b[1]))
 def proj(q,t):
  p={}
  for b,r in q.items():
   if b not in gone:plus(p,b,r)
   else:addprod(p,t,r,b[1],gone[b])
  return p
 for (s,t),X in sorted(rows.items()):
  for x in sorted(X):
   row=dx[x]=proj(dx[x],t)
   basis=[b for b in row if b[1]==t]
   if not basis:continue
   b=max(basis);assert row.pop(b)==1
   gone[x]={};gone[b]=row
   for w in rows[s-1,t]:
    if w in gone and b in gone[w]:
     q=gone[w];assert q.pop(b)==1
     for y,u in row.items():plus(q,y,u)
  for x in X:
   if x in gone:continue
   assert all(b not in gone for b in dx[x])
   z={}
   for b,r in dx[x].items(): addprod(z,t,r,b[1],dx[b])
   assert all(b[1]-b[0]<153+S or t-s>tmax-1 or b[1]-b[0]<low for b in z),(x,z)
 X=[x for x in sorted(dx)if x not in gone and low<=x[1]-x[0]<tmax and smin<=x[0]<=smax];ids={x:i for i,x in enumerate(X)}
 with open(tag+'.res','w')as f,open(tag+'.ids','w')as g:
  print(smin,smax,low,tmax-1,len(X),file=f)
  ind=Counter()
  for x in X:
   s,t,*_=x; n=t-s;k=ind[n,s];ind[n,s]+=1
   h,s0,i,j=cyc[x]
   print(n,s,k,h,i,j,file=g)
   out=[(ids[b],v)for b,v in dx[x].items()if t-b[1]<=14 and b in ids]
   print(n,s,k,len(out),*(u for p in out for u in p),file=f)
 print(tag,len(X),ind[cref+S,7],ind[cref+S-1,9],flush=True)

def analyse(tag):
 d=defaultdict(list)
 for line in open(tag+'.ids'):
    n,s,i,h,j,c=map(int,line.split())
    assert len(d[n,s])==i
    d[n,s].append((h,1<<j))
 relations={}
 def parse(col):
    if col is None:return ()
    (n,s,i),(m,t,j)=col
    assert t+2==s
    return m,t,j,n,i
 for row in json.load(open(tag+'.json')):
    raw=list(map(parse,row))
    assert raw[-1]not in relations
    relations[raw[-1]]=raw[:-1]
 @cache
 def reduce(key):
    if key not in relations:return frozenset([key])
    terms=frozenset()
    for a in relations[key]:terms^=reduce(a)
    return terms
 def possible(n,s,x):
    z=d[n,s].index(x)
    return [v for j,v in enumerate(d[n-1,s+2]) if reduce((n,s,z,n-1,j))]
 if tag=='projective':
    print('cell obstruction',possible(197,12,(190,2)),flush=True)
    assert possible(197,12,(190,2))==[(196,4),(194,2),(191,16)]
 else:
    print('cone obstruction',d[198,14],possible(198,14,(195,8)),possible(198,14,(196,4)),flush=True)
    assert not possible(198,14,(195,8))
    assert not possible(198,14,(196,4))
with tempfile.TemporaryDirectory()as name:
 os.chdir(name)
 def run(cmd):
    with open('sec.log','a')as f:subprocess.run(list(map(str,cmd)),check=True,stderr=f)
 run([os.environ.get('CXX','c++'),'-std=c++17','-O3',here/'ksec14.cpp','-o','sec'])
 for tag in ('projective','cone'):
    M=CellModule(tag)
    cod.cache_clear()
    delta.cache_clear()
    if tag=='projective':work(tag,range(8))
    else:work(tag,range(3),tmax=204,smax=18,low=180,smin=10)
    run(['./sec',here/'power21.alg',tag+'.res',tag+'.json'])
    analyse(tag)
print('PASS secondary constraints for both finite sources')
