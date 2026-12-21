#!/usr/bin/env python3
"""Focused primary and affine probes, independent of missing legacy imports."""
from pathlib import Path
from collections import Counter, defaultdict
from functools import cache
import json

HERE = Path(__file__).resolve().parent
WORK = HERE.parents[1]

def low(x): return (x & -x).bit_length()-1

def comb(cols, mask):
    v=0
    while mask:
        j=low(mask);v^=cols[j];mask&=mask-1
    return v

def aff(cols, value=0):
    piv={};ker=[]
    for j,col in enumerate(cols):
        x=1<<j
        while col and low(col) in piv:
            v,w=piv[low(col)];col^=v;x^=w
        if col:piv[low(col)]=(col,x)
        else:ker.append(x)
    x=0
    while value and low(value) in piv:
        v,w=piv[low(value)];value^=v;x^=w
    return (None if value else x),ker

def basis(cols): return [v for i,v in enumerate(cols) if aff(cols[:i],v)[0] is None]

def data(path):
    out=defaultdict(list)
    for line in Path(path).read_text().splitlines():
        n,s,j,c,k=map(int,line.split());assert j==len(out[n,s]);out[n,s].append((c,k))
    return out

class Primary:
    def __init__(self,path):
        self.D=Counter();self.A=defaultdict(int);idx={}
        with Path(path).open() as f:
            self.header=list(map(int,next(f).split()))
            for j,line in enumerate(f):
                n,s,i,k,*r=map(int,line.split());assert k*2==len(r)
                assert i==self.D[n,s];idx[j]=(n,s,i);self.D[n,s]+=1
                for z,a in zip(r[::2],r[1::2]):
                    m,t,b=idx[z];assert t==s-1
                    self.A[m,t,n+1-m,b,i]^=a
    def Q(self,n,s,d,h):
        return [sum(((self.A[n,s,d,k,i]&h).bit_count()%2)<<i for i in range(self.D[n+d-1,s+1])) for k in range(self.D[n,s])]
    def H(self,n,s,d):return self.Q(n,s,d,1)
    def bs(self,n,s):return sum(self.D[m,s] for m in range(n))

class Affine:
    def __init__(self,path):
        self.piv={}
        def entry(v):
            if v is None:return ()
            (m,t,j),(n,s,i)=v;assert (m,t)==(n-1,s+2)
            return n,s,i,j
        for equation in json.loads(Path(path).read_text()):
            row=set()
            for v in equation:row^={entry(v)}
            row=self.reduce(row);assert row!={()}
            if row:self.piv[max(row)]=row
    def reduce(self,row):
        row=set(row)
        while row and max(row) in self.piv:row^=self.piv[max(row)]
        return row
    def normal(self,row):
        todo=set(row);out=set()
        while todo:
            key=max(todo)
            if key in self.piv:todo^=self.piv[key]
            else:todo.remove(key);out.add(key)
        return out
    def pair(self,n,s,inp,test):
        return self.normal({(n,s,i,j) for i in range(inp.bit_length()) if inp>>i&1 for j in range(test.bit_length()) if test>>j&1})
    def show(self,n,s,inp,m):
        return [self.pair(n,s,inp,1<<j) for j in range(m)]

def fmt(x):
    if x==set():return 0
    if x=={()}:return 1
    return sorted(x)

class FModel:
    def __init__(self,base,ids):
        self.base=base;self.C=data(ids)
    @cache
    def raw(self,n,s):
        D,H,Q,bs=self.base.D,self.base.H,self.base.Q,self.base.bs
        cells=[(k,j)for k,d in enumerate([0,2,6])for j in range(D[n-d,s])]
        cov=[(c,i-bs(n-[0,2,6][c],s))for c,i in self.C[n,s]]
        E=[0]*len(cells);A=H(n,s,1)+Q(n-2,s,3,3)+Q(n-6,s,7,15)
        i=D[n,s];j=D[n-2,s]
        E[i:i+j]=H(n-2,s,2)
        E[i+j:]=[a^(b<<D[n-1,s+1])for a,b in zip(Q(n-6,s,6,5),H(n-6,s,4))]
        B=H(n-1,s-1,2)+[z^(x<<i)for z,x in zip(Q(n-5,s-1,6,5),H(n-5,s-1,4))]
        assert all(not comb(E,x)and not comb(A,x)for x in B),(n,s)
        I=[1<<cells.index(c)for c in cov]
        assert len(I)==len(cells)-len(basis(E))-len(basis(B)),(n,s)
        V=[j for j,c in enumerate(cells)if c not in cov and c[0]>0]
        ecc=[E[j]for j in V];Y=[]
        for x in I:
            part,_=aff(ecc,comb(E,x));assert part is not None
            y=x^comb([1<<j for j in V],part);assert not comb(E,y);Y.append(y)
        def tofull(x):return comb(Y,x)
        def tomin(x):
            assert not comb(E,x),(n,s,x)
            t=aff(Y+B,x)[0];assert t is not None
            return t&((1<<len(Y))-1)
        assert all(tomin(y)==1<<j for j,y in enumerate(Y))
        return cells,cov,[comb(A,y)for y in Y],tofull,tomin
    def expand(self,n,s,x):
        D=self.base.D;v=self.raw(n,s)[3](x)
        return v%2**D[n,s],(v>>D[n,s])%2**D[n-2,s],v>>(D[n,s]+D[n-2,s])

class TModel:
    def __init__(self,base,fmodel,ids):self.base=base;self.f=fmodel;self.V=data(ids)
    @cache
    def row(self,n,s):
        D,H,Q,bs=self.base.D,self.base.H,self.base.Q,self.base.bs
        cells,cov,A,tofull,tomin=self.f.raw(n-1,s)
        d=D[n,s];cells=[(0,i)for i in range(d)]+[(c+1,i)for c,i in cells]
        cov=[(c,i-bs(n+1-2**c,s))for c,i in self.V[n,s]]
        _,ker=aff(A,0)
        K=[1<<j for j in range(d)]+[tofull(v)<<d for v in ker]
        B=self.f.raw(n,s-1)[2]
        r=lambda x:sum(((x>>cells.index(k))&1)<<i for i,k in enumerate(cov))
        assert len(cov)==len(K)-len(basis(B)),(n,s)
        i=D[n-1,s]
        B=H(n,s-1,1)
        B+=[u^(v<<d)for u,v in zip(Q(n-2,s-1,3,3),H(n-2,s-1,2))]
        B+=[u^(v<<d)^(w<<(d+i))for u,v,w in zip(Q(n-6,s-1,7,15),Q(n-6,s-1,6,5),H(n-6,s-1,4))]
        def minimize(x):
            piv={}
            for z in B:
                while z:
                    p=min((cells[j][0],cells[j][1],j)for j in range(len(cells))if z>>j&1)[2]
                    if p not in piv:piv[p]=z;break
                    z^=piv[p]
            for p in sorted(piv,key=lambda j:(cells[j][0],cells[j][1])):
                assert cells[p] not in cov,(n,s,cells[p])
                if x>>p&1:x^=piv[p]
            return r(x)
        assert len(basis([minimize(w) for w in K]))==len(cov)
        return cov,[minimize(1<<i)for i in range(d)],lambda z:minimize(tofull(z)<<d)

def main():
    b=Primary(WORK/'stabletails/t21.res')
    f=FModel(b,HERE/'cg124.ids');fp=Primary(HERE/'cg124.res')
    t=TModel(b,f,HERE/'taf.ids')
    df=Affine(HERE/'f13.json');dt=Affine(HERE/'taf13.json')
    assert f.raw(197,25)[2]==[13,64,128,1,0,0,0]
    assert [f.expand(197,25,1<<j)for j in range(7)]==[(0,17,0),(0,4,0),(0,8,0),(0,0,1),(0,16,2),(0,18,104),(0,16,80)]
    print('Base sigma B(184,24):',b.H(184,24,8))
    print('F sigma F(190,24):',fp.H(190,24,8))
    print('F target labels',f.raw(196,27)[1])
    for x in [1,2,4,8,16,32,64,96,98,100,102,97,99,101,103]:
        print('F(197,25)',x,'expand',f.expand(197,25,x),'D2',list(map(fmt,df.show(197,25,x,len(f.C[196,27])))))
    c,I,p=t.row(197,26)
    R,K=aff([sum(((v>>j)&1)<<i for i,v in enumerate(I))for j in range(len(c))],28)
    print('T target',c,'I',I,'test',R,'ambiguity',K)
    assert R is not None
    q,J,tt=t.row(198,24)
    print('T source',q,'I',J)
    for j,lab in enumerate(q):
        print('T D2 on',lab,fmt(dt.pair(198,24,1<<j,R)))
    c,cov,A,full,mini=f.raw(197,24)
    print('F19724 labels',cov,'alpha',A)
    _,ker=aff(A,0)
    for x in ker:
        print('F19724 alpha-kernel',x,'expand',f.expand(197,24,x),'T input',tt(x),'test',fmt(dt.pair(198,24,tt(x),R)),'F D2',list(map(fmt,df.show(197,24,x,len(f.C[196,26])))))

if __name__=='__main__':main()
