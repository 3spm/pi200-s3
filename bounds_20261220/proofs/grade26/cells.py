"""Reconstruct cochains and unit contractions with the Cartan formula.
Only the outputs of window.gz and the eleven indicated Steenrod squares are used.
"""
import sys,math,os,hashlib
from collections import defaultdict,Counter
from pathlib import Path
from functools import cache
from right import window,words,combine,bits,xor,Solver,here,normal
src=here.parents[1]/'source'
sys.path.insert(0,str(src/'work/secondary'))
from milnor import Algebra
width=15
lo,hi,first,last=158,179,19,27
A=Algebra(width)
A.mulvec=cache(A.mulvec)
degrees=(0,2,3,4,5,6,7,10,11)
edges={(0,2),(2,3),(0,4),(4,6),(6,7),(5,7),(6,10),(2,10),(10,11),(7,11),(3,11)}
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
                            if d>width+v:continue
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
def connect(x):
    # A cochain supported only on cell 0 has this primary obstruction on the positive cells.
    dim,D=window();o={}
    for v in degrees[1:]:
        col=0
        for i in range(dim[169+v,25]):
            for m,j,a in D[169+v,25,i]:
                if m==170 and x>>j&1:
                    col^=xor(act(words(v)[b],0)for b in bits(a))<<i
        o[v]=col
    return o
def prepare(out):
    check_adem()
    V=Cone(degrees[1:]);V.write(out/'V.res')
    W=Cone(degrees);W.write(out/'W.res')
    X=W.project(171,21,{0:8,5:2,6:20})
    assert X==2120 and W.unpack(171,21,X)[0]==8
    J=[V.image(W,170,23,1<<i)for i in range(V.dim(170,23))]
    assert J==[0,1,4096,0,2,4,8,16,32,64,128,256,512,1024,2048,4096,4096]
    assert W.dim(170,23)==14 and V.dim(169,25)==20
    assert V.unpack(170,23,2)=={10:8} and V.unpack(169,25,1)=={11:4}
    C=[V.project(169,25,connect(1<<i))for i in range(7)]
    assert C==[16,32,16520,262208,524424,0,1]
    print('PASS lift',X,'connecting columns',C,'quotient columns',J,flush=True)
    return V,W,X,J
if __name__=='__main__':
    import tempfile
    with tempfile.TemporaryDirectory()as folder:prepare(Path(folder))
