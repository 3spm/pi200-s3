"""Short signed equation sums in five-grade intervals."""
from collections import defaultdict
from functools import cache,lru_cache
import json,gzip,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'23-prime2-compression'))
from compress import A,chart,delta,dim,bits,atom,xor,one,middle,path,Linear

if not __debug__:raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
data=json.loads(gzip.decompress((here/'rows.json.gz').read_bytes()))
# Boolean polynomials use tags 0,1,2 for V and the two differences.
# Tag 3 indexes ordinary third-chart parameters and tag 4 earlier-boundary
# coefficients. The remaining tags 5,6,7 stand for W, H and Z.
zero=frozenset()

def prod(f,g):
    if not f or not g:return zero
    if f==one:return g
    if g==one or f==g:return f
    r=set()
    for a in f:
        for b in g:
            k=tuple(sorted(set(a+b)))
            if k in r:r.remove(k)
            else:r.add(k)
    return frozenset(r)

def gauge(diff,specs,V):
    """The chosen zeroes are independent coordinates of delta K + K delta."""
    linear=Linear(diff)
    for n,s,d,i,j,k in specs:
        m=n+d-1
        x=(n,s,i);y=(m,s+2,j)
        assert 180<=n<=m<=204 and 10<=s<=25
        assert 0<=i<dim[n,s] and 0<=j<dim[m,s+2]
        v=V.var(x,y,k)
        assert v and v not in V.rows and 0<=k<len(A.base[d])
        row=set()
        for h in range(n,m+1):
            for z in cells(h,s+1):
                l=z[2];p=delta(x,z);q=delta(z,y)
                if diff and not (p and q):continue
                for a in q:
                    for b,w in enumerate(A.base[h-n]):
                        if A.mul(a,w)>>k&1:row^={(h-n,s,n,i,l,b)}
                for b in p:
                    for a,w in enumerate(A.base[m-h]):
                        if A.mul(w,b)>>k&1:row^={(m-h,s+1,h,l,j,a)}
        linear.insert(row)
        V.rows[v]=()
    assert len(linear.rows)==len(specs)
    print('gauge',len(specs),flush=True)

def readV():
    tables=[]
    for diff,key in enumerate(['vs','ls']):
        U=Linear(bool(diff))
        gauge(bool(diff),data[key+'.zero'],U)
        for spec in data[key+'.sums']:
            if spec[0]=='chart':
                _,n,s,i,j=spec
                assert not diff and 0<=i<dim[n,s] and 0<=j<dim[n-1,s+2]
                p=chart.d2(n,s,1<<i)
                q={(-1,k)if k else () for k,m in p.items() if m>>j&1}
                U.insert(q^{(0,s,n,i,j,0)})
            else:
                assert 10<=spec[1]<=24
                U.equation(*spec)
        print('secondary',len(U.rows),flush=True)
        tables.append(U)
    def invoke(side,d,s,n,i,j,a):
        U=tables[bool(side)]
        q=U.value((d,s,n,i,j,a))
        if side!=2:return q
        # Independent copy of the homogeneous solution for V''+V.
        return frozenset(((2,*m[0][1:]),) for m in q)
    return invoke

@cache
def V(x,y,p=0):
    n,s,i=x;m,t,j=y
    assert t==s+2 and 0<=p<=2
    if m<n-1:return ()
    d=m+1-n
    out=[]
    for a,w in enumerate(A.base[d]):
        v=invoke(0,d,s,n,i,j,a)
        if p and path(x,y):v^=invoke(p,d,s,n,i,j,a)
        if v:out.append((w,v))
    return tuple(out)

def cells(n,s):
    for i in range(dim.get((n,s),0)):yield n,s,i

@cache
def tall(x,y):
    # A chain having length at least grade difference minus one.
    n,s,i=x;m,t,j=y
    if m<n-1:return False
    if path(x,y):return True
    if t==s+2:return bool(V(x,y))
    for a in range(n-1,m+1):
        for z in cells(a,s+2):
            if path(z,y) and V(x,z):return True
    for a in range(n,m+2):
        for z in cells(a,s+1):
            if delta(x,z) and tall(z,y):return True
    return False

# Formal operation coefficients. The tags 5 and 6 distinguish W from H.

@lru_cache(200)
def ops(x,y,p=0):
    n,s,i=x;m,t,j=y
    if t==s+1:return tuple((w,one)for w in delta(x,y))
    if t==s+2:return V(x,y,p)
    if m<n-1:return ()
    assert t-s in (3,4) and 0<=p<=int(t==s+3)
    tag=5 if t==s+3 else 7
    assert not (path if tag==5 else tall)(x,y),(x,y)
    d=m+1-n
    shifted=p and tall(x,y)
    out=[]
    for a,w in enumerate(A.base[d]):
        v=atom(tag,d,s,n,i,j,a)
        if shifted:v^=atom(6,d,s,n,i,j,a)
        out.append((w,v))
    return tuple(out)

def pairs(x,y,p=0):
    n,s,_=x
    for t in range(s+1,y[1]):
        for z in middle(x,y,t):
            if t==s+1 and not delta(x,z):continue
            if t==y[1]-1 and not delta(z,y):continue
            if t==s+2 and not V(x,z,p):continue
            if t==s+3 and t==y[1]-2 and not V(z,y,p+2):continue
            for a,f in ops(z,y,p+t-s-1):
                for b,g in ops(x,z,p):yield a,b,prod(f,g)

@lru_cache(2500)
def section(x,y):
    d=y[0]+2-x[0]
    if d<0:return ()
    # The low bits vanish on actual choices. Retain the integer carries
    # together with the Y components before applying the section.
    lo=defaultdict(frozenset);hi=defaultdict(frozenset)
    for a,b,p in pairs(x,y):
        for i in bits(A.mul(a,b)):
            hi[-1,i]^=prod(lo[i],p)
            lo[i]^=p
        for i in bits(A.two.get((a,b),0)):hi[-1,i]^=p
        for u,v in A.ycomponent(a,b):
            for i in bits(v):hi[u,i]^=p
    return tuple((u,A.base[d-A.corr_deg(u)][i],p)
                 for (u,i),p in hi.items() if p)

@lru_cache(12)
def relation(g,diff,n,s,d,i,j):
    x=(n,s,i);y=(n+d-2,s+g,j)
    assert 0<=i<dim[x[:2]] and 0<=j<dim[y[:2]]
    assert 10<=s<=27-g and 0<=d<=15
    assert n>=g+177 and n+d<=209-g and not (path if g==4 else tall)(x,y)
    out=[zero]*len(A.base[d])
    for p in range(1+diff):
        for a,b,f in pairs(x,y,p):
            for k in bits(A.mul(a,b)):out[k]^=f
    # On a row for H the sections agree, as every triple uses direct entries.
    if diff:return tuple(out)
    for t in range(s+2,s+g):
        for m in range(n-2,y[0]+2):
            for z in cells(m,t):
                if t==s+2 and not path(x,z):continue
                if g==5 and t==s+3 and not tall(x,z):continue
                for a,f in ops(z,y):
                    for u,w,q in section(x,z):
                        for k in bits(A.obstruction(a,[(u,w)])):out[k]^=prod(f,q)
    return tuple(out)

def sphere(n,s,x,j):
    assert 10<=s<=24 and 0<=j<dim[n-1,s+3]
    L,C,B=chart.third(n,s)
    col=C[L.index(x)]
    row=xor(atom(3,k) if k else one for k,m in col.items() if m>>j&1)
    row^=xor(atom(4,n,s,x,h)for h,b in enumerate(B) if b>>j&1)
    row^=xor(atom(5,0,s,n,i,j,0) for i in bits(x))
    for z in cells(n-1,s+2):
        if delta(z,(n-1,s+3,j)):
            low=zero
            for i in bits(x):
                v=invoke(0,0,s,n,i,z[2],0)
                row^=prod(low,v)
                low^=v
    return row

class Solve:
    def __init__(self):
        self.rows={}
    def red(self,q,full=True):
        z=set(q);r=set()
        while z:
            i=max(z);z.remove(i)
            if i in self.rows:z.symmetric_difference_update(self.rows[i])
            elif full:r.add(i)
            else:
                assert i
                self.rows[i]=frozenset(z)
                break
        return frozenset(r)
    def add(self,q):
        self.red(q,False)

# The W and H variables occur only linearly in the four-grade equations.

class WSystem:
    def __init__(self):
        self.p={}
        self.tests=Solve()
    def add(self,row):
        assert all(len(m)<=1 or all(k[0]<4 for k in m) for m in row)
        z={m[0] for m in row if len(m)==1 and m[0][0]>=4}
        q=row^frozenset((k,)for k in z)
        while z:
            i=max(z);z.remove(i)
            if i not in self.p:
                self.p[i]=frozenset(z),q
                return
            a,b=self.p[i];z.symmetric_difference_update(a);q^=b
        self.tests.add(q)
    @cache
    def value(self,i):
        if i not in self.p:return atom(*i)
        a,b=self.p[i]
        return b^xor(self.value(j)for j in a)
    def sub(self,q):
        # Reduce each factor before multiplying. Reducing the final
        # polynomial alone need not detect these consequences.
        def mono(m):
            f=one
            for i in m:f=prod(f,self.tests.red(self.value(i)))
            return f
        return xor(mono(m) for m in q)

def Z(n,s,x,t):
    assert 0<x<(1<<dim[n,s]) and 0<t<(1<<dim[n-1,s+4])
    assert not any(tall((n,s,i),(n-1,s+4,j))for i in bits(x)for j in bits(t))
    return xor(atom(7,0,s,n,i,j,0)for i in bits(x)for j in bits(t))

def chart_checks():
    def second(n,s):
        return [chart.d2(n,s,x)for x in chart.raw(n,s)]
    for n,s,x in [(201,20,2),(189,18,137)]:
        # Zero second columns on the support and throughout the next grade.
        assert all(not chart.d2(n,s,1<<i)for i in bits(x))
        assert not any(second(n,s+1))
        # h_0 x = 0, and h_0 entering the fourth target vanishes.
        for z in cells(n,s+1):
            assert sum(bool(delta((n,s,i),z))for i in bits(x))%2==0
        assert not any(delta(z,y)for z in cells(n-1,s+3)for y in cells(n-1,s+4))
    assert chart.D(201,20,2)=={2437:1}
    assert not chart.B(201,20)
    assert not chart.d2(190,15,48) and not any(second(190,16))
    assert chart.D(190,15,48)=={0:137,1130:64} and not chart.B(190,15)
    assert not any(second(189,20))
    assert chart.third(189,19)==(chart.raw(189,19),[{1576:4}]+[{}]*5,[])
    assert second(201,22)==[{0:57}]+[{}]*4
    assert chart.third(201,21)==([1,2],[{0:12},{}],[57])
    assert all((m&33).bit_count()%2==0 for m in (12,57))
    # Two already counted outgoing ranks at the target.
    assert second(200,24)==[{}, {0:16}, {}, {}, {}, {}]
    assert chart.D(200,24,1)=={0:16} and not chart.B(200,24)

def main():
    global invoke
    chart_checks()
    invoke=readV()
    c=atom(3,1042)^atom(3,1043)
    v=invoke(0,1,18,189,3,2,0)^invoke(0,2,18,189,0,2,0)
    targets=[Z(201,20,2,33)^Z(189,18,137,4)^one^prod(v,c),
             c,atom(3,1130),atom(3,2437),atom(3,1576)^c]
    assert list(map(len,data['five']))==[46,1,2]
    for i,table in enumerate(data['five']):
        for *r,a in table:targets[i]^=relation(5,False,*r)[a]
        assert all(k[0]!=7 for m in targets[i] for k in m)
        print("Remaining terms",i,len(targets[i]),flush=True)
    F=WSystem()
    for diff,key in enumerate(['smw','smh']):
        for spec in data[key]:
            if spec[0]=='chart':
                assert not diff
                q=sphere(*spec[1:])
            else:q=relation(4,diff,*spec[:-1])[spec[-1]]
            F.add(q)
        print("Four-grade ranks",len(F.p),len(F.tests.rows),flush=True)
    for i,target in enumerate(targets):
        assert not F.tests.red(F.sub(target)),i
    print("p1042+p1043 = p1130 = p2437 = p1576 = 0")
    print("Test 33 on d4 U(201,20)[2] is one. Extra incoming rank at 24.")
if __name__=='__main__':main()
