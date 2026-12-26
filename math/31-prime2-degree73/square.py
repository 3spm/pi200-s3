"""python3 -B square.py ARCHIVE. Read just the local d3 columns."""
import json,sys
from pathlib import Path
if not __debug__: raise RuntimeError('Enable assertions')
root=Path(sys.argv[1]).resolve()
r=json.loads((root/'bockstein_20261214/inputs/work/sub60/operations/d3_joint_solution.json').read_bytes())['rows']
def row(n,s):
    z=r[f'{n},{s}']
    assert z['source_D2_fixed'] and z['source_cycles_exact'] and z['target_B2_is_exact']
    return z
def columns(z):
    return [[int(v,16)for v in col]for col in z['columns_hex']]
a,b,c=map(lambda t:row(*t),[(184,10),(183,13),(182,16)])
assert a['source_cycles']==[1] and not a['target_B2_upper']
assert a['quotient_tests']==[1,2,4]
assert columns(a)==[[0,1<<1089,1<<1090]]
assert b['source_cycles']==[1,2,4] and b['target_B2_upper']==[63,16]
tests=b['quotient_tests']
assert tests==[3,5,9,33,64]
def test(v):return [(v&t).bit_count()%2 for t in tests]
assert {v for v in range(1<<7) if not any(test(v))}=={0,16,63,47}
assert test(1)==[1,1,1,1,0] and test(32)==[0,0,0,1,0]
for j,col in enumerate(columns(b)):
    t=1011+3*j
    assert col==[3<<t]*3+[5<<t,0]
assert c['source_cycles']==[1,2,12,16,32,64] and c['source_B2_lower']==[63,16]
assert not c['target_B2_upper'] and c['quotient_tests']==[1,2,4,8,16]
z=columns(c)
assert z[0]==[0]*4+[1<<973]
assert z[4]==[0]*4+[(1<<973)^(1<<975)^(1<<976)]
print('The square of column j has only coordinate 16, given by')
print('a*p973 + (a+b)*(p973+p975+p976), a=p_t+p_(t+1), b=p_t+p_(t+2), t=1011+3j.')
sys.path.insert(0,str(root/'bounds_20261220/proofs'))
import chartcalc as h
assert [h.t.tx.reduce(1<<t)for t in [973,975,976]]==[0,0,0]
assert h.D(183,13,1)=={1011:1,1012:1}
assert not h.D(183,13,2) and not h.D(183,13,4)
assert not h.D(182,16,1) and not h.D(182,16,32)
print('The three outgoing squares and the incoming square vanish independently of p1011+p1012.')
