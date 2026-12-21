"""Cartan verification of the three-cell calculation for Proposal 24.
The inputs are bands of the ordinary three-sphere resolution in admissible words.
"""
from pathlib import Path
from collections import Counter,defaultdict
from functools import cache
import gzip,sys,json
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from right29 import Stable,Solver,words,combine,bits,xor,normal
if not __debug__: raise ValueError('Use assertions')

@cache
def window():
    z=json.loads(gzip.decompress((here/'window.gz').read_bytes()))
    assert len(z['files'])==13
    dim=Counter()
    for s,n,d in z['dims']:
        assert 10<=s<=22 and 170<=n<=204 and d>0 and not dim[n,s]
        dim[n,s]=d
    D=defaultdict(list)
    for s,n,i,m,j,a in z['rows']:
        d=n+1-m
        assert 1<=d and 11<=s<=22 and 0<=i<dim[n,s] and 0<=j<dim[m,s-1]
        a=int(a,16)
        assert a>0 and a.bit_length()<=len(words(d))
        D[n,s,i].append((m,j,a))
    return dim,D

import sys,math,os,hashlib
from collections import defaultdict,Counter
from pathlib import Path
from functools import cache
src=here.parents[1]/'source'
sys.path.insert(0,str(src/'work/secondary'))
from milnor import Algebra
width=22
lo,hi,first,last=172,197,12,21
A=Algebra(width)
A.mulvec=cache(A.mulvec)
degrees=(4,5,7)
edges={(4,5),(5,7)}
def coeff(n,k):return int(k>=0 and n>=k and (k&~n)==0)
@cache
def sq(a,u):
    if u not in degrees or u+a not in degrees:return 0
    if not a:return 1
    b=a&-a
    if a==b:return int((u,u+a)in edges)
    c=a-b
    assert coeff(c-1,b)
    return (sq(c,u)*sq(b,u+c))^xor(sq(i,u)*sq(a-i,u+i)
        for i in range(1,b//2+1) if coeff(c-i-1,b-i*2))
@cache
def act(word,u):
    z=1
    for a in reversed(word):
        z*=sq(a,u);u+=a
    return z
def check_adem():
    for u in degrees:
        for a in range(1,12-u):
            for b in range(1,12-u-a):
                if a>=2*b:continue
                r=normal((a,b))
                assert act((a,b),u)==xor(act(words(a+b)[i],u)for i in bits(r))
    print('PASS Steenrod relations')
@cache
def cartan(w,u,v):
    if v<u:return 0
    if not w:return int(u==v)
    e=sum(w)-(v-u)
    if not 0<=e<=width:return 0
    a=w[0];z=0
    for j in range(max(0,a-e),min(a,v-u)+1):
        if not sq(j,v-j):continue
        h=cartan(w[1:],u,v-j)
        if h:z^=A.mulvec(1,h,a-j,e-(a-j))
    return z
@cache
def rawcoeff(d,v,u,r):
    return xor(cartan(words(d)[b],u,r)for b in bits(v))
def add(Q,i,v):
    if not v:return
    Q[i]=Q.get(i,0)^v
    if not Q[i]:del Q[i]
def multiply(Z,t,u,v,M):
    for h,r in M.items():
        if t-h[1]<=width:add(Z,h,A.mulvec(v,r,t-u,u-h[1]))
def basis(X):
    p=Solver()
    for i,y in enumerate(X):p.add(y,1<<i)
    return p
class Cone:
    def __init__(self,cells):
        self.cells=cells
        dim,D=window()
        dx=self.dx={};raw=self.raw=defaultdict(list);red=self.red=defaultdict(list)
        gone=self.gone={};scalar=self.scalar=defaultdict(list)
        index={}
        for s in range(first-2,last+2):
            for n in range(lo-2,hi+2):
                t=n+s
                for v in sorted(cells,reverse=True):
                    for i in range(dim[n+v,s]):
                        x=(s,t,-v,i)
                        raw[n,s].append(x);index[n,s,v,i]=x
                        R=dx[x]={}
                        if s==first-2:continue
                        for m,j,a in D[n+v,s,i]:
                            d=n+v+1-m
                            if d>width+v-4:continue
                            for u in cells:
                                if u>v:continue
                                g=d+u-v
                                if not 0<=g<=width:continue
                                y=index.get((m-u,s-1,u,j))
                                if y is None:continue
                                h=rawcoeff(d,a,u,v)
                                if not h:continue
                                if not g:
                                    assert h==1
                                    scalar[x].append(y)
                                if y in gone:multiply(R,t,y[1],h,gone[y])
                                else:add(R,y,h)
                        piv=[y for y in R if y[1]==t]
                        if not piv:continue
                        y=max(piv)
                        assert R.pop(y)==1
                        gone[x]={};gone[y]=R
                        for h in raw[n+1,s-1]:
                            if h in gone and y in gone[h]:
                                z=gone[h]
                                assert z.pop(y)==1
                                for a,vv in R.items():add(z,a,vv)
                if first<=s<=last and lo<=n<=hi:
                    for x in raw[n,s]:
                        if x in gone:continue
                        z={}
                        for y,v in dx[x].items():
                            assert y not in gone and y[1]<t
                            multiply(z,t,y[1],v,dx[y])
                        assert not any(lo<=h[1]-h[0]<=hi for h in z)
        for key,L in raw.items():
            n,s=key
            if first<=s<=last and lo<=n<=hi:red[key]=[x for x in L if x not in gone]
    def write(self,f):
        X=[x for k in sorted(self.red,key=lambda a:a[::-1])for x in self.red[k]]
        ids={x:i for i,x in enumerate(X)}
        with f.open('w') as g:
            print(first,last,lo,hi,len(X),file=g)
            ranks=Counter()
            for x in X:
                s,t,*_=x;n=t-s
                pairs=sorted((ids[a],v)for a,v in self.dx[x].items()if a in ids)
                print(n,s,ranks[n,s],len(pairs),*(w for p in pairs for w in p),file=g)
                ranks[n,s]+=1
        print('PASS',len(X),'minimal generators and truncated square zero',flush=True)
    def dim(self,n,s):return len(self.red[n,s])
    @cache
    def factors(self,n,s):
        R=self.raw[n,s];red=self.red[n,s];unit={x:1<<i for i,x in enumerate(R)}
        B=[xor(unit[x]for x in R if y in self.scalar[x])for y in self.raw[n+1,s-1]]
        E=[unit[x]^xor(unit[y]for y in R if y in self.gone and x in self.gone[y])for x in red]
        H=[xor(unit[y]for y in self.scalar[x])for x in self.raw[n-1,s+1]]
        P=basis(E+B)
        assert len(P.piv)==len(E)+len(basis(B).piv)==len(R)-len(basis(H).piv)
        assert not any((a&b).bit_count()%2 for a in E+B for b in H)
        return E,P
    def project(self,n,s,v):
        E,P=self.factors(n,s)
        x=xor(1<<i for i,(_,_,u,j)in enumerate(self.raw[n,s])if v.get(-u,0)>>j&1)
        assert x.bit_count()==sum(y.bit_count()for y in v.values())
        return P.lift(x)&((1<<len(E))-1)
    def unpack(self,n,s,v):
        E,P=self.factors(n,s);x=combine(E,v)
        y=Counter()
        for i in bits(x):
            _,_,u,j=self.raw[n,s][i];y[-u]^=1<<j
        return dict(y)
    def image(self,W,n,s,i):
        return W.project(n,s,self.unpack(n,s,i))

import subprocess,os,tempfile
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

def check(work,rerun=True):
    check_adem()
    Q=Cone(degrees)
    Q.write(work/'Q.res')
    X=[Q.unpack(197,16,1<<i)for i in range(Q.dim(197,16))]
    assert X==[{5:1},{5:2},{5:4},{5:8},{4:4},{4:16}],X
    E,M=Q.factors(196,18)
    k=Q.raw[196,18].index((18,214,-7,2))
    assert not any(x>>k&1 for x,y in M.piv.values() if y>>len(E) and not y&((1<<len(E))-1))
    assert not Q.scalar[18,214,-7,2]
    H=sum((x>>k&1)<<i for i,x in enumerate(E))
    assert H==4
    print('PASS basis',X,'output mask',H,flush=True)
    if not rerun:return Q
    home=here.parent/'low'
    exe=work/'batch'
    subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(home/'batch.cpp'),'-o',str(exe)],check=True)
    with (work/'Q.log').open('w')as log:
        subprocess.run([exe,home/'power28.alg',work/'Q.res',work/'Q.json',str(width),'3','6','0','180',str(last),'0'],check=True,stderr=log)
    return Q
def verify(Q,file):
    R=Rows(Q,file)
    for i in range(6):R.prove([(197,16,i,2)],0)
    R.display()
    print('PASS the top coordinate is zero on the entire three-cell group')
if __name__=='__main__':
    with tempfile.TemporaryDirectory()as name:
        work=Path(name)
        Q=check(work)
        verify(Q,work/'Q.json')
