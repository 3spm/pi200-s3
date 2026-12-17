"""Minimal V14 simultaneous column check. Use both 0 and 1."""
import sys
import jumpcones as jc
branch=int(sys.argv[1])
assert branch in (0,1)
cl=jc.c.closure
jc.c.closure=lambda M:cl(M,[64^branch])
from blocks import *
operations=[('lift',(1,0,14,1,((1,0,1),))),('dual',(0,1,15,1,((0,0,1),))),
            ('A',(1,1,15,1,((0,0,1),(1,1,1),(1,0,1))))]
t.commute(operations=lambda:iter(operations))
commute('../../bockstein_20261214/left/r16.txt.c.gz')
key=1,201,14
dst=1,200,17
src,mx=t.spaces(*key)[0]
assert rank(src)==rank(mx)
raw=P.raw(*dst)[0]
B=compose(raw,t.target(*dst).boundaries)
assert B==[10,1088]+[1024]*branch
cols={x:{b:apply(raw,v)for b,v in col.items()}for x,col in zip(compose(P.raw(*key)[0],src),columns(t,V(t),key),strict=True) if col}
assert set(cols)=={8,256,640,8320}
assert set(cols[8].values())<={4,64}
assert P.dim[201,14]==7
def part(x,mask):
    return {k:v&mask for k,v in cols[x].items() if v&mask}
for x in (256,640,8320):
    assert set(cols[x].values())<={34,4,64,768}
    assert part(x,34|768)==part(256,34|768)
print('PASS',branch,B,cols)
