"""Compute the new three-cell and four-cell secondary tests.

Usage: python3 -B secondary.py PATH_TO_bounds_20261220/proofs OUTPUT_DIRECTORY
An existing signed row file in OUTPUT_DIRECTORY can be consumed directly.
"""
from pathlib import Path
from functools import cache
import gzip,hashlib,json,os,sys,subprocess
proofs=Path(sys.argv[1]).resolve()
work=Path(sys.argv[2]).resolve()
work.mkdir(parents=True,exist_ok=True)
sys.path.insert(0,str(proofs/'resolve24'))
import triad as m
if not __debug__:raise ValueError('Enable assertions.')
cases={
 'T22':(22,171,198,12,21,(0,2,6),{(0,2),(2,6)}),
 'C18':(18,175,195,14,20,(0,2,4,6),{(0,2),(0,4),(4,6)})
}
class Complex:
    """Use triad's offset 4 for cell labels, then convert back to bottom stems."""
    def __init__(self,case):
        w,l,h,a,b,ds,es=cases[case]
        self.width=w;self.first=a;self.last=b;self.lo=l;self.hi=h
        for fun in [m.sq,m.act,m.cartan,m.rawcoeff]:fun.cache_clear()
        m.width,m.lo,m.hi,m.first,m.last=w,l-4,h-4,a,b
        m.A=m.Algebra(w);m.A.mulvec=cache(m.A.mulvec)
        m.degrees=tuple(d+4 for d in ds)
        m.edges={(i+4,j+4)for i,j in es}
        m.check_adem()
        self.K=m.Cone(m.degrees)
    def dim(self,n,s):return self.K.dim(n-4,s)
    def project(self,n,s,v):return self.K.project(n-4,s,{i+4:b for i,b in v.items()})
    def unpack(self,n,s,u):return {i-4:b for i,b in self.K.unpack(n-4,s,u).items()}
    def write(self,file):
        self.K.write(file)
        rows=file.read_text().splitlines()
        rows[0]=f"{self.first} {self.last} {self.lo} {self.hi} "+rows[0].split()[-1]
        for i in range(1,len(rows)):
            n,rest=rows[i].split(' ',1)
            rows[i]=str(int(n)+4)+' '+rest
        file.write_text('\n'.join(rows)+'\n')
def getrows(case,Q):
    res=work/(case+'.res')
    Q.write(res)
    file=work/(case+'.json')
    if not file.exists():
        home=proofs/'low'
        exe=work/'batch'
        subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(home/'batch.cpp'),'-o',str(exe)],check=True)
        with (work/(case+'.log')).open('w')as log:
            subprocess.run([exe,home/'power28.alg',res,file,str(Q.width),'3','6','0','180',str(Q.last),'0'],check=True,stderr=log)
    print(case,'resolution',hashlib.sha256(res.read_bytes()).hexdigest(),'signed rows',hashlib.sha256(file.read_bytes()).hexdigest(),flush=True)
    return m.Rows(Q,file)
def calculate(case):
    Q=Complex(case)
    R=getrows(case,Q)
    n,s=(187,16)if case=='T22'else(189,17)
    basis=lambda n,s:[Q.unpack(n,s,1<<j)for j in range(Q.dim(n,s))]
    print('Sources',basis(n,s))
    print('Targets',basis(n-1,s+2))
    tests=[]
    def test(src,val,ambiguity=0):
        x=Q.project(n,s,src)
        y=Q.project(n-1,s+2,val)
        a=Q.project(n-1,s+2,{6:ambiguity})if ambiguity else 0
        print('Test',x,'->',y,'mod',a,flush=True)
        for j in range(Q.dim(n-1,s+2)):
            b=1<<j
            if a&b:
                if b==a&-a:continue
                b^=a&-a
            assert not (a&b).bit_count()%2
            terms=[(n,s,p,q)for p in m.bits(x)for q in m.bits(b)]
            rhs=(b&y).bit_count()%2
            R.prove(terms,rhs)
            tests.append((terms,rhs))
    if case=='T22':
        test({0:36},{6:218},262)
        test({2:8},{6:348})
        test({0:32,2:48},{6:286})
    else:
        assert Q.project(189,17,{0:4,2:3,4:24,6:8})==1055496
        assert Q.project(189,17,{2:1})==2048
        assert Q.project(188,19,{2:10})==4
        assert Q.unpack(188,19,4)=={2:2}
        test({0:4,2:2,4:24,6:8},{})
    R.display()
    rows=[R.p[k]for k in sorted(R.used)]
    data=json.dumps(dict(tests=tests,rows=rows),separators=(',',':')).encode()
    (work/(case+'.proof.gz')).write_bytes(gzip.compress(data,mtime=0))
if __name__=='__main__':
    for case in sys.argv[3:] or cases:calculate(case)
