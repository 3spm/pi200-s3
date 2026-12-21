"""Check dual witnesses directly by Adem, with no resolution solver dependencies."""
from collections import Counter
from pathlib import Path
from functools import lru_cache
from math import comb
import json,sys
@lru_cache(maxsize=None)
def basis(d,cap=128):
 if d==0:return ((),)
 return tuple((a,)+rest for a in range(d//2+1,min(cap,d)+1) for rest in basis(d-a,a//2))
def decode(n):
 assert n>0
 v=[]
 while n:
  v.append(n&255);n>>=8
 assert all(v[j]>=2*v[j+1] for j in range(len(v)-1)) and v[-1]>0
 return tuple(v)
def evaluator(rows):
 @lru_cache(maxsize=160000)
 def pairing(x):
  if x[0]>maxfirst:return 0
  for j in range(len(x)-2,-1,-1):
   a=x[j];b=x[j+1]
   if a>=2*b:continue
   z=0
   for r in range(a//2+1):
    if ((b-r-1)&(a-2*r))==a-2*r:
     v=(a+b-r,r) if r else (a+b,)
     z^=pairing(x[:j]+v+x[j+2:])
   return z
  return rows.get(x,0)
 maxfirst=max(w[0] for w in rows)
 return pairing
def verify(top,n,m,data):
 coef=Counter();direct=[0]*(n*m)
 checks=0;lower=1000;upper=0
 for i,z,g,tr,ts,row,left,ordinary,special in data:
  D=tr-ts
  assert D>=1 and tr-i-7<=198 and ts-i-5>=105
  lower=min(lower,ts-i-5);upper=max(upper,tr-i-7)
  L={decode(k):v for k,v in row}
  assert all(sum(w)==D for w in L)
  pairing=evaluator(L)
  for a in (1,2,4):
   for tail in basis(D-a):
    assert pairing((a,)+tail)==0,(i,z,g,a,tail)
    checks+=1
  for h,v,raw in left:
   ds=tuple(decode(k) for k in raw)
   assert all(sum(d)==tr-v for d in ds)
   for w in basis(v-ts):
    acc=0
    for q in ds:acc^=pairing(q+w)
    if acc:coef[i-1,h,g,w]^=acc
    checks+=1
  for h,v,raw in ordinary:
   ds=tuple(decode(k) for k in raw)
   assert all(sum(d)==v-ts for d in ds)
   for w in basis(tr-v):
    if w and (w[0]<8 or w[0]%2):continue
    acc=0
    for q in ds:acc^=pairing(w+q)
    if acc:coef[i,z,h,w]^=acc
    checks+=1
  for j,raw in special:
   assert i==top and tr==209
   for q in raw:
    assert sum(decode(q))==D
    direct[j]^=pairing(decode(q))
  pairing.cache_clear()
 assert not any(coef.values()),[(k,v) for k,v in coef.items() if v][:8]
 null=[]
 for x in range(1<<(m*n)):
  val=0
  for j,d in enumerate(direct):
   if x>>j&1:val^=d
  if not val:null.append(x)
 print('Filtration',top,'dimensions',m,'to',n,'window',lower,upper,'tested',checks,'functional columns',direct,'allowed',null,flush=True)
 assert null==([0] if top==5 else [0,328])
for Q in reversed(json.loads(Path(__file__).with_name('certificate.json').read_text())): verify(*Q)
