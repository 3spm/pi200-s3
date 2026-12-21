"""The extra obstruction on Z13[1]. Standard Python 3.11+. See delta.md."""
from pathlib import Path
from functools import cache
from collections import defaultdict
import sys, contextlib, io, hashlib
from delta_milnor import Algebra

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
HERE = Path(__file__).resolve().parent
BASE = next(p for d in (HERE,*HERE.parents) for p in (d,d/'source')
            if (p/'batch_20261215/transfer/plane16check.py').exists())
sys.path.insert(0,str(BASE/'batch_20261215/transfer'))
from plane16check import setup, data, V, compose, fixed, units, bits

def raw():
    """Rebuild each used relation. Entry convention agrees with hsigma/early.py."""
    file = BASE/'bockstein_20261214/left/full21.res'
    assert hashlib.sha256(file.read_bytes()).hexdigest() == 'c7ce21502af83485a1acb22c830100cb482dc87b7024e66a0f31c0c75bfd33e5'
    up, dx, gens = defaultdict(dict), {}, []
    with file.open() as f:
        assert list(map(int,next(f).split())) == [0,46,3,204,13670]
        for line in f:
            n,s,i,k,*rest = map(int,line.split())
            x = n,s,i
            dx[x] = {gens[j]:v for j,v in zip(rest[::2],rest[1::2],strict=True)}
            assert len(dx[x]) == k
            for z,v in dx[x].items():
                assert z[1]+1 == s and z[0] <= n
                up[z][x] = v
            gens.append(x)
    assert len(gens) == 13670
    A = Algebra(18)
    A.test()
    assert A.base[2] == [2] and A.base[3] == [3,64]
    assert (A.mul(1,2)&3).bit_count()%2 == 1
    assert (A.mul(2,1)&3).bit_count()%2 == 0
    def degree(x,z):
        return x[0]+1-z[0]
    @cache
    def pair(x,z):
        paths = [(a,b) for y in dx[x].keys() & up[z].keys()
                for a in A.vec(dx[x][y],degree(x,y))
                for b in A.vec(up[z][y],degree(y,z))]
        return A.secprod(paths,degree(x,z)+1)
    def eq(x,z,h):
        d = degree(x,z)+1
        assert x[1]==z[1]+3 and 1<=d<=16 and x[0]<204 and z[0]>156
        assert 0<=h<len(A.base[d])
        terms = set()
        rhs = 0
        for y,v in dx[x].items():
            e = degree(y,z)
            if e<0:
                continue
            for a in A.vec(v,d-e):
                rhs ^= A.obstruction(a,pair(y,z))
                for j,b in enumerate(A.base[e]):
                    if A.mul(a,b)>>h&1:
                        terms.symmetric_difference_update([(y,z,j)])
        for y,v in up[z].items():
            e = degree(x,y)
            if e<0:
                continue
            for a in A.vec(v,d-e):
                for j,b in enumerate(A.base[e]):
                    if A.mul(b,a)>>h&1:
                        terms.symmetric_difference_update([(x,y,j)])
        if rhs>>h&1:
            terms.add(None)
        return terms
    source = (201,13,0)
    bottom, top = (202,15,0), (203,15,0)
    goals = {'Ebottom':{(bottom,source,0)},
             'Etop':{(top,source,j) for j in (0,1)}}
    for dst in (bottom,top):
        assert not (dx[dst].keys() & up[source].keys())
    counts = {}
    for line in (HERE/'delta20.raw').read_text().splitlines():
        if line.startswith('E'):
            key,b = line.split()
            assert b=='0' and key in goals and key not in counts
            counts[key] = 0
        else:
            a,s,i,n,t,j,h = map(int,line.split())
            goals[key].symmetric_difference_update(eq((a,s,i),(n,t,j),h))
            counts[key] += 1
    assert counts == {'Ebottom':108,'Etop':616} and not any(goals.values())
    print('PASS hidden E zeros at both coordinates, 108 and 616 equations')

def matrix():
    with contextlib.redirect_stdout(io.StringIO()):
        t = setup()
    P = t.P
    op = 0,1,2,1,((0,1,1),(0,0,3))
    def ext(n,s):
        return compose(P.raw(1,n+2,s+1)[0],P.map(op,n,s))
    # Literal primary vanishing, even before passage to the Moore quotient.
    assert P.Q(201,13,2)[0] == P.Q(201,13,3,3)[0] == 0
    assert ext(201,13)[0] == 0
    assert ext(201,14) == [0,0,0,4096,8192,0,0]
    assert not any(x&1 for x in P.Q(203,14,1)) and not any(x&16 for x in P.Q(202,16,1))
    assert P.dim[203,15] == 7
    assert ext(200,16) == [256,16,32,0]
    src = P.raw(1,203,15)[0]
    dst = P.raw(1,202,17)[0]
    D = compose(dst,fixed(t.m[1,203,15]))
    assert [(x,y) for x,y in zip(src,D,strict=True) if y&16] == [(1,16),(128,16)]
    assert not any(x&129 for x in ext(201,14))
    assert 16 in dst
    assert fixed(t.m[0,201,13]) == [0]*6
    third,B = data(t,V(t),0,201,13)
    assert B == [4] and third == {v:({2389:2} if v==1 else {}) for v in units(6)}
    print('PASS E takes X16[2] to 16, X16[4] to 32, d2 reads top 1 and bottom 1')
    print('Consequently p2389 = delta = 0 under the finite-source hypotheses')

if __name__=='__main__':
    raw()
    matrix()
