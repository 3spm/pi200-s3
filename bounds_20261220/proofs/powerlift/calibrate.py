from pathlib import Path
import sys,tempfile
base=Path(__file__).resolve().parent
if not (base/'check.py').is_file():base=base.parent/'release/proofs/powerlift'
sys.path.insert(0,str(base))
from check import run,src
assert __debug__
with tempfile.TemporaryDirectory()as d:
    M=run(Path(d),True)
    t=M[198,13,1001,1]
    assert M[5,2,1000,0]==t
    assert t>1
    assert all(M[198,13,1000+j,i]==(t if i==j else 0)for i in range(3)for j in range(3))
D={};G=[];h={}
for line in src.read_text().splitlines()[1:]:
    n,s,j,k,*r=map(int,line.split())
    G.append((n,s,j));D[n,s]=j+1
    for a,b in zip(r[::2],r[1::2]):
        m,t,i=G[a]
        if n-m==1 and b&1:h[m,t,i]=h.get((m,t,i),0)|(1<<j)
assert D[5,2]==1 and D.get((4,2),0)==0
assert D[4,1]==1 and h[4,1,0]==1
assert all(not D.get((n,s),0)for n in (5,6)for s in (0,1))
assert [h.get((197,14,i),0)for i in range(D[197,14])] == [64,128,0,0,0]
print('Verified G(5,2) is exactly the scalar on G(198,13), and the primary Hopf columns.')
