"""Check uniform matrices of the two filtration-20 estimates."""
from blocks import *
with contextlib.redirect_stdout(io.StringIO()):
    commute('../../bockstein_20261214/left/r16.txt.c.gz')
    # Use no incoming boundary constraints on the new rightmost source column.
    for k in (0,1,2,4,8):
        for s in range(13,30):
            t.m[k,205,s-2]=[[0]*P.dim2(k,204,s)]
            a=t.source(k,204,s)
            b=t.target(k,203,s+3)
            t.alloc[k,204,s]=(t.num,len(a),len(b));t.num+=len(a)*len(b)
    t.match();t.commute()
    vals=V(t)
def data(k,n,s):
    key=k,n,s
    (z,h),(l,b)=t.spaces(*key)
    assert rank(z)==rank(h)
    raw=P.raw(*key)[0]
    D=compose(P.raw(k,n-1,s+3)[0],t.target(k,n-1,s+3).boundaries)
    cols={x:{a:apply(P.raw(k,n-1,s+3)[0],v)for a,v in c.items()}
           for x,c in zip(compose(raw,z),columns(t,vals,key),strict=True)}
    return cols,D,compose(raw,b)
def shift(k,n,s,x):
    cols,D,B=data(k,n,s)
    xx=Solver(list(cols)).coordinates(x)
    vv=defaultdict(int)
    for i in bits(xx):
        for a,b in list(cols.values())[i].items():vv[a]^=b
    return {a:b for a,b in vv.items() if b}
def upper(k,n,s):
    cols,D,B=data(k,n,s)
    return basis(D+[v for d in cols.values()for v in d.values()])
def pr(n,s,d):return P.Q(n,s,d)
def projected(k,n,s):
    return basis([v>>P.dim[n,s] for v in data(k,n,s)[0]])
def inside(xs,ys):return rank(xs+ys)==rank(ys)
def C(n,s):
    return P.map((1,0,1,1,((0,0,1),(1,0,2))),n,s)
A,D,B=data(1,201,17)
assert not D and set(x for x in A if A[x])=={2,8,144}
assert set(A[8].values())<={2,8,16} and set(A[144].values())=={64}
assert A[2]==shift(0,201,17,2)
assert not any(pr(200,19,1)) and not any(pr(200,20,1))
assert C(201,17)[P.raw(1,201,17)[0].index(8)]==8
assert C(200,21)==[0,16,0,0,0,16,8,16,0,0,0]
assert not upper(0,203,19)
assert pr(199,21,4)==[4,0,0,0,0] and pr(200,17,4)==[8,0,0,0,0,0,0]
assert not shift(0,196,17,1) and pr(196,17,8)[0]==8 and not any(pr(195,21,8))
assert inside(upper(0,202,19),[4,10,16])
assert not shift(2,204,18,48) and 48>>P.dim[204,18]==24
assert inside(projected(2,203,22),[4,10,16])
assert not shift(0,195,17,4) and pr(195,17,8)[2]==16 and inside(pr(194,21,8),[16])
assert pr(200,20,2)==[0,0,2,0]
A,D,B=data(1,201,16)
assert set(x for x in A if A[x])<={1,32} and D==[4]
assert A[1]==shift(0,201,16,1) and set(A[32].values())<={256}
assert C(201,16)==[8,0,16,32,0,0,0,0,0]
assert t.spaces(0,202,17)[1][0]==[16,32]
assert not upper(0,202,18)
print('Verified V16 and V17, coextension, Ceta, sigma, nu',t.num,len(t.piv))
