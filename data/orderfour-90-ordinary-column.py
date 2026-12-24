"""Check the single unresolved degree-90 Moore row against ordinary Hopf naturality."""
from pathlib import Path
import json,io
from functools import cache,reduce
from operator import xor
from contextlib import redirect_stdout
import sys
P=Path(sys.argv[1]) if len(sys.argv)>1 else Path('../orderfour-90-ordinary-w20')
def key(c):return None if c is None else tuple(tuple(r)for r in c)
off={}
with (P/'sphere.json').open('rb')as f:
 f.readline()
 while True:
  p=f.tell();s=f.readline().rstrip()
  if s==b']':break
  row=json.loads(s.rstrip(b','));off[key(row[-1])]=p
f=(P/'sphere.json').open('rb')
@cache
def nf(x):
 if x not in off:return frozenset((x,))
 f.seek(off[x]);r=json.loads(f.readline().rstrip().rstrip(b','))
 return reduce(xor,(nf(key(w))for w in r[:-1]),frozenset())
p=Path('bounds_20261220/proofs/degrees/rp31.py').resolve()
sys.argv=sys.argv[:1]
g={'__file__':str(p)}
with redirect_stdout(io.StringIO()):exec(p.read_text().split('for n,s,k,want',1)[0],g)
H,C=g['hop'],g['cells']
def dx(n,s,i):
 return [nf(((n-1,s+2,j),(n,s,i)))for j in range(len(C(n-1,s+2)))]

assert len(C(90,10))==2
for i in range(2):
 print('ordinary U(90,10)',1<<i,'d2',dx(90,10,i))
for k in (1,2,4,8):
 n=91-k; s=9
 x=H(n,s,k); y=H(n-1,s+2,k)
 for i,col in enumerate(x):
  a=dx(n,s,i)
  au=[reduce(xor,(a[i]for i in range(len(y))if v>>i&1),frozenset())for v in (sum((x>>j&1)<<i for i,x in enumerate(y))for j in range(len(C(89,12))))]
  aw=[reduce(xor,(dx(90,10,i)[j]for i in range(len(C(90,10)))if col>>i&1),frozenset())for j in range(len(C(89,12)))]
  print('Sq',k,'on source',n,s,1<<i,'image',col,'naturality',[(p,q)for p,q in zip(au,aw)if p or q])
