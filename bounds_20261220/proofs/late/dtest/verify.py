"""Check row arithmetic, prefix counts and the rank budget in rows.md."""
from pathlib import Path
import re
from collections import Counter
p=Path(__file__).parent
def polynomial(weights):
 a=[1]+[0]*220
 for w in weights:
  for i in range(w,len(a)):
   a[i]+=a[i-w]
 return a
op=polynomial([16,24,28,30,31,63,127]);op[0]=0
def pref(s,t):
 a=[1]+[0]*220
 for _ in range(s-1):
  a=[sum(x*y for x,y in zip(op,a[i::-1])) for i in range(len(a))]
 return sum(a[:t-30+1])
rows={}
prefix={}
for f in ('incoming','outgoing','bits','sixth','reverse'):
 if not (p/(f+'.out')).exists(): continue
 for row in (p/(f+'.out')).read_text().splitlines():
  s,t,n,g,u,v,h=map(int,row.split())
  assert t==n+s+7 and g-u-v==h>=0
  assert rows.setdefault((n,s),h)==h
 for s,t,q in re.findall(r'processed (\d+) (\d+) prefixes (\d+) ',(p/(f+'.log')).read_text()):
  s,t,q=map(int,(s,t,q))
  assert pref(s,t)==q
  prefix[t-s-7,s]=q
assert rows.keys()==prefix.keys()
assert [rows[198,s] for s in (2,3)]==[0,1]
assert all(rows[196,s]==0 for s in range(8,12))
print("completed rows",sorted(rows.items()))
for u in range(2):
 for r in range(min(1,rows.get((196,7),1))+1):
  # capacity to hit f5+f6 is bounded by f=1,3,4 after B4 naturality
  losses=(2-u)+rows[198,2]+rows[198,3]+(5-3)
  D=max(0,4+2-losses-r)
  K=D+(1-u)
  assert K>=2-r
  print('u, r, lower F5 D, lower K[2]',u,r,D,K)

q=sum(rows[196,s] for s in range(6,12))
assert q==1
for u in (0,1):
 low=sum([0,2-u,rows[198,2],rows[198,3]])
 dim=3+4-q-low
 assert dim+1-u==4
 print('u, lower image of stage-four 2-torsion, lower K[2]',u,dim,dim+1-u)

assert [rows[197,s] for s in range(4,7)]==[3,4,2]
hc=[tuple(map(int,x.split())) for x in (p/'h0.out').read_text().splitlines()]
assert [(s,t,d,h) for s,t,d,a,b,c,h in hc]==[(2,206,1,1),(5,209,1,0)]
for s,t,d,a,b,c,h in hc:
 assert c-a-b==h
 print("h0 to filtration",s,"rank",h)
assert hc[1][4]==20579
early={int(x.split()[0]):list(map(int,x.split()[1:])) for x in (p/'early.out').read_text().splitlines()}
assert early[205][:2]==[0,1] and early[206][1]==2
print("incoming low dimensions",early[205][0],early[206][1])
