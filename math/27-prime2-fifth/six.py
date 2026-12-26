"""Obstruction tests in six-grade intervals."""
from functools import cache
from pathlib import Path
import sys,gzip,json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'25-prime2-filtration24'))
import fourth as f
from fourth import A,bits,dim,path,delta,atom,one,xor,middle
if not __debug__:raise RuntimeError('Enable assertions')
data=json.loads(gzip.decompress(Path(__file__).with_name('rows.json.gz').read_bytes()))
prod=f.prod
cells=f.cells
empty=f.zero

@cache
def edge(x,y):
    g=y[1]-x[1]
    if g==1:return bool(delta(x,y))
    if g==2:return f.tall(x,y)
    if g==3:return y[0]>=x[0]-1
    assert g>=4
    return True

@cache
def long(x,y):
    # A chain with at least g-2 strict comparisons.
    n,s,_=x;m,t,_=y
    if m<n-2:return False
    if t==s+3:return edge(x,y)
    for a in range(n-1,m+1):
        for z in cells(a,s+3):
            if path(z,y):return True
    for a in range(n-1,m+2):
        for z in cells(a,s+2):
            if f.V(x,z) and f.tall(z,y):return True
    for a in range(n,m+3):
        for z in cells(a,s+1):
            if delta(x,z) and long(z,y):return True
    return False

def op(x,y,shift=False):
    n,s,i=x;m,t,j=y
    if m<n-1:return ()
    g=t-s;d=m+1-n
    if g==1:return f.ops(x,y)
    if g<=4 and not shift:return f.ops(x,y)
    if g==2:
        # The homogeneous coordinates vanish at the degrees used here.
        assert f.V(x,y)==f.V(x,y,1)
        return f.V(x,y)
    if g==3 and not f.tall(x,y):return f.ops(x,y)
    if g==4 and not long(x,y):return f.ops(x,y)
    if g==5:assert not long(x,y)
    # A separate formal variable for any shifted nondirect entry.
    return [(w,atom(10 if g==5 else 20+g,d,s,n,i,j,k))
            for k,w in enumerate(A.base[d])]

def six(n,s,d,i,j):
    x=(n,s,i);y=(n+d-2,s+6,j)
    assert not long(x,y)
    q=empty
    for t in range(s+1,s+6):
        for z in middle(x,y,t):
            if not edge(x,z) or not edge(z,y):continue
            for a,v in op(z,y,t!=s+1):
                for b,w in op(x,z):
                    if A.mul(a,b)&1:q^=prod(v,w)
    for t in range(s+2,s+6):
        for m in range(n-2,y[0]+2):
            for z in cells(m,t):
                if t==s+2 and not path(x,z):continue
                if t==s+3 and not f.tall(x,z):continue
                if t==s+4 and not long(x,z):continue
                if not edge(z,y):continue
                for a,v in op(z,y):
                    for u,b,w in f.section(x,z):
                        if A.obstruction(a,[(u,b)])&1:q^=prod(v,w)
    return q

def scalar(x,y):
    g=y[1]-x[1]
    if g==2:return f.invoke(0,0,x[1],x[0],x[2],y[2],0)
    return atom({3:5,4:7,5:10}[g],0,x[1],x[0],x[2],y[2],0)

def projection(s,i,t,j,omit=0):
    x=(200,s,i);y=(199,t,j)
    sources=[x]
    for a in range(s+1,min(s+3,t-1)):
        sources.extend(z for z in cells(200,a) if not (a==s+1 and (omit>>z[2]&1)))
    # The source coordinates are a common antichain.
    assert not any(edge(u,v) for u in sources for v in sources if u[1]<v[1])
    if t==s+5:assert not any(edge(z,y)for z in cells(200,s+3))
    null=[]
    for u in sources:
        g=t-u[1]
        if g==5:assert not long(u,y)
        if g==4:assert not f.tall(u,y)
        if u!=x and g>=3:assert not (long if g==4 else f.tall)(u,y),(u,y)
        for a in range(u[1]+1,t):
            for z in middle(u,y,a):
                if edge(u,z) and edge(z,y):
                    assert z[0]==199 and z[1]>=u[1]+2,(u,z,y)
                    null.append(scalar(u,z))
    print('Projection',s,t,'scalar checks',len(null),flush=True)
    return [scalar(u,y)for u in sources],null

def requirements():
    q=six(199,16,2,6,3)
    a=six(200,20,1,1,5)
    p=atom(5,1,23,199,0,5,0)
    # All output comparisons are bit masks on Y.
    A,u=projection(17,6,20,0)
    B,v=projection(17,6,21,4,4)
    C,w=projection(17,6,22,3,6)
    D,z=projection(20,1,23,0)
    E,k=projection(20,1,24,2)
    G,l=projection(20,1,25,3)
    # Z entries in order matching the five-grade sums.
    t=[B[0],*C[1:4],E[0]^D[0]^prod(p,D[0])^G[0]^one^a]
    t.extend(h^(p if i in (1,4) else empty) for i,h in enumerate(G[1:7]))
    for r,table in enumerate(data['five']):
        for *spec,h in table:t[r]^=f.relation(5,False,*spec)[h]
    def match(rows,L):
        assert len(rows)==len(L),(len(rows),len(L))
        t.extend(a^b for a,b in zip(rows,L))
    match(A,[empty]*3+[one]+[empty]*2)
    match(B[1:],[empty,one]+[empty]*7)
    match(C[:1]+C[4:],[one^q]+[empty]*5)
    match(D[1:],[empty,one,empty,empty,one,empty])
    match(E[1:],[empty,one,empty,empty,one,empty,empty,one,empty,empty])
    match(G[7:],[empty,one,empty,empty])
    t.extend(u+v+w+z+k+l)
    return t

def main():
    # Both inputs pass the second and third tests. The earlier loss on
    # mask 16 has nonzero third image as in the degree-177 calculation.
    chart=f.chart
    for s,k in ((17,64),(20,2)):
        assert not chart.d2(200,s,k) and not chart.D(200,s,k)
    assert chart.D(200,17,16)=={2225:4,2226:4,2229:4,2332:4}
    assert chart.B(200,17)==[1]
    assert chart.raw(200,20)==[1,2,4,8]
    assert not any(chart.d2(200,20,x) for x in chart.raw(200,20))
    # Fresh secondary coordinates with the row lists of this calculation.
    f.data=data
    f.invoke=f.readV()
    T=requirements()
    assert all(k[0]in (0,1,2,5,6) for t in T for m in t for k in m)
    F=f.WSystem()
    # The one-page-lower relation proved in the filtration-24 calculation.
    F.add(atom(3,1042)^atom(3,1043))
    for row in data['q.w']:
        if row[0]=='chart':q=f.sphere(*row[1:])
        else:q=f.relation(4,False,*row[:-1])[row[-1]]
        F.add(q)
    print('Four-grade ranks',len(F.p),len(F.tests.rows),flush=True)
    for h,r in enumerate(T):
        z=F.tests.red(F.sub(r))
        if z:z=F.tests.red(F.sub(z))
        assert not z,(h,len(z),sorted(z)[:4])
    assert len(T)==53
    print('Passed',len(T),'identities. Noncycles at X17[64] and X20[2].')
if __name__=='__main__':main()
