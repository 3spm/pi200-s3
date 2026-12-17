"""Reproduce the low stable Adams inputs for the two right actions."""
from pathlib import Path
import sys,json
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'work'/'lower'))
import stable as S
r={k:S.names(k) for k in (4,6,7,8,10,11,12,14,15,20,27)}
q={n:[S.loc[n,f] for f in range(s)] for n,s in ((7,2),(14,3))}
assert q=={7:[[],[13]],14:[[],[],[32]]}
assert r[4]==r[12]==[]
assert r[6]==[(14,2,'h_2^2')]
assert r[7][0]==(13,1,'h_3')
assert r[8]==[(18,2,'h_1 h_3'),(21,3,'c_0')]
assert r[10]==[(34,6,'h_1 Ph_1')]
assert (43,7,'h_0^2 Ph_2') in r[11]
assert r[14]==[(32,2,'h_3^2'),(42,4,'d_0')]
assert r[15][:3]==[(45,4,'h_0^3 h_4'),(50,5,'h_1 d_0'),(51,5,'h_0^4 h_4')]
assert r[27]==[(169,13,'P^3h_2'),(177,14,'h_0 P^3h_2'),(188,15,'h_0^2 P^3h_2')]
arrows=[(34,43),(42,50),(45,51),(169,177),(177,188)]
for i,k in arrows:
 assert {'l':1,'p':[k]} in S.obj['prods'][str(i)]
 assert S.place(k)[1]==S.place(i)[1]+1
assert (3**14-1)%16==8
print(json.dumps({'low_Adams_E_infty':r,'truncated_Adams_E2':q,'h0_or_h1':arrows,'v2_3^14_minus_1':3},indent=1))
