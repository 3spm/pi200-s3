"""Signed obstructions to lifting X20[9] and X20[11] through grade 25."""
import json,gzip,sys
from pathlib import Path
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'27-prime2-fifth'))
from six import (f,A,bits,dim,path,delta,atom,one,xor,middle,prod,cells,empty,
                 edge,long,op,projection)
from compress import pair,chart
if not __debug__:raise RuntimeError('Enable assertions')
data=json.loads(gzip.decompress((here/'rows.json.gz').read_bytes()))

def component(n,s,d,i,j,h=0):
    x=(n,s,i);y=(n+d-2,s+6,j)
    assert 183<=n and n+d<=203 and 0<=h<len(A.base[d]) and not long(x,y)
    q=empty
    for t in range(s+1,s+6):
        for z in middle(x,y,t):
            if not edge(x,z) or not edge(z,y):continue
            for a,v in op(z,y,t!=s+1):
                for b,w in op(x,z):
                    if A.mul(a,b)>>h&1:q^=prod(v,w)
    for t in range(s+2,s+6):
        for m in range(n-2,y[0]+2):
            for z in cells(m,t):
                if t==s+2 and not path(x,z):continue
                if t==s+3 and not f.tall(x,z):continue
                if t==s+4 and not long(x,z):continue
                if not edge(z,y):continue
                for a,v in op(z,y):
                    for u,b,w in f.section(x,z):
                        if A.obstruction(a,[(u,b)])>>h&1:q^=prod(v,w)
    return q


queries=[(10,20,180,2,0,2), (1,18,181,0,3,0), (7,20,181,3,3,1), (7,20,181,4,3,1)]

def extra():
    for source,value,table in zip(queries,(1,1,1,0),data["extra"],strict=True):
        q={source}
        c=one if value else empty
        for row in table:
            if row[0]=='chart':
                _,n,s,i,j=row
                assert 0<=i<dim[n,s] and 0<=j<dim[n-1,s+2]
                q^={(0,s,n,i,j,0)}
                for k,t in chart.d2(n,s,1<<i).items():
                    if t>>j&1:
                        c^=atom(0,-1,k) if k else one
                continue
            n,s,d,i,j,k=row
            x=(n,s,i);y=(n+d-2,s+3,j)
            assert n>=165 and n+d<=205 and 1<=d<=18 and 0<=k<len(A.base[d])
            assert 0<=i<dim[x[:2]] and 0<=j<dim[y[:2]]
            for z in middle(x,y,s+2):
                for a in delta(z,y):
                    if A.obstruction(a,pair(x,z))>>k&1:c^=one
                    e=z[0]+1-n
                    for h,b in enumerate(A.base[e]):
                        if A.mul(a,b)>>k&1:q^={(e,s,n,i,z[2],h)}
            for z in middle(x,y,s+1):
                for b in delta(x,z):
                    e=y[0]+1-z[0]
                    for h,a in enumerate(A.base[e]):
                        if A.mul(a,b)>>k&1:q^={(e,s+1,z[0],z[2],j,h)}
        for d,s,n,i,j,k in q:
            assert 180<=n and n+d-1>=180 and d<=13,(n,s,d,i,j,k)
            c^=f.invoke(0,d,s,n,i,j,k)
        print('Secondary sum',len(table),'rows and',len(q),'surviving entries',flush=True)
        assert not c

def outputs(mask,t,j):
    pieces=[]
    for i in bits(mask):
        terms,others=projection(20,i,t,j)
        assert not others
        pieces.append(terms)
    assert all(v[1:]==pieces[0][1:]for v in pieces)
    return [xor(v[0]for v in pieces),*pieces[0][1:]]

def coefficient(r,key):
    return xor(frozenset((tuple(i for i in m if i!=key),))for m in r if key in m)

def tests():
    a=outputs(9,23,0)
    b=outputs(9,25,1)
    t=[a[0],*b[7:]]
    t.extend(q^(one if i in (1,4) else empty)for i,q in enumerate(a[1:]))
    # The five linear combinations in the X21 correction.
    targets=[b[1],b[3],b[4],b[6],b[2]^b[5]]
    r=b[0]^one
    for spec in ((195,19,6,1,1,0),(195,19,6,0,1,2),
                 (196,19,5,0,1,0),(195,19,4,0,0,0)):
        r^=component(*spec)
    for h in targets:
        # Use the preceding zeroes in the principal sum.
        key=min(k for m in h for k in m)
        r^=prod(coefficient(r,key),h)
    for j in (1,2):
        # Clear the two Z entries from stem 198 by degree-two equations.
        key=(7,0,21,198,j,0,0)
        r^=prod(coefficient(r,key),f.relation(5,False,197,20,2,j,0)[0])
    targets.append(r)
    for q,rows in zip(targets,data['five'],strict=True):
        t.append(q^xor(f.relation(5,False,*spec)[k] for *spec,k in rows))
    # Compare the final polynomial to the three terms evaluated in extra().
    a,b,c,e=[f.invoke(0,*z) for z in queries]
    d=f.invoke(0,1,18,181,0,4,0)
    t[-1]^=a^prod(b,c)^prod(d,e)

    a=outputs(11,23,0)
    b=outputs(11,24,2)
    c=outputs(11,25,3)
    q=atom(5,1,23,199,0,5,0)
    r=one^c[0]^b[0]^prod(one^q,a[0])
    for i in bits(11):
        r^=component(200,20,1,i,5)
        r^=f.relation(5,False,200,20,3,i,5)[1]
    t.append(r)
    t.extend(z^(one if i in (1,4,7) else empty)for i,z in enumerate(b[1:]))
    for i,z in enumerate(c[1:7]):
        r=z^(q if i in (1,4) else empty)
        t.append(r^f.relation(5,False,200,21,1,i,5)[0])
    t.extend(z^(one if i==1 else empty)for i,z in enumerate(c[7:]))
    return t

def main():
    f.data=data
    f.invoke=f.readV()
    extra()
    t=tests()
    assert len(t)==38
    assert all(k[0] in (0,1,2,5,6,23) for r in t for m in r for k in m)
    F=f.WSystem()
    for diff,key in enumerate(('merged.w','merged.h')):
        for row in data[key]:
            if row[0]=='chart':
                assert not diff
                q=f.sphere(*row[1:])
            else:q=f.relation(4,diff,*row[:-1])[row[-1]]
            F.add(q)
        print('Ranks',len(F.p),len(F.tests.rows),flush=True)
    for h,r in enumerate(t):
        z=F.tests.red(F.sub(r))
        if z:z=F.tests.red(F.sub(z))
        assert not z,(h,len(z),sorted(z)[:4])
    print('Passed',len(t),'tests and four secondary sums. Both lifts excluded.')
if __name__=='__main__':main()
