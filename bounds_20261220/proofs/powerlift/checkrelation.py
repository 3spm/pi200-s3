import io,contextlib,sys
from pathlib import Path
root=Path(__file__).resolve().parents[2]/'source'
sys.path.insert(0,str(root/'batch_20261215/transfer'))
from plane16check import setup,fixed,chart,chart_value
with contextlib.redirect_stdout(io.StringIO()):t=setup()
P=t.P
def bits(q):
 while q:
    k=q&-q;yield k.bit_length()-1;q^=k
def d2(n,s):return fixed(t.m[0,n,s])
for n,s in [(197,14),(196,14),(198,13),(199,12),(200,13),(200,14)]:
 r=chart[f'{n},{s}']
 print(n,s,r['source_cycles'],r['target_B2_is_exact'], r['quotient_tests'])
 print([(h,[list(bits(t.tx.reduce(chart_value(r,x,h))))for x in r['source_cycles']])for h in r['quotient_tests']])

assert __debug__
for key,h,want in [('197,14',16,[1,1,0,0,0]),('199,12',64,[1<<2177,0])]:
 r=chart[key]
 assert r['target_B2_is_exact'] and h in r['quotient_tests']
 assert r['source_cycles']==[1<<i for i in range(len(want))]
 assert [t.tx.reduce(chart_value(r,x,h))for x in r['source_cycles']]==want
print('PASS the two conditional tests for the degree-198 input')
