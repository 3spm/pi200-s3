"""Check the actual secondary forcing rows for both source spectra."""
from pathlib import Path
import sys,subprocess,tempfile,os,json
from functools import cache
from collections import Counter
from cells import here,prepare,bits,width,last
if not __debug__:raise ValueError('Assertions required')
def key(pair):
    if pair is None:return None
    (a,t,j),(n,s,i)=pair
    assert a+1==n and s+2==t
    return n,s,i,j
class Rows:
    def __init__(self,F,file):
        self.p={}
        for line in file.open('rb'):
            line=line.rstrip().rstrip(b',')
            if line in (b'[',b']',b''):continue
            u=list(map(key,json.loads(line)))
            for k in u:
                if k is not None:
                    n,s,i,j=k
                    assert 0<=i<F.dim(n,s) and 0<=j<F.dim(n-1,s+2)
            assert u and u[-1] is not None and u[-1] not in self.p
            self.p[u[-1]]=u
        self.total=0;self.used=set()
    def prove(self,terms,bit):
        # Collect an explicit subset of the unmodified relation rows, then XOR them back.
        goal=set(terms)
        if bit:goal.add(None)
        @cache
        def witnesses(k):
            if k not in self.p:return frozenset()
            cols={k}
            for x in self.p[k][:-1]:cols.symmetric_difference_update(witnesses(x))
            return frozenset(cols)
        take=set()
        for k in goal:take.symmetric_difference_update(witnesses(k))
        check=set()
        for k in take:check.symmetric_difference_update(self.p[k])
        assert check==goal,(terms,bit,check^goal)
        self.total+=1;self.used.update(take)
    def display(self):
        print('PASS',self.total,'secondary tests using',len(self.used),'of',len(self.p),'equations',flush=True)
def force(V,W,X,J,work):
    a=Rows(W,work/'W.json')
    for j,y in [(0,1),(3,0),(10,0),(13,0)]:a.prove([(171,21,i,j)for i in bits(X)],y)
    a.display()
    b=Rows(V,work/'V.json')
    allowed={1,6,13,15,16}
    for i in range(len(J)):
        if i not in allowed:b.prove([(170,23,i,0)],0)
    b.display()
    assert J[1]==1 and J[6]==8 and J[13]==1024 and J[15]==J[16]==J[2]==4096
    assert len(set(J)-{0})==13 and all(not (v&(v-1))for v in J)
    print('PASS the only relevant contribution is the Moore entry on cell 10')
def verify(work):
    V,W,X,J=prepare(work)
    home=here.parent/'low'
    exe=work/'batch'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(home/'batch.cpp'),'-o',str(exe)],check=True)
    for name in ['V','W']:
        print('Recomputing',name,'at width',width,flush=True)
        with (work/(name+'.log')).open('w')as fp:
            subprocess.run([exe,home/'power28.alg',work/(name+'.res'),work/(name+'.json'),str(width),'3','6','0','50',str(last),'0'],check=True,stderr=fp)
    force(V,W,X,J,work)
if __name__=='__main__':
    with tempfile.TemporaryDirectory()as folder:verify(Path(folder))
