"""Matrix quotients and joint constraints on the d4 rank at U(200,27)."""
from page4 import *
from actions import Actions
from family import Affine,constrained
from moore import combination,left_compose,symbols
from deep import DEEP
from collections import defaultdict,Counter

def deep_actions(m):
    A=Actions(m)
    with (BASE/'primary/deep.res').open()as f:
        lo,hi,l,r,count=map(int,next(f).split())
        gen=[]
        cur=defaultdict(Counter)
        for line in f:
            n,s,i,k,*pairs=map(int,line.split())
            gen.append((n,s,i))
            if n<192:continue
            for idx,val in zip(pairs[::2],pairs[1::2]):
                a,t,j=gen[idx]
                b=n+1-a
                if a>=192 and b in [1,2,3,4,5,8,9]:
                    cur[a,t,b][j]^=(val&1)<<i
                    if b==3:cur[a,t,-3][j]^=((val>>1)&1)<<i
        assert len(gen)==count
        for n in range(192,r+1):
            for s in range(lo,hi):
                for b in [1,2,3,-3,4,5,8,9]:
                    if n+abs(b)-1>r:continue
                    col=[cur[n,s,b][i] for i in range(m.data.dim[n,s])]
                    if b==1:assert m.data.h[n,s]==col
                    assert A.mats.setdefault((n,s,b),col)==col
    return A

class Sequence:
    def __init__(self):
        m,_=constrained(DEEP)
        self.p=m.at(1)
        self.actions=deep_actions(m)
        point=json.loads((CERT/'page4.json').read_text())
        self.data={3:{(k,n,s):v for k,n,s,v in point['d3']}}
        self.checks={}
    def dim(self,r,k,n,s):return len(self.space(r,k,n,s))
    def d(self,r,k,n,s):
        if s<12:return []
        if (k,n,s) in self.data[r]:return self.data[r][k,n,s]
        # Outside the finite calculation the incoming image is not modeled.
        if n+(k=='M')>203:return []
        return [0]*self.dim(r,k,n,s)
    @cache
    def space(self,r,k,n,s):
        if r==3:return (self.p.space if k=='M'else self.p.u)(n,s)
        return homology(self.dim(r-1,k,n,s),self.d(r-1,k,n,s),self.d(r-1,k,n+1,s-r+1))
    @cache
    def primary(self,r,key,n,s):
        if r==3:return self.actions.induced(self.p,key,n,s)
        a,b,i,j=TYPES[key]
        return induce(self.space(r,a,n,s),self.space(r,b,n+i,s+j),self.primary(r-1,key,n,s))
    def raw(self,r,key,x):
        k,n,s=key
        if r==3:return self.space(3,*key).project(x)
        return self.space(r,*key).project(self.raw(r-1,key,x))
    def lift(self,r,key,x):
        v=self.space(r,*key).lift(x)
        if r==3:return v
        return self.lift(r-1,key,v)
    def beta(self,r,n,s):
        return compose(self.primary(r,'j',n,s),self.primary(r,'k',n,s))
    def hom(self,r,n,s):
        i,o=self.beta(r,n+1,s),self.beta(r,n,s)
        h=homology(self.dim(r,'M',n,s),o,i)
        return [len(o),rank(i),rank(o),len(h)],i,o

class Matrix:
    def __init__(self,T,r=4,left=196,right=202,low=12,high=40,endpoint=False):
        self.t=T;self.r=r;self.a=Affine();self.v={};self.count=Counter()
        i=0
        for k in ['U','M']:
            for n in range(left,right+1-int(k=='M')):
                for s in range(low,high+1):
                    d=T.dim(r,k,n,s)
                    h=T.dim(r,k,n-1,s+r)
                    zero=endpoint and k=='U' and s<=32 and (n==200 and s!=27 or n==201 and s!=29)
                    self.v[k,n,s]=[[0 if zero else 1<<(i+j*h+l+1) for l in range(h)]for j in range(d)]
                    if not zero:i+=d*h
        self.size=i
    def edges(self,keys=TYPES):
        t=self.t;r=self.r
        for key in keys:
            a,b,i,j=TYPES[key]
            for (k,n,s),U in self.v.items():
                if k!=a or (b,n+i,s+j)not in self.v:continue
                V=self.v[b,n+i,s+j]
                F=t.primary(r,key,n,s)
                G=t.primary(r,key,n-1,s+r)
                h=t.dim(r,b,n+i-1,s+j+r)
                R=rows(G,h)
                for x,d in zip(F,U,strict=True):
                    for u,v in zip(left_compose(R,d),combination(V,x,h),strict=True):
                        self.a.add(u^v);self.count[key]+=1
    def reduced(self,key):
        return [[self.a.reduce(x) for x in c] for c in self.v[key]]
    def evaluate(self,pt):
        return {k:evaluate(v,pt)for k,v in self.v.items()}
    def columns(self,key,*masks):
        t=self.t;r=self.r
        k,n,s=key
        return [combination(self.reduced(key),t.raw(r,key,x),t.dim(r,k,n-1,s+r)) for x in masks]

def diagnose(t):
    for k,n,s in [('U',200,27),('U',199,26),('U',199,31),('U',201,29),('U',200,33)]:
        id=k,n,s
        print(id,'d3',t.d(3,*id),'E4 reps',[t.lift(4,id,u) for u in units(t.dim(4,*id))])
    a=Matrix(t,endpoint=True)
    print('size',a.size)
    for group in [['U1','U2','U4','U8'],['k','j'],['M1','M2','M4','M8'],['extension','coextension']]:
        a.edges(group)
        c=a.columns(('U',200,27),2,64)
        print(group,'piv',len(a.a.pivots),'n27',[[list(bits(x))[:10]for x in col]for col in c])
    return a

if __name__=='__main__':
    t=Sequence()
    diagnose(t)
