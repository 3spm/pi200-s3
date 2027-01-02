"""Two Moore ranks, one relative doubling calculation and joint projections."""
from pathlib import Path
from collections import defaultdict
import sys
sys.path.insert(0,str(Path.cwd() / 'math/75-h'))
from w import possibilities
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

def signed():
    import eta36
    with TemporaryDirectory() as td:
        old=eta36.here
        try:
            eta36.here=Path(td)
            (eta36.here/'eta36.hpp').write_bytes(Path(__file__).with_suffix('.hpp').read_bytes())
            eta36.chart()
        finally:
            eta36.here=old

def check():
    rows=list(possibilities(details=True))
    assert len(rows)==105
    seen=set()
    vals=defaultdict(set)
    for (a,b), (_,_,t35,_), h,s,A30,A32,state,u,v,w in rows:
        eps=A32-w
        q=int(state[-1]=='I')
        C=A30+A32-u
        assert u==int(state[0]=='S')
        L=C-eps
        assert L in (0,1)
        r=2-t35
        for k in (0,1):
            if not eps<=k<=q or k>C or C-k<1-s or C-k>1: continue
            delta=C-k
            d=33-a-b-k
            assert d-r==1-s+delta and 0<=d-r<=2
            assert h==3-(d+r)//2 and d>=r
            assert d-r!=2 or L==1
            assert not (d==4 and r<2)
            assert (d==4)==(h==0)
            seen.add((a,b,state,A30,A32,u,v,w))
            vals[d,r].add((a,b))
    assert len(seen)==len(rows)
    assert len(set.union(*vals.values()))==20
    def num(f):
        return len(set().union(*(v for (d,r),v in vals.items() if f(d,r))))
    counts=[[len(vals.get((d,r),())) for d in range(5)] for r in range(3)]
    by_r=[num(lambda d,r:r==i) for i in range(3)]
    by_d=[num(lambda d,r:d==i) for i in range(5)]
    assert counts==[[2,2,2,0,0],[0,5,5,5,0],[0,0,7,7,7]]
    assert by_r==[6,11,15] and by_d==[2,5,7,7,7]
    assert [num(lambda d,r:d-r==i) for i in range(3)]==[12,12,12]
    assert num(lambda d,r:d<4)==16 and num(lambda d,r:r<2)==13
    print('r / d',*range(5),'any')
    for i,row in enumerate(counts):
        print(i,*row,by_r[i])
    print('any',*by_d)
    print('PASS 105 witnesses, 20 pairs')

if __name__=='__main__':
    assert sys.argv[1:] in ([],['--count-only'])
    check()
    if not sys.argv[1:]:
        signed()
