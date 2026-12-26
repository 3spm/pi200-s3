"""Five ordinary signed tests for filtration 17."""
import sys
from pathlib import Path
from zipfile import ZipFile
from functools import cache
if not __debug__:raise RuntimeError('Enable assertions')
root=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(root/'batch_20261215'/'fiber'))
from v17 import read_rows,no_path
import mixed17 as m
from binary import bits
z=ZipFile(root/'batch_20261215'/'fiber'/'v17_data.zip')
PD,P=m.res(z.read('work/prime2/w27.res'))
tests=[(200,14,4,4,4,0),(200,14,4,64,4,0),(200,17,2,4,2,0),(200,17,2,10,2,0),(200,17,2,34,2,1)]
goals=[]
for n,s,d,x,j,w in tests:
    assert all(no_path(PD,n,s,i,(n+d-1,s+2,j))for i in bits(x))
    goals.append({m.raw('u',n,s,d,i,j)for i in bits(x)})
rows=read_rows(z,'u',set().union(*goals))
@cache
def exp(a):
 if a not in rows:return frozenset([a])
 return frozenset(m.xor(exp(b)for b in rows[a]))
for g,tst in zip(goals,tests):
 v=m.xor(exp(a)for a in g)
 assert v==({()}if tst[-1]else set()),(tst,v)
 print('ordinary',tst)
print('Selected signed equation rows',len(rows))
