import json,sys,os
from functools import cache,reduce
from operator import xor
from pathlib import Path
kind=sys.argv[1]
P=Path(os.environ.get("PROJECTIVE_WORK","/tmp/"+kind+"-full")); F=P/f'full{kind}.json'
n0={'rp31':200,'cp15':199}[kind]
def key(c):return None if c is None else tuple(tuple(r)for r in c)
offset={}
with F.open('rb') as f:
 f.readline()
 while True:
  p=f.tell();s=f.readline().rstrip()
  if s==b']':break
  assert s
  row=json.loads(s.rstrip(b','))
  assert key(row[-1]) not in offset
  offset[key(row[-1])]=p
f=F.open('rb')
@cache
def nf(x):
 if x not in offset:return frozenset([x])
 f.seek(offset[x]);L=json.loads(f.readline().rstrip().rstrip(b','))
 return reduce(xor,(nf(key(w))for w in L[:-1]),frozenset())
def labels(n,s):
 return [(a,1<<i,j)for m,t,k,a,i,j in (tuple(map(int,l.split()))for l in (P/f'full{kind}.ids').open())if (m,t)==(n,s)]
src=labels(n0,11);tgt=labels(n0-1,13)
print('equations',len(offset), 'src',src,'target',len(tgt),flush=True)
C=[]
for i,S in enumerate(src):
 row=[nf(((n0-1,13,j),(n0,11,i)))for j in range(len(tgt))]
 print(i,S,'possibly nonzero',sum(bool(v)for v in row),'provably nonzero',sum(v=={None}for v in row),flush=True)
 C.append(row)
E={}
for i,row in enumerate(C):
 for j,v in enumerate(row):
  for x in v:E[j,x]=E.get((j,x),0)^(1<<i)
Z=[]
for w in range(1<<len(src)):
 if not any((u&w).bit_count()&1 for u in E.values()):Z.append(w)
print('uniform kernel',Z)
print('desired coordinates:', [(w,[t for i,t in enumerate(src)if w>>i&1]) for w in Z],flush=True)
if len(sys.argv)>2:
 p=Path(sys.argv[2])
 p.write_text(json.dumps(dict(row_count=len(offset), source=src,target=tgt, columns=[[[y for y in sorted(z,key=str)] for z in row]for row in C],uniform_kernel=Z),separators=(',',':'))+'\n')
