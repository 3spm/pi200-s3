"""Check the two Moore rows of the endomorphism and the rank dichotomy."""
from pathlib import Path
import sys
from itertools import product
sys.path.insert(0,str(Path.cwd()/'math/75-h'))
import b30cone as c
import h30B
from w import possibilities
if not __debug__:
    raise RuntimeError('Keep assertions enabled')

def primary():
    c.primary()
    short = [(193, 3, 3), (194, 0, 2), (197, 1, 1), (197, 2, 1), (197, 0, 1)]
    for i,(n,j,k) in enumerate(short):
        assert c.equation(n,29,j,200,0,1,k)=={(1,(199,30,i),(200,30,0),0)}
    print('PASS first row of T on Y30')
    dim,r=h30B.comparison(32)
    h30B.check(dim,r)
    assert dim[199,30]==5
    for i in range(5):
        # Sq^1 on the top and Sq^2 on the bottom.
        assert r[199,30,3000,i]^r[199,30,4000,i]==0
    print('PASS first row of the two lower blocks')
def binary():
    # Images invariant under (p,b,t) -> (b,0,0).
    seen=set()
    for x,y,z in product(range(8),repeat=3):
        L=frozenset({0,x,y,z,x^y,x^z,y^z,x^y^z})
        if all(((w>>1)&1) in L for w in L):
            seen.add(L)
    for L in seen:
        pbt=len(L).bit_length()-1
        b=int(any(i&2 for i in L))
        t=int(any(i&4 for i in L))
        pt=len({i&5 for i in L}).bit_length()-1
        independent=int(b and any((i&2)//2!=(i&4)//4 for i in L))
        assert pbt==pt+independent
        if b:
            assert 1 in L and pt==1+t
        assert (pbt>=2)==bool(b or pt==2)
        assert (pbt-t==2)==bool(independent)
    print('PASS invariant subspaces',len(seen))
    def project(f):
        return {row[0]for row in possibilities(details=True)if f(row)}
    def m(q):
        return q[4]+q[5]-q[7]+1-q[3]
    assert all(m(q)==31-sum(q[0])+q[2]-q[3] for q in possibilities(details=True))
    def sizes(f,choices):
        return [len(project(lambda q:f(q)==u)) for u in choices]
    assert sizes(m,range(4))==[9,9,9,5]
    assert sizes(lambda q:int(m(q)>=2),range(2))==[13,12]
    assert sizes(lambda q:1-q[3],range(2))==[16,12]
    print('PASS rank sizes 9/9/9/5, threshold 13/12, B independent 16/12')
if __name__=='__main__':
    binary()
    primary()
