"""Independent row elimination for the two unknown coefficients at filtration 15."""
from pathlib import Path
import sys,io,contextlib
if not __debug__:raise RuntimeError("Enable assertions")
src=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'source'
sys.path.insert(0,str(src/'batch_20261215/transfer'))
import plane16check as u
with contextlib.redirect_stdout(io.StringIO()):
    t=u.setup()
P=t.P
def xor(seq):
 z=0
 for x in seq:z^=x
 return z
def ev(cols,x):return xor(v for j,v in enumerate(cols)if x>>j&1)
def parity(x,y):return (x&y).bit_count()&1
def check2(k,n,s):
 a=P.raw(k,n,s)[0]
 b=P.raw(k,n-1,s+2)[0]
 return {x:ev(b,v)for x,v in zip(a,u.fixed(t.m[k,n,s]),strict=True)}
# Recover a third differential coordinate from its defining linear equations.
# This reduces a single test backwards. It never solves or assigns a free bit.
def test(k,n,s,x,mask):
 key=k,n,s;dst=k,n-1,s+3
 Z=t.source(*key);B=t.target(*dst)
 raw=P.raw(*key)[0];out=P.raw(*dst)[0]
 assert not any(parity(ev(out,a),mask) for a in B.boundaries)
 a=P.project(*key,x)
 assert ev(raw,a)==x
 i=Z.project(a)
 assert ev(Z.reps,i)==a
 j=sum(parity(ev(out,a),mask)<<r for r,a in enumerate(B.reps))
 return t.eq(key,i,j)
def reduce_row(*rows):
 left=set();right=0
 for row in rows:left.symmetric_difference_update(row)
 while left:
    u0=max(left);left.remove(u0)
    assert u0 in t.piv,('free variable in relation',u0)
    deps,b=t.piv[u0]
    assert all(i<u0 for i in deps)
    right^=b;left.symmetric_difference_update(deps)
 return t.tx.reduce(right)
assert not any(check2(1,201,13).values())
assert not any(check2(0,201,13).values())
assert set(check2(1,201,14).values())=={0,4}
assert P.Q(200,13,1)==[0]*6 and P.Q(200,14,1)==[256,0,256,0,0,0,256]
assert list(check2(0,200,14).values())==P.Q(200,14,1)
assert P.dim[201,13]==6 and P.dim[200,16]==4
assert 4096 in P.raw(1,200,16)[0]
assert P.map(dict(u.c.mixedops())['p1'],200,16)[P.raw(1,200,16)[0].index(4096)]==256
p=[test(0,185,12,x,8)for x in [1,2]]
for row,a in zip(p,[1155,1158],strict=True):assert reduce_row(row)==(1<<a)
e=test(0,199,12,1,130)
assert reduce_row(e)==((1<<2075)^(1<<2178))
for i in range(12):
 if i==6:continue
 rows=[test(1,201,13,1<<i,4096)]
 if i==7:rows.extend([p[1],e])
 if i==9:rows.append(p[0])
 if i==11:rows.append(e)
 assert reduce_row(*rows)==0
print('PASS direct elimination on all 11 columns before using the degree-198 relation')
# Cross-check all inputs by the original forward-coordinate reconstruction.
t.tx.add(1<<1156)
t.tx.add(1<<2389)
t.tx.add((1<<2075)^(1<<2178))
cols,B=u.data(t,u.V(t),1,201,13)
assert B==[4] and set(cols)==set(u.units(12))
assert all(not(v&~4104)for x,col in cols.items()if x!=64 for v in col.values())
symbol=[xor((1<<j) for j,v in cols[1<<i].items()if v&4096)for i in range(12)]
for x in range(4096):
 if x&64:continue
 assert ev(symbol,x)==((int(bool(x&128))<<1158)^(int(bool(x&512))<<1155))
print('PASS all 2,048 allowed Moore inputs, with both unknown coefficients left symbolic')
