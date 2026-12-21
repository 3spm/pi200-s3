"""Recalculate the two stable products by exact free resolutions in admissible words.
The primary chain lifts here use no imported product tables or stable resolution.
"""
import gzip,json,sys,hashlib,struct
from collections import Counter,defaultdict
from pathlib import Path
from functools import cache
if not __debug__:raise RuntimeError("Enable checks.")
here=Path(__file__).resolve().parent
def bits(x):
 while x:
    i=x&-x;x^=i;yield i.bit_length()-1
def xor(q):
 x=0
 for y in q:x^=y
 return x
@cache
def words(d,b=100):
 if d==0:return ((),)
 if d<0:return ()
 return tuple((a,)+t for a in range(min(b,d),(d+1)//2-1,-1)for t in words(d-a,a//2))
@cache
def idx(d):return {w:i for i,w in enumerate(words(d))}
@cache
def normal(w):
 """The Adem relation for the leftmost inadmissible pair."""
 for i,(a,b) in enumerate(zip(w,w[1:])):
    if a>=2*b:continue
    return xor(normal(w[:i]+(a+b-j,)+((j,)if j else ())+w[i+2:])
                   for j in range(a//2+1)if not ((a-2*j)&~(b-j-1)))
 return 1<<idx(sum(w))[w]
def combine(rows,v):return xor(rows[i]for i in bits(v))
class Solver:
 def __init__(self):
    self.piv={};self.zero=[]
 def reduce(self,x,y=0):
    while x:
        i=x.bit_length()-1
        if i not in self.piv:break
        a,b=self.piv[i];x^=a;y^=b
    return x,y
 def add(self,x,y):
    x,y=self.reduce(x,y)
    if x:self.piv[x.bit_length()-1]=x,y
    else:self.zero.append(y)
    return x
 def lift(self,x):
    z,y=self.reduce(x)
    assert not z
    return y

class Stable:
 def __init__(self,n=5,limit=37):
    # F[s] contains generator degrees. B[s][t] holds each free summand's offset.
    self.F=[[0]]+[[]for _ in range(n)]
    self.B=defaultdict(list);self.lifts={};self.G=defaultdict(list);self.delta=defaultdict(list)
    for t in range(limit+1):self.B[0,t]=[0,len(words(t))]
    for s in range(1,n+1):
        for t in range(limit+1):self.step(s,t)
 def terms(self,s,t,x):
    if not x:return ()
    b=self.B[s,t];out=[]
    for i,h in enumerate(self.F[s]):
        if h>t:break
        q=(x>>b[i])&((1<<(b[i+1]-b[i]))-1)
        for z in bits(q):out.append((i,words(t-h)[z]))
    assert not x>>b[-1]
    return tuple(out)
 def apply(self,s,t,exp,w):
    return xor(normal(w+u)<<self.B[s,t][i] for i,u in exp)
 def step(self,s,t):
    # Image of the lower-degree generators of F_s at total degree t.
    D=Solver();b=[0];self.B[s,t]=b;g=self.F[s]
    for i,h in enumerate(g):
        for q,w in enumerate(words(t-h)):
            col=self.apply(s-1,t,self.delta[s][i],w)
            D.add(col,1<<(b[-1]+q))
        b.append(b[-1]+len(words(t-h)))
    # Add a basis of the quotient of the kernel by these decomposables.
    if s==1:K=[1<<i for i in range(len(words(t)))] if t else []
    else:
        K=self.lifts[s-1,t].zero
        assert all(not combine(self.cols(s-1,t),v)for v,_ in D.piv.values())
    for y in K:
        if D.add(y,1<<b[-1]):
            z=self.terms(s-1,t,y)
            assert all(w for i,w in z)
            g.append(t);self.G[s,t].append(len(g)-1)
            self.delta[s].append(z)
            b.append(b[-1]+1)
        else:
            # A dependent candidate was never inserted as a column.
            D.zero.pop()
    assert len(D.piv)==len(K)
    assert len(D.piv)+len(D.zero)==b[-1]
    self.lifts[s,t]=D
 @cache
 def cols(self,s,t):
    return tuple(self.apply(s-1,t,self.delta[s][i],w)
                 for i,h in enumerate(self.F[s])if h<=t for w in words(t-h))
 def right(self,w,j):
    # A map out of the stable Moore source with top w. Unit on its bottom.
    lo=w+j-1;hi=lo+1
    assert len(self.G[j,lo])==len(self.G[j,hi])==1
    i=self.G[j,lo][0];h=self.G[j,hi][0]
    assert all((i,(1,))not in self.delta[j+1][a]for a in self.G[j+1,hi])
    killed=any(v==(1,)for a,v in self.delta[j][h])
    return i,h,killed
def load():
 z=json.loads(gzip.decompress((here/'windows29.gz').read_bytes()))
 dim=Counter({(n,f):d for f,n,d in z['dims']})
 rows=defaultdict(list)
 for f,n,i,m,q,a in z['rows']:
    a=int(a,16);d=n+1-m
    assert 23<=f<=29 and 162<=m<=n<=201 and 0<=i<dim[n,f]and 0<=q<dim[m,f-1]
    assert 0<a<1<<len(words(d))
    rows[f,n,i].append((m,q,a))
 return dim,rows,z['files']
def lifts(S,dim,rows,n,s,w,j,x):
 """Lift U_{s+t} to F_t along the differentials and take the two Moore coordinates."""
 bot,top,_=S.right(w,j)
 prev={(n,i):((0,()),)for i in bits(x)}
 for t in range(1,j+1):
    curr={}
    for m in range(n,n+w+1):
        a=m-n+t
        for q in range(dim[m,s+t]):
            rhs=0
            for r,l,c in rows[s+t,m,q]:
                z=prev.get((r,l),())
                if z:
                    for b in bits(c):rhs^=S.apply(t-1,a,z,words(m+1-r)[b])
            if rhs:
                y=S.lifts[t,a].lift(rhs)
                assert combine(S.cols(t,a),y)==rhs
                curr[m,q]=S.terms(t,a,y)
    prev=curr
 def read(m,g,v):
    return sum(1<<i for i in range(dim[m,s+j])if (g,v)in prev.get((m,i),()))
 return read(n+w,bot,(1,))|(read(n+w-1,bot,())<<dim[n+w,s+j]),read(n+w,top,())
def products():
 S=Stable();dim,rows,_=load()
 res={}
 for m,w,j in [(163,15,3),(168,33,4)]:
    assert S.right(w,j)[2]==(w==15)
    for n,s in [(m,22),(m-1,25)]:
        z=[lifts(S,dim,rows,n,s,w,j,1<<i)for i in range(dim[n,s])]
        res[n,s,w,j]=z
        print('product',n,s,w,j,z,flush=True)
 return res
if __name__=='__main__':products()
