"""Compute an ordinary right product from a complete small Lin resolution slice."""
import csv,io,struct,sys
from collections import defaultdict
from functools import cache
from pathlib import Path

N=73
root=Path.cwd()
B=Path('bounds_20261220/proofs/degrees/rp31.py').resolve()
ns={'__file__':str(B)}
import contextlib
args=sys.argv[:];sys.argv[:]=sys.argv[:1]
with contextlib.redirect_stdout(io.StringIO()):exec(B.read_text().split('for n,s,k,want',1)[0],ns)
sys.argv[:]=args
words,count,G,cells,hop=(ns[x] for x in ('words','count','G','cells','hop'))

def bits(x):
 while x:
  p=x&-x;yield p.bit_length()-1;x^=p
def add(vals):
 x=0
 for v in vals:x^=v
 return x
def xi(k):return (1<<(7*k-7)) if k else 0
def wt(k):return (1<<k)-1

A=[[0]]+[sorted([])for _ in range(N)]
idx={0:0}
for d in range(1,N+1):
 A[d]=sorted({x+xi(k)for k in range(1,7)if wt(k)<=d for x in A[d-wt(k)]})
 for i,x in enumerate(A[d]):idx[x]=i
M={(0,0):1};D={0:{(0,0)}}
for d in range(1,N+1):
 for j,x in enumerate(A[d]):
  k=((x&-x).bit_length()-1)//7+1
  U=set()
  for a,b in D[x-xi(k)]:
   for e in range(k+1):U.symmetric_difference_update(((a+(xi(k-e)<<e),b+xi(e)),))
  D[x]=U
  for u in U:M[u]=M.get(u,0)|(1<<j)
 if not d%10:print('algebra degree',d,'pairs',len(M),flush=True)
del D

def mult(x,y,d,e):return add(M.get((A[d][i],A[e][j]),0)for i in bits(x) for j in bits(y))
@cache
def sq(w):
 if not w:return 1
 a,*tail=w
 return mult(1<<idx[a],sq(tuple(tail)),a,sum(tail))

# The 't' field in the resolution CSV is redundant and is not used:
# recover internal degree from the homogeneous differential and validate it.
S=defaultdict(list);sd={};found={};complete=-1
P=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('lin-resolution-through73-f4.csv')
with open(P)as h:
 data=h.read()
for line in data.splitlines(keepends=True)[1:]:
 if not line.endswith('\n'):break
 ident,s,_,index,desc=next(csv.reader([line]));s,index=int(s),int(index)
 expr=[];ts=set()
 if s:
  for term in desc.split('+'):
   coeff,j=term.split(':'); h=found[s-1,int(j)]
   vals=tuple(map(int,coeff.split(',')))if coeff else ()
   degree=sum(wt(i+1)*u for i,u in enumerate(vals))
   ts.add(h[0]+s-1+degree)
   expr.append((h,degree,sum(xi(i+1)*u for i,u in enumerate(vals))))
  assert len(ts)==1
  t=ts.pop()
 else:t=0
 assert t>=complete
 complete=t
 if t>N:break
 n=t-s
 alpha=(n,s,len(S[n,s]))
 S[n,s].append(alpha);found[s,index]=alpha
 d=defaultdict(int)
 for h,dg,poly in expr:
  assert poly in idx
  d[h]^=1<<idx[poly]
 sd[alpha]={h:m for h,m in d.items() if m}
assert complete>N
assert found[4,33]==(69,4,0)
print('verified stable degree and p-prime index',found[4,33])
# Independently align the same Lin generators in the archived bounded table.
ids=[tuple(map(int,row.split()))for row in Path('work/lower/lin38.ids').read_text().splitlines()]
base={(f,j):n for n,f,i,c,j in ids}
old={}
for (n,f,i,c,j),row in zip(ids,Path('work/lower/lin38.res').read_text().splitlines()[1:],strict=True):
 a,b,h,k,*terms=map(int,row.split())
 assert (a,b,h)==(n,f,i) and len(terms)==2*k
 old[f,j]={ids[x][4]:v for x,v in zip(terms[::2],terms[1::2],strict=True)}
rev={g:k for k,g in found.items()}
comparisons=0
for (f,j),g in found.items():
 assert base[f,j]==g[0]
 new={rev[h][1]:v for h,v in sd[g].items()}
 for k in set(new)|set(old[f,j]):
  d=g[0]+1-base[f-1,k]
  if d<=21:
   assert new.get(k,0)==old[f,j].get(k,0)
   comparisons+=1
assert comparisons==311
print('all 311 existing small-operation columns agree')
# Verify d^2=0 in the full slice, not just the small-operation crop.
for g,d in sd.items():
 accum=defaultdict(int)
 for a,u in d.items():
  for b,v in sd[a].items():
   accum[b]^=mult(u,v,g[0]+1-a[0],a[0]+1-b[0])
 assert not any(accum.values()),g
print('stable differential squares verified')

def section(cols):
 piv={}
 for i,x in enumerate(cols):
  w=1<<i
  while x:
   k=x.bit_length()-1
   if k not in piv:piv[k]=(x,w);break
   y,v=piv[k];x^=y;w^=v
 def solve(x):
  a=x;w=0
  while x:
   k=x.bit_length()-1
   assert k in piv,('not in chain-lift image',k,x)
   y,v=piv[k];x^=y;w^=v
  assert add(cols[j]for j in bits(w))==a
  return w
 return solve
stride=max(len(v)for v in A)
@cache
def section_degree(t,s):
 out=[g for (n,f),r in S.items()if f==s-1 and n+f<=t for g in r]
 H={g:i*stride for i,g in enumerate(out)}
 src=[];cols=[]
 for (n,f),r in S.items():
  if f!=s or n+f>t:continue
  e=t-(n+f)
  for g in r:
   for i,_ in enumerate(A[e]):
    src.append((g,1<<i))
    cols.append(add(mult(1<<i,v,e,n+1-a[0])<<H[a]for a,v in sd[g].items()))
 return H,src,section(cols)

@cache
def ud(f,q,lo):
 n,b=G[f][q]; cap=(n+f)//2;pos=0;cols=[]
 for i,(v,_) in enumerate(G[f-1]):
  if v>n+1:break
  d=n+1-v
  if d<0:continue
  nwords=count(d,cap)
  if nwords and v>=lo:
   w=(b>>pos)&((1<<nwords)-1)
   if w:
    pool=words(d,cap)
    cols.append((i,d,add(sq(pool[j])for j in bits(w))))
  pos+=nwords
 return cols

def prod(n,s,which,w,r,j=0):
 @cache
 def F(f,k):
  v,_=G[f][k];b=f-s
  if v<n:return []
  if not b:return [((0,0,0),1)]if v==n and k==which else []
  t=v+f-(n+s)
  H,src,solve=section_degree(t,b)
  rhs=0
  for q,e,y in ud(f,k,n):
   a,_=G[f-1][q]
   for h,z in F(f-1,q):
    rhs^=mult(y,z,e,a-n-h[0])<<H[h]
  return [src[i]for i in bits(solve(rhs))]
 target=cells(n+w,s+r)
 m=sum(1<<i for i,g in enumerate(target)if ((w,r,j),1) in F(s+r,g))
 F.cache_clear()
 return m

# Known primary product and a composite whose action is independently
# computed by two successive Hopf columns.
for n,s,w,r in [(199,12,1,1),(187,11,14,2),(186,11,14,2)]:
 allin=cells(n,s)
 res=[prod(n,s,k,w,r)for k in allin]
 if r==1:assert res==list(hop(n,s,2))
 else:
  assert res==[add(hop(n+7,s+1,8)[j]for j in bits(a))for a in hop(n,s,8)]
 print('calibration',n,s,w,r,res,flush=True)
for n in (130,131,132):
 got=[prod(n,9,k,69,4)for k in cells(n,9)]
 assert not any(got)
 print('p-prime product',n,9,'to',n+69,13,got,flush=True)
