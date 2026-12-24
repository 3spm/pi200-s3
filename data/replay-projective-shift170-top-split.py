"""Replay the shifted stunted CP attachment and degree-201 coefficient test."""
from functools import cache
from pathlib import Path
import hashlib, struct, sys, io, zipfile
if not __debug__:
    raise RuntimeError("Enable assertions")
base=Path(sys.argv[1]) if len(sys.argv)>1 else Path('bounds_20261220/proofs/degrees').resolve().parents[1]/'source/work/wide'
archive=zipfile.ZipFile(base) if base.is_file() else None
@cache
def count(t,b):
    if not t:return 1
    return sum(count(t-a,a//2)for a in range(min(t,b),(t+1)//2-1,-1))
@cache
def words(t,b):
    if not t:return ((),)
    return tuple((a,)+w for a in range(min(t,b),(t+1)//2-1,-1)
                 for w in words(t-a,a//2))
G={}
for f in range(1,14):
    p=base/f'dg{f}.bin'
    g=archive.read(p.name) if archive else p.read_bytes()
    print(p.name,hashlib.sha256(g).hexdigest())
    G[f]=[]
    with io.BytesIO(g) as stream:
        while h:=stream.read(16):
            s,t,k,z=struct.unpack('<IIII',h)
            assert (s,k)==(f,len(G[f]))
            G[f].append((t-f,int.from_bytes(stream.read(8*z),'little')))
@cache
def cells(n,s):
    return tuple(j for j,(m,_)in enumerate(G[s]) if m==n)
def vanish(n,s):
    return all(not cells(n,f)for f in range(1,s+1))
def hop(n,s,k):
    # The singleton (k) leads the block, k a power of two.
    m=n+k-1
    cap=(m+s+1)//2
    assert not k&(k-1) and k<=cap
    return tuple(sum(((G[s+1][q][1]>>sum(count(m+1-l,cap)
                     for l,_ in G[s][:j]))&1)<<a
                 for a,q in enumerate(cells(m,s+1)))for j in cells(n,s))
for n,s,k,want in [(62,7,8,(1,)),(69,8,64,(1,)),(132,9,8,(1,)),
                     (139,10,32,(1,2,0))]:
    assert hop(n,s,k)==want
    assert vanish(n+k,s-1)   # no higher-page incoming sources
    if k>=32:assert vanish(n+1,s-1)
    print(n,s,k,want)
assert vanish(62,6) and vanish(63,7) and vanish(70,8)
assert vanish(201,10)
assert [len(cells(n,11))for n in (170,171)]==[2,1]
assert vanish(170,10) and vanish(171,10)
def evaluation(w,r,stride):
    # Degree-r monomial, with each projective generator in degree stride.
    for a in reversed(w):
        if a%stride or (a//stride)&~(r//stride):return 0
        r+=a
    return 1
def reduce(v,p):
    for b,u in sorted(p.items(),reverse=True):
        if v>>b&1:v^=u
    return v
def check(base, z, first):
    top=base+32
    # The cells of the suspended projective space are 169+z,...,201.
    basis=[(n,1<<j)for n in range(base+first,top,z)
           for j in range(len(cells(n,11)))]
    pivot={}
    raw=[];res=[]
    for m in range(base+first+z-1,top,z):
        cap=(m+12)//2
        for q in cells(m,12):
            v=0
            for i,(n,x)in enumerate(basis):
                if n>m:break
                k=cells(n,11)[x.bit_length()-1]
                h=sum(count(m+1-l,cap)for l,_ in G[11][:k])
                block=G[12][q][1]>>h
                a=sum(evaluation(w,n-base,z)for j,w in enumerate(words(m+1-n,cap))
                      if block>>j&1)
                v|=(a&1)<<i
            w=reduce(v,pivot)
            if m==top-1:
                raw.append([key for i,key in enumerate(basis)if v>>i&1])
                res.append([key for i,key in enumerate(basis)if w>>i&1])
            elif w:
                pivot[w.bit_length()-1]=w


    assert basis==[(196,1),(200,1)]
    assert res==[[],[(196,1)]]
    assert not pivot, pivot
    return res
assert check(170,2,26)==[[],[(196,1)]]
assert vanish(202,10)
from fractions import Fraction as Q
from math import comb
k=13
top=k*Q(1,6)+comb(k,2)*Q(1,4)
assert top==Q(65,3) and top.denominator%2
assert [r for r in range(8)if Q(r,12).denominator%2]==[0,4]
sys.path.insert(0,str(Path("bounds_20261220/proofs").resolve()))
import chartcalc as C
assert C.raw(196,11)==[1] and C.eta(196,11)==[0]
assert C.third(201,12)==([2],[{2384:40,2388:256}],[])
assert C.rank([40,256])==2
print("PASS: top splits at two; attaching functional is the 196 symbol; actual extension forces both third coefficients zero.")
