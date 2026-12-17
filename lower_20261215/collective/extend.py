"""Small sphere chart checks for extend.md. Uses the data of work/lower/stable.py."""
from pathlib import Path
import hashlib,json,sys
R=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(R/'work'/'lower'))
import stable as S
def survivors(n):
    return [(i,s,S.name(i)) for s in range(74) for i in S.loc[n,s] if S.b[i]['l']==9000]
stems={n:survivors(n)for n in [1,2,3,5,12,14,20,28,31]}
assert [len(stems[n])for n in [1,2,3,5,12,14]]==[1,1,3,0,0,2]
assert stems[1][0][-1]=='h_1' and stems[2][0][-1]=='h_1^2'
assert {v for i,s,v in stems[14]}=={'h_3^2','d_0'}
assert not any(S.loc[28,s] for s in range(4))
assert stems[20][0][-1]=='g' and stems[20][0][1]==4
assert [(i,s)for i,s,v in stems[31]if s>=5]==[(131,5),(186,11),(195,12),(209,13),(220,14),(231,15),(238,16)]
assert S.name(131)=='n'
pairs=[(5,8),(8,10),(186,195),(195,209),(209,220),(220,231),(231,238)]
for i,j in pairs:
    assert S.place(j)==(S.place(i)[0],S.place(i)[1]+1)
    assert {'l':1,'p':[j]} in S.obj['prods'][str(i)]
print(json.dumps(dict(stems=stems,ext28_before4=0,visible_doubles=pairs,chart_sha256=hashlib.sha256(S.js).hexdigest()),indent=1))
