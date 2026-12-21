"""Check Yoneda products from the primary windows without imported product tables."""
from right29 import Stable,Solver,words,combine,normal,bits,xor,here
from collections import Counter,defaultdict
import json,gzip
from functools import cache
@cache
def load():
 z=json.loads(gzip.decompress((here/'windows33.gz').read_bytes()))
 dim=Counter({(n,f):d for f,n,d in z['dims']})
 rows=defaultdict(list)
 for f,n,i,m,q,a in z['rows']:
    a=int(a,16);d=n+1-m
    assert 25<=f<=36 and 153<=m<=n<=201 and 0<=i<dim[n,f]and 0<=q<dim[m,f-1]
    assert 0<a<1<<len(words(d))
    rows[f,n,i].append((m,q,a))
 return dim,rows,z
def basis(v):
 A=Solver()
 return [x for x in v if A.add(x,0)]
def span(v):
 L={0}
 for x in v:L|={y^x for y in L}
 return L
def right(S,w,j,l=2):
 def eta(w,j):
    return [sum(1<<r for r,b in enumerate(S.G[j+1,w+2+j]) if (a,(2,))in S.delta[j+1][b])for a in S.G[j,w+j]]
 d=len(S.G[j,w+j])
 O=[1<<i for i in range(d)]
 B=eta(w-1,j-1)if l else []
 top=basis(B+O)[len(basis(B)):]
 if not l:return top
 E=eta(w-2,j);Z=Solver()
 for i,z in enumerate(E):Z.add(z,1<<i)
 return top+[z<<d for z in Z.zero]
def product(S,n,s,w,j,l=0):
 dim,rows,z=load()
 def lift(x):
    prev={(n,i):((0,()),)for i in bits(x)}
    for t in range(1,j+1):
        curr={}
        for m in range(n,n+w+1):
            a=m-n+t
            for q in range(dim[m,s+t]):
                rhs=0
                for r,i,c in rows[s+t,m,q]:
                    h=prev.get((r,i),())
                    if h:
                        for b in bits(c):rhs^=S.apply(t-1,a,h,words(m+1-r)[b])
                if rhs:
                    y=S.lifts[t,a].lift(rhs)
                    assert combine(S.cols(t,a),y)==rhs
                    curr[m,q]=S.terms(t,a,y)
        prev=curr
    def read(m,g,v):
        return sum(1<<i for i in range(dim[m,s+j])if (g,v)in prev.get((m,i),()))
    return [read(n+w,g,())for g in S.G[j,w+j]]+([]if not l else
       [read(n+w,g,(2,))|(read(n+w-2,g,())<<dim[n+w,s+j])for g in S.G[j,w+j-2]])
 Y=right(S,w,j,l)
 cols=[lift(1<<i)for i in range(dim[n,s])]
 return Y,[[combine(c,y)for c in cols]for y in Y]
def products():
 S=Stable(n=9,limit=54)
 print('Stable resolution complete',flush=True)
 result={}
 for a in [(154,24,47,5,2),(153,27,47,5,2),(154,24,46,8,2),(154,24,20,4),(153,27,20,4),(180,29,20,4),(179,32,20,4)]:
    y,t=product(S,*a)
    print(a,y,t,flush=True);result[a]=t
 return result
if __name__=='__main__':products()
