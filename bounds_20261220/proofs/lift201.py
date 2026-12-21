"""Replay the new primary data for the lift through T_17. Needs the full project."""
import os,sys,subprocess,tempfile
from pathlib import Path
if not __debug__: raise RuntimeError('Assertions must be enabled')
root=Path(sys.argv[1]).resolve()
tools=root/'lower_20261215'/'bockstein'
sys.path.insert(0,str(tools))
from primary import Chart,offset,count
wide=root/'work'/'wide'
u=Chart(3,13,wide)
def dim(n,f):return len(u.row(n,f))
def first(n):return next(s for s in range(14) if dim(n,s))
assert [first(n)for n in [61,62,63,64,69,70,132,133,134,136,201,202]]==[7,7,8,7,8,10,9,11,9,10,12,12]
assert u.op(62,7,2)==[0] and u.op(61,7,4)==[2]
t=64+8
i,=u.row(62,7)
a=sum(count(t-d,t//2)for d,_ in u.G[7][:i])
words=[(3,),(2,1)]
assert len(words)==count(3,t//2)
cross=[[w for w in words if u.G[8][k][1]>>(a+offset(w,t//2))&1] for k in u.row(64,8)]
assert cross==[[],[(2,1)]]
assert dim(64,9)==0 and dim(63,9)==1
assert u.op(64,7,8)==[1] and u.op(64,7,1)==[0] and u.op(63,9,8)==[1]
assert dim(70,11)==0 and u.op(62,7,8)==[1] and u.op(69,8,64)==[1]
assert dim(138,11)==4 and u.op(138,11,64)==[0,0,0,0]
print('Confirmed the cross term, degree-9 boundary test, and the degree-132 symbol.')
with tempfile.TemporaryDirectory() as tmp:
    out=Path(tmp)/'cone201'
    exe=Path(tmp)/'product'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-I'+str(root/'work/src'),str(tools/'extend_stream.cpp'),'-o',str(exe)],check=True,cwd=tmp)
    subprocess.run([str(exe),str(wide),str(out),'69','3','12','12','132','201'],input='132 9 1\n',text=True,check=True,env=dict(os.environ,CONE='4'),cwd=tmp)
    def rows(ext):return [tuple(map(int,line.split())) for line in out.with_suffix(ext).read_text().splitlines()]
    assert (132,9,1,3,69) in rows('.cov')
    assert (3,69,2) in rows('.dims')
    assert [x for x in rows('.prod') if x[:5]==(132,9,1,69,3)]==[(132,9,1,69,3,0,0)]
print('Confirmed Cnu columns (1,0) and no earlier source in degree 202.')
