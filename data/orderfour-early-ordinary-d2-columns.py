"""Check the single unresolved degree-90 Moore row against ordinary Hopf naturality."""
from pathlib import Path
import json,io
from functools import cache,reduce
from operator import xor
from contextlib import redirect_stdout
P=Path('../orderfour-90-153-ordinary-w20')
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

from collections import Counter
N=Counter(tuple(map(int,t.split()[:2]))for t in (P/'sphere.ids').open())
def dx(n,s,x):return [reduce(xor,(nf(((n-1,s+2,j),(n,s,i))) for i in range(N[n,s])if x>>i&1),frozenset())for j in range(N[n-1,s+2])]
for n,s in [(145,11),(146,9),(152,14),(153,12),(153,11),(154,9),(144,14),(144,15),(145,12),(145,13),(145,14),(145,15)]:
 print(n,s,[(1<<i,dx(n,s,1<<i))for i in range(N[n,s])])
print('X153',dx(153,11,6))
