"""Recheck low stable chart inputs to the A_nu order argument."""
from pathlib import Path
import sys,json
project=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(project/'work'/'lower'))
import stable as S
r={k:S.names(k) for k in [3,7,10,14,24,31]}
assert min(f for i,f,n in r[24])==5
assert not any(S.loc[24,f]for f in range(5))
assert not any(S.loc[28,f]for f in range(6))
assert {n for i,f,n in r[14]}=={'d_0','h_3^2'}
ladder=[i for i,f,n in r[31] if f>=6]
assert ladder==[186,195,209,220,231,238]
assert [S.place(i) for i in ladder]==[(31,f)for f in range(11,17)]
for x,y in zip(ladder,ladder[1:]):
 assert {'l':1,'p':[y]} in S.obj['prods'][str(x)]
assert all(S.place(i)[0]!=31 or S.place(i)[1]<6 or i in ladder or S.b[i]['d'] is not None for i in range(len(S.b)))
print(json.dumps({'low_stem_chart':r,'h0_arrows':list(zip(ladder,ladder[1:])), 'Ext_sphere_24_below_5':0,'Ext_sphere_28_below_6':0},indent=1))
