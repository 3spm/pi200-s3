"""Compute the new relations in the original unspecialized chart.
Usage: python3 -B third.py PATH_TO_bounds_20261220
"""
import sys
from pathlib import Path
from functools import cache
from collections import defaultdict
root=Path(sys.argv[1]).resolve()
sys.argv=[sys.argv[0],str(root/'source')]
sys.path[:0]=[str(root/'proofs'),str(root/'source/work/secondary')]
from chartcalc import *
if not __debug__:raise ValueError('Enable assertions.')
from coaction import coaction
psi=coaction({0,1,2,3,5,6,7,9},{(0,1),(0,2),(2,3),(3,5),(1,5),(2,6),(3,7),(6,7),(7,9)})
V=coaction({0,2,4,6,8},{(0,4),(2,4),(2,6),(6,8)})
W=coaction({0,2,6,11,12,14},{(0,2),(2,6),(6,14),(11,12),(12,14)})
print('psi',psi,'V',V,'W',W)
def act(M,n,s,x,targets):
    return {j:xor(app(Q(n+i,s,j-i,v),x[i])for (i,h),v in M.items()if h==j and i in x) for j in targets}
assert act(psi,187,16,{0:36},[1,3,5,7,9])=={1:0,3:4,5:3,7:24,9:8}
def pack(x):return sum(v<<(20*i)for i,v in x.items())
bdry=[]
for i in [0,2,4,6,8]:
    for v in raw(187+i,18):
        bdry.append(pack(act(V,187,18,{i:v},[0,2,4,6,8])))
def reduced(x):
    z=pack(x)
    return min(z^v for v in span(bdry))
# The comparisons take place in V with bottom stem 186 and filtration 19.
a=pack({8:1})
assert reduced({8:1})!=0
for v in [218,262]:
    assert reduced({8:1})==reduced({j-1:r for j,r in act(psi,186,18,{6:v},[1,3,5,7,9]).items()})
assert reduced({4:10})==reduced({8:1})
assert d2(191,17,1)=={}
assert d2(191,17,2)=={0:10}
assert 218^262==476 and 476^348==128
print('V forces t=1, hence T(36,8) -> 128')
ops.update(G=(2,8,11,1,((0,0,16),(1,0,256),(0,1,1),(1,1,4))),
           L=(0,8,1,1,((0,0,1),)),M=(1,8,1,1,((0,0,1),(1,0,2))))
assert {(i,j):v for (i,j),v in W.items()if i in (0,2,11,12)and j in (6,14)}=={
    (0,6):4,(0,14):256,(2,6):1,(2,14):16,(11,14):2,(12,14):1}
for v,w,j,u in [(36,8,97,0),(32,48,96,1)]:
    assert act(W,187,16,{0:v,2:w,12:j},[2,6,14])=={2:0,6:0,14:0}
    if u:assert act(W,187,16,{12:j},[14])=={14:96}
def read(name,n,x):
    k=ops[name][0]
    assert not d2(n,16,x,k)
    for y in raw(n,17,k):
        assert all(op(n-1,19,name,v)==0 for v in d2(n,17,y,k).values())
    assert all(op(n-1,19,name,v)==0 for v in B(n,16,k))
    return op(n,16,name,x),{i for i,v in D(n,16,x,k).items()if parity(6,op(n-1,19,name,v))}
for x,y,g,h,d,z in [(36872,97,'L',112,128,{1316,1322,2225,2226,2229}),
                     (32816,96,'M',96,286,{2332})]:
    i,b=read('G',189,x);j,a=read(g,199,y)
    assert i==j==h and a^b==z
    # Bottom representative d. For these d the right primary sigma annihilates d.
    assert not app(Q(192,18,8),d)
    assert P.dim[200,18]==5 and P.dim[199,20]==3
    assert all(not parity(6,t)for t in Q(192,19,8))
    for e in raw(200,18,8):
        if e<32:assert not any(parity(6,u)for u in d2(200,18,e,8).values())
    target={p for p,u in d2(200,18,d<<5,8).items()if parity(6,u)}
    assert target==({420}if d==286 else set())
    print('Constraint',sorted(z),'=',sorted(target))
assert equal3(198,19)=={2:{0:2}} and not B(198,19)
assert not B(199,16) and D(199,16,97)[2225]==2
assert {i for i,q in D(199,16,97).items()if q&2}=={2225}
print('The square of the third differential forces p2225 = 0')
# Dual mixed comparison. Sq8, Sq4, Sq2 run from the bottom in this order.
Wdual=coaction({0,8,12,14},{(0,8),(8,12),(12,14)})
assert Wdual[0,12]==17 and Wdual[0,14]==277 and Wdual[8,12]==1 and Wdual[8,14]==5
ops['Gdual']=(8,2,5,1,((0,0,5),(1,0,277),(0,1,1),(1,1,17)))
assert d2(193,19,32,8)=={420:1}
assert op(193,19,'Gdual',32)==0
v=op(192,21,'Gdual',1)
assert v!=0
print('The dual comparison maps the q420 coefficient to',v,'and forces q420=p2332=0.')
