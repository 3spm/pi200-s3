"""The obstruction to an order-two representative in degree 198."""
from pathlib import Path
import sys, runpy, contextlib, io
if not __debug__:raise RuntimeError("Run with assertions enabled.")
root=Path(sys.argv[1]).resolve()
here=Path(__file__).resolve().parent
folder=next(i for i in [here,here/'projective',here.parent/'middle/moore198']if(i/'left_moore.cc').is_file())
D=runpy.run_path(str(folder/'replay.py'))
J=D['left']
assert [J(199,12,1,k) for k in range(2)]==[0,0]
assert [J(198,15,1,k) for k in range(8)]==[0,256,0,0,0,0,0,256]
print('PASS left multiplication at the two ends of the third obstruction')
sys.path.insert(0,str(root/'batch_20261215/transfer'))
from plane16check import setup,fixed,chart,chart_value
with contextlib.redirect_stdout(io.StringIO()):t=setup()
P=t.P
def d2(n,s):return fixed(t.m[0,n,s])
assert d2(199,12)==[0,0] and not any(d2(199,13))
assert not any(d2(201,13))
assert d2(200,14)==P.Q(200,14,1)==[256,0,256,0,0,0,256]
r=chart['199,12']
assert r['target_B2_is_exact'] and r['source_cycles']==[1,2]
for h,j in [(2,2075),(128,2178)]:
    assert h in r['quotient_tests']
    assert t.tx.reduce(chart_value(r,1,h))==1<<j
    assert not t.tx.reduce(chart_value(r,2,h))
print('PASS the two coordinates are p2075 and p2178 on the first input')
assert not any(d2(198,13))
assert not any(P.Q(198,13,1)) and not any(P.Q(198,14,1))
assert P.dim[199,13]==5 and P.raw(1,199,13)[0]==[1,2,4,8,32,64,128]
assert P.raw(1,198,15)[0][7]==128
assert fixed(t.m[1,199,13])==[0,0,0,0,0,128,0]
assert all(D['dim'][199,s]==0 for s in range(12))
print('PASS the hidden double is 128 with no higher possible incoming source')
