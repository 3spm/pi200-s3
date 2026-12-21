from pathlib import Path
from collections import Counter,defaultdict
import struct,sys
base=Path(__file__).resolve().parent
file=Path(sys.argv[1]) if len(sys.argv)>1 else base/'r.res'
g=defaultdict(list)
with open(file,'rb') as f:
 while z:=f.read(16):
  s,t,j,n=struct.unpack('4i',z)
  v=struct.unpack(f'{n}Q',f.read(8*n))
  g[s,t].append((j,set(v)))
r=Counter()
for line in (base/'r.out').read_text().splitlines():
 a,s,t,n=map(int,line.split()[:4]);r[s,t]=n
for t in range(60,211):
 for s in range(7):assert len(g[s,t])==r[s,t]
assert not any(r[s,t] for s in (6,) for t in range(60,219))
assert all((6,t) in r for t in range(210,219))
for n in (191,192,193,199):
 print('Stable layer degree',n,'ranks 0 through 6',*[r[s,n+5+s] for s in range(7)])
assert not any(r[s,191+5+s] for s in range(4,7))
assert r[0,198]==0 and r[2,199]==1 and r[3,200]==0 and r[4,201]==1
for s,t,expected in [(3,207,1),(5,209,0)]:
 a,b=g[s-1,t-8],g[s,t];assert len(a)==len(b)==1
 y=int((a[0][0]<<50|8) in b[0][1])
 print('Sigma into filtration',s,'word degree',t,'rank',y)
 assert y==expected
