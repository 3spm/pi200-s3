"""Locate the remaining real d2 detector on the RP24 and RP25 skeleta."""
from pathlib import Path
from tempfile import TemporaryDirectory
import os
G=Path('bounds_20261220/proofs/degrees/four.py').resolve()
src=G.read_text().split('\nZ=1',1)[0]
src=src.replace(' gone={}\n'," raw0={x:{y:v for y,v in row.items() if y[1]==x[1]} for x,row in dx.items() if (x[1]-x[0],x[0]) in slots}\n gone={}\n")
src+='\n'
token=" print(tag,len(X),ind[cref+S,7],ind[cref+S-1,9],flush=True)"
assert src.count(token)==1
src=src.replace(token,token+"\n return raw0,gone,cyc,[x for x in X if (x[1]-x[0],x[0]) in slots]")

def build(name,step,maximum,first=None):
    slots={(169+maximum,11),(168+maximum,13)}
    a={'__file__':str(G),'slots':slots}
    exec(src,a);a['Z']=step
    with TemporaryDirectory() as q:
        old=Path.cwd();os.chdir(q)
        try:return a['work'](name,range(first or step,maximum+1,step),tmax=max(191,172+maximum),cref=169,smax=14,low=max(151,134+maximum),smin=5)
        finally:os.chdir(old)
def extract(pack,f):
    raw,gone,tag,gen=pack
    grid=[x for x in raw if x[0]==f]
    reps=[x for x in gen if x[0]==f]
    key={x:i for i,x in enumerate(reps)}
    cols=[]
    for x in grid:
        if x in key:cols.append(1<<key[x]);continue
        u=0
        for y,v in gone[x].items():
            if y[1]==x[1]:
                assert v==1 and y in key
                u^=1<<key[y]
        cols.append(u)
    return grid,reps,cols
def bx(a,v):
    x=0
    for j,y in enumerate(a):
        if v>>j&1:x^=y
    return x
def vec(rows,b):
    E={}
    for i,r in enumerate(rows):
        v=b>>i&1
        while r:
            p=r.bit_length()-1
            if p in E:r^=E[p][0];v^=E[p][1]
            else:E[p]=r,v;break
        else:assert not v
    w=0
    for p,(r,v) in sorted(E.items()):
        if (w&r).bit_count()%2!=v:w^=1<<p
    assert all((w&r).bit_count()%2==(b>>i&1) for i,r in enumerate(rows))
    return w
def rank(xs):
    E={}
    for r in xs:
        while r:
            p=r.bit_length()-1
            if p in E:r^=E[p]
            else:E[p]=r;break
    return len(E)
def labels(rep,tag):
    return [(tag[u][0],1<<tag[u][2],tag[u][3]) for u in rep]
def transpose(V,n):
    return [sum((x>>i&1)<<j for j,x in enumerate(V)) for i in range(n)]
def cochain(P,Q,f):
    # This is the cellular chain map P -> Q; map matching cells to
    # themselves and all absent cells to zero. Transpose at the end.
    A,X,a=extract(P,f);B,Y,b=extract(Q,f)
    dict_B={Q[2][y]:j for j,y in enumerate(B)}
    tags_Q={t for y,t in Q[2].items()}
    qraw={Q[2][y]:y for y in B}
    def scal(pack,x):return {pack[2][y] for y,v in pack[0][x].items() if v&1}
    for x in A:
        y=qraw.get(P[2][x])
        lhs=scal(P,x)&tags_Q
        rhs=scal(Q,y) if y is not None else set()
        assert lhs==rhs,(P[2][x],lhs,rhs)
    C=[b[dict_B[P[2][x]]] if P[2][x] in dict_B else 0 for x in A]
    Arows=transpose(a,len(X));R=sorted({y for x in A for y in P[0][x]})
    dist=[sum((P[0][x].get(y,0)&1)<<i for i,x in enumerate(A)) for y in R]
    cols=[bx(C,vec(Arows+dist,1<<i)) for i in range(len(X))]
    for row,ans in zip(transpose(C,len(Y)),transpose(cols,len(Y)),strict=True):
        z=row^bx(Arows,ans)
        assert rank(dist+[z])==rank(dist)
    return labels(X,P[2]),labels(Y,Q[2]),transpose(cols,len(Y))




from json import dumps
D=Path(__file__).resolve().parent
a=build("RP24",1,24); b=build("RP25",1,25); q=build("RP25-over-RP23",1,25,24)
out={}
for f in (11,13):
    short,long,r=cochain(a,b,f)
    same,relative,p=cochain(b,q,f)
    assert same==long
    target=(171,1,2) if f==11 else (192,16,24)
    assert r[long.index(target)]==1<<short.index(target)
    rel=[x for x,v in zip(relative,p,strict=True) if v==(1<<long.index(target))]
    out[f]={'rp24':short,'rp25':long,'rp25_over_rp23':relative,'restriction':r,'quotient_pullback':p}
    print('f',f,'ranks',rank(r),rank(p),'dim',tuple(map(len,(short,long,relative))),'exact quotient representatives',rel)
    print('restriction kernel',[(x,r[i]) for i,x in enumerate(long) if not r[i]])
    if f==13:
        assert rel
        for j,x in enumerate(relative):
            if p[j]>>long.index(target)&1: print('detector antecedent', x, [y for i,y in enumerate(long) if p[j]>>i&1])
(D/'projective-rp24-rp25-top-restriction.json').write_text(dumps(out,indent=1)+'\n')
