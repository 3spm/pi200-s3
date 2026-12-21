"""Two ways to eliminate the filtration-16 double. Python 3.11 or later."""
from pathlib import Path
import sys,gzip,json
if not __debug__:raise RuntimeError('Use assertions')
root16=Path(__file__).resolve().parents[1]/'source'
sys.path.insert(0,str(root16/'batch_20261215/transfer'))
from jumpcones import c,sec,m,coeffs,here
from verify import R,fixed
from zipfile import ZipFile
import tempfile
with ZipFile(here/'seven-inputs.zip')as a, ZipFile(here/'cells.zip')as b, tempfile.TemporaryDirectory()as name:
 class Join:
    def read(self,key):return b.read(key)
    def open(self,key):return (a if key in a.namelist()else b).open(key)
 sec.HERE=Path(name)
 P=c.Primary(Join())
D=coeffs();r=R(m)
def R0(n,s):return fixed(r.mat(n,s))
def d(n,s):return fixed(D[0,n,s])
def app(C,x):
 out=0
 for i,y in enumerate(C):
    if x>>i&1:out^=y
 return out
def span(cols):
 return {app(cols,v)for v in range(1<<len(cols))}
# Separate extraction from the primary resolution in its native coordinates.
def load():
 G=[]; op={}; dims={}
 with (root16/'bockstein_20261214/left/full21.res').open() as f:
    next(f)
    for line in f:
        n,s,j,h,*row=map(int,line.split());assert len(row)==2*h
        assert j==dims.get((n,s),0);dims[n,s]=j+1
        for u,v in zip(row[::2],row[1::2]):
            b,q,i=G[u];assert s==q+1
            if v&1:op[b,q,n-b+1,i]=op.get((b,q,n-b+1,i),0)^(1<<j)
        G.append((n,s,j))
 def lookup(n,s,h):
    cols=[op.get((n,s,h,i),0)for i in range(dims[n,s])]
    assert cols==P.Q(n,s,h)
    return cols
 return lookup
Q=load()
assert Q(200,13,2)==[0,64,0,0,0,64]
assert d(202,12)==[0,0,64]
assert not any(d(201,13))
assert d(201,14)==[0,0,0,0,4,0,0]
assert R0(201,15)==[276,40,256,0,256]
Z={x for x in range(32)if not app(R0(201,15),x)}
assert Z=={0,8,20,28} and fixed(D[0,202,13][1:2])==[8]
assert Q(194,14,8)==[20,0,0]
# Route via the ordinary partial sigma product.
assert not any(d(194,14)) and R0(194,14)[0]==0
assert Q(193,15,8)==[0,0,4]
assert R0(201,16)==[1,0,2,4,0]
assert span(R0(201,16)+Q(193,15,8))==set(range(8))
# Second route, using just a pinch and a comparison square.
assert P.project(8,201,15,20)==0
assert P.raw(8,201,16)[0]==[1,4,8,16,64,128] and P.dim[201,16]==5
assert P.raw(8,200,16)[0]==[1,2,8,16,32,64] and P.dim[200,16]==4
assert P.project(8,200,16,8)==4 and not P.project(8,200,16,4)
assert not any(fixed(D[8,201,14]))
data=json.loads(gzip.decompress((root16/'bockstein_20261214/left/r16.txt.c.gz').read_bytes()))
assert data['window']==[8,172,10,27]
for i in (1,2):
 assert not any(v for h,n,s,k,j,z,v in data['data'] if (h,n,s,k,j,z)==(8,193,16,i,3,0))
# The other two bits vanish by the plane16 Moore test with delta=0.
assert span([4,8])&span(R0(201,16)+Q(193,15,8))==span(d(201,14))=={0,4}
print('PASS both the ordinary and sigma-cone checks. The intersection consists exactly of ordinary boundaries.')
