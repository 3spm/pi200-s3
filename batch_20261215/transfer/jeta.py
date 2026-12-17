from seven import *
from bshort import *
from jumps import grades,cap
import contextlib
@contextlib.contextmanager
def primary():
 with ZipFile(here/'seven-inputs.zip') as a,ZipFile(here/'cells.zip') as b,tempfile.TemporaryDirectory() as tmp:
    class Join:
        def read(self,name):return b.read(name)
        def open(self,name):return (a if name in a.namelist() else b).open(name)
    c.HERE=Path(tmp)
    yield c.Primary(Join())
if __name__=='__main__':
 with primary()as P:
    A=R(m)
    for i in grades:
        if not cap[i]:continue
        q=P.Q(199,i-1,2)
        r=P.Q(200,i,2)
        print(i,'ηin',q,'ηout',r,'Rin',evaluate(A.mat(201,i),1),'Rout',evaluate(A.mat(200,i),1))
