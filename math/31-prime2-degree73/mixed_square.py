"""A consistency witness for fixed-middle third-page squares in the stated chart."""
import sys
from pathlib import Path
root=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(root/'bounds_20261220/proofs'))
from chartcalc import *
def add(out,p,v):
    v^=out.get(p,0)
    if v:out[p]=v
    else:out.pop(p,None)
def pair(p,q):return (min(p,q),max(p,q))if p!=q else (0,p)
def polys():
    for k,n,s in sorted(t.alloc):
        here=(k,n,s);there=(k,n-1,s+3)
        if there not in t.alloc:continue
        lo,hi=t.spaces(*there)[1]
        if rank(lo)!=rank(hi):continue
        X,F,B=third(n,s,k)
        Y,G,C=third(n-1,s+3,k)
        if not X or not Y:continue
        assert rank(Y+B)==len(Y)
        W=u.Solver(Y)
        tests=u.annihilator(Y,max((v.bit_length()for v in raw(n-1,s+3,k)),default=0))
        pars=sorted({p for col in F for p in col})
        # Keep every combination whose entire affine image lies in the common cycles.
        def obstruction(col):
            return sum(parity(col.get(p,0),r)<<(i*len(tests)+j)
                for i,p in enumerate(pars) for j,r in enumerate(tests))
        good=u.kernel([obstruction(col) for col in F])
        for x in good:
            f={};g={}
            for i in u.bits(x):
                for p,y in F[i].items():add(f,p,y)
            for p,y in f.items():
                for i in u.bits(W.coordinates(y)):
                    for q,z in G[i].items():add(g,pair(p,q),z)
            for test in u.annihilator(C,max((v.bit_length()for v in raw(n-2,s+6,k)),default=0)):
                poly={j for j,v in g.items() if parity(test,v)}
                if poly:yield (here,app(X,x),test),poly
def main():
    Z=list(polys())
    print('equations',len(Z))
    witness={0,275,276,277,278,305,306,438,439,455,471,472,645,646,737,880,881,1012,1055,2330,6583,7470,9474,9546,9642,11088,11090,11128}
    assert t.tx.reduce((1<<1011)^(1<<1012))==((1<<1011)^(1<<1012))
    assert t.tx.reduce(1<<2330)==1<<2330
    assert (1011 in witness)!=(1012 in witness) and 2330 in witness
    assert len(Z)==1884
    for where,poly in Z:
        assert sum(a in witness and b in witness for a,b in poly)%2==0,where
    print('The stated family of square equations admits p1011+p1012=p2330=1.')
if __name__=='__main__':main()
