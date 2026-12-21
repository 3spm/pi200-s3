"""Run with paths to the supplied source directory and the f36.res primary resolution."""
import sys, pathlib, hashlib, gzip, json
from collections import defaultdict
assert __debug__
src,res=map(pathlib.Path,sys.argv[1:])
data=res.read_bytes()
assert hashlib.sha256(data).hexdigest()=='5a430e16c90ccf07c1305ecb8782808c59919694dc0ee64d77dd5e16cdab9e2a'
groups=defaultdict(list)
atoms=[]
coeff={}
for row in data.splitlines()[1:]:
    n,s,i,k,*terms=map(int,row.split())
    assert len(terms)==2*k
    assert i==len(groups[n,s])
    x=n,s,i
    groups[n,s].append(x)
    coeff[x]={atoms[j]:v for j,v in zip(terms[::2],terms[1::2],strict=True)}
    assert len(coeff[x])==k and all(0<=n-y[0]<36 and s==y[1]+1 for y in coeff[x])
    atoms.append(x)
assert len(atoms)==1630
def op(n,s,k):
    return [sum((coeff[y].get(x,0)&1)<<y[2] for y in groups[n+k-1,s+1]) for x in groups[n,s]]
for n,f in ((132,9),(133,11),(134,9),(136,10),(201,12),(202,12)):
    assert all(not groups[n,j] for j in range(f)) and groups[n,f]
assert not groups[132,11] and not groups[134,10]
assert op(136,11,4)==[4,0,0,0] and op(139,12,32)==[16,16,0,0]
assert op(170,13,32)==[0]*5
assert op(201,12,1)==[0,0] and op(201,13,1)==[0]*6
d=json.loads(gzip.decompress((src/'batch_20261215/transfer/cones-b.json.gz').read_bytes()))
M={(k,n,s):m for k,n,s,m in d}
assert M[0,202,12]==[[0]*7,[0]*7,[0]*6+[1]]
print("PASS primary vanishings, right product and ordinary incoming second differential")
