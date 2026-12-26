"""Run python3 -B run.py /path/to/archive from a directory with lift.cpp."""
import os,sys,sqlite3,subprocess,tempfile,struct
from collections import Counter
from pathlib import Path
from zipfile import ZipFile
if not __debug__: raise RuntimeError("Enable assertions")
root=Path(sys.argv[1]).resolve()
here=Path(__file__).resolve().parent
CXX=os.getenv('CXX','c++')
src=root/'work/src'
def command(*args,**kw):
    subprocess.run(list(map(str,args)),check=True,**kw)
def build():
    g=(src/'compact.cpp').read_text()
    assert 'assert(argc==5);n=3;' in g
    g=g.replace('assert(argc==5);n=3;', 'assert(argc==6);n=atoi(argv[5]);')
    # The largest operation degree is at most 86.
    Path('sphere.cpp').write_text(g.replace('MAXWORD=204','MAXWORD=89'))
    opts=['-std=c++20','-O2','-pthread','-I',src]
    command(CXX,*opts,'sphere.cpp','-o','sphere')
    command(CXX,*opts,here/'lift.cpp','-o','lift')
    for m,a,f in [(3,73,14),(4,74,14),(5,8,2),(7,73,13),(9,76,12),(85,152,12)]:
        d=Path(f's{m}')
        d.mkdir()
        with open('log','w') as log:
            command('../sphere',a,f,1,0,m,cwd=d,stdout=log,stderr=log)
        print('resolved',m,a,f,flush=True)
    for s in range(1,15):
        a=Path(f's3/dg{s}.bin').read_bytes()
        b=(root/f'work/wide/dg{s}.bin').read_bytes()
        pos=0
        while pos<len(a):
            _,t,_,k=struct.unpack_from('4i',a,pos)
            if t>73+s: break
            pos+=16+8*k
        assert a[:pos]==b[:pos], s
def dim(m,n,s):
    return sum(int(l.split()[1])==n+s for l in Path(f's{m}/sq{s}.txt').read_text().splitlines())
def lift(m,r,a,f,delta,k,mask):
    M=Counter()
    with open('data','w') as out:
        command('./lift',m,r,a,f,delta,k,mask,stdout=out)
    for row in Path('data').read_text().splitlines():
        n,s,i,j=map(int,row.split())
        M[n,s,i]|=1<<j
    def matrix(n,s):
        return [M[n,s,j] for j in range(dim(m,n,s))]
    return matrix
def checks():
    E=lift(3,4,73,14,1,0,1)
    print('E',E(73,11),E(72,14),flush=True)
    assert E(73,11)==E(72,14)==[1,2]
    E4=lift(4,5,7,2,1,0,1)
    print('E4',E4(7,2),flush=True)
    assert E4(7,2)==[1,1]
    P=lift(9,4,76,12,0,2,3)
    S=lift(9,85,76,12,76,0,1)
    W=lift(7,4,73,13,1,1,1)
    for n,s in [(76,9),(75,11),(75,12)]:
        print(n,s,'P',P(n,s),'S',S(n,s),flush=True)
    print('W',W(73,13),flush=True)
    assert P(76,9)==P(75,12)==[1,4] and P(75,11)==[2,0]
    assert S(76,9)==S(75,12)==[1,0] and S(75,11)==[0,3]
    assert W(73,13)==[4] and dim(4,8,1)==0 and dim(4,7,1)==1
    assert dim(3,7,1)==0 and dim(3,72,13)==0
    assert dim(85,152,9)==2 and dim(85,152,10)==1
    def generators(s):
        return [l.split() for l in Path(f's85/sq{s}.txt').read_text().splitlines() if int(l.split()[1])==s+152]
    a,b=generators(9);z,=generators(10)
    assert a[2]+'/1' not in z and b[2]+'/1' in z
    print('stable h0 map [0,1]')
def stable():
    # sqlite deserialize is available in Python 3.11+.
    db=sqlite3.connect(':memory:')
    with ZipFile(root/'lower_20261215/inputs/kervaire_database.zip') as archive:
        db.deserialize(archive.read('kervaire/S0_AdamsSS_t261.db'))
    def rows(q,*p):
        return db.execute(q,p).fetchall()
    def basis(n,s):
        return [m for m, in rows('select mon from S0_AdamsE2_basis where s=? and t=? order by id',s,n+s)]
    def ss(n,s):
        return rows('select base,diff,level from S0_AdamsE2_ss where s=? and t=? order by id',s,n+s)
    assert rows('select id,name from S0_AdamsE2_generators where id in (0,105,106) order by id')==[(0,'h_0'),(105,r'C^{\prime\prime}'),(106,'X_3')]
    assert basis(67,9)==['106,1','105,1']
    assert basis(67,10)==['0,1,106,1']
    assert rows("select rel from S0_AdamsE2_relations where rel='0,1,105,1'")
    assert ss(67,9)==[('0','0',4),('1','0',9997)]
    assert ss(66,12)==[('0','1',3),('1',None,9000)]
    print("The archived stable input gives a nonzero third differential on C''.")
def main():
    previous=os.getcwd()
    with tempfile.TemporaryDirectory() as d:
        os.chdir(d)
        try:
            stable()
            build()
            checks()
        finally:
            os.chdir(previous)
if __name__=='__main__':main()
