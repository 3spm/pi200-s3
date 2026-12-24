"""Look for a universal E3 nonboundary functional for the CP24 candidate."""
from pathlib import Path
import json,sys
from functools import cache,reduce
from operator import xor
p=Path(sys.argv[1])if len(sys.argv)>1 else Path('../orderfour-rp48-z2-199-w18')
j=p/'rp48.json'
def key(c):return None if c is None else tuple(tuple(r)for r in c)
off={}
with j.open('rb')as f:
 f.readline()
 while True:
  b=f.tell();s=f.readline().rstrip()
  if s==b']':break
  assert s
  row=json.loads(s.rstrip(b','));off[key(row[-1])]=b
f=j.open('rb')
@cache
def nf(x):
 if x not in off:return frozenset([x])
 f.seek(off[x]);r=json.loads(f.readline().rstrip().rstrip(b','))
 return reduce(xor,(nf(key(w))for w in r[:-1]),frozenset())
ids=[list(map(int,l.split()))for l in (p/'rp48.ids').open()]
s=[(n,f,k)for n,f,k,*_ in ids if(n,f)==(200,9)]
t=[((n,f,k),(h,u,x))for n,f,k,h,u,x in ids if(n,f)==(199,11)]
wanted=[i for i,(d,(h,j,c))in enumerate(t)if h==153 and ((1<<j)&6) and c==48]
assert wanted
tar=sum(1<<i for i in wanted)
basis={}
def add(v):
 while v:
  j=v.bit_length()-1
  if j in basis:v^=basis[j]
  else:basis[j]=v;return v
 return 0
for k in s:
 b={}
 for i,(v,_)in enumerate(t):
  for z in nf((v,k)):b[z]=b.get(z,0)^(1<<i)
 for v in b.values():add(v)
orig=dict(basis)
remainder=add(tar)
print('source',len(s),'target',len(t),'union boundary rank',len(orig),'target',tar,'outside?',bool(remainder))
if remainder:
 i=remainder.bit_length()-1
 w=1<<i
 for j,z in sorted(orig.items()):
  if (w&z).bit_count()%2:w^=1<<j
 assert (w&tar).bit_count()%2 and all(not (w&z).bit_count()%2 for z in orig.values())
 print('dual certificate',w,[(t[i])for i in range(len(t))if w>>i&1])
