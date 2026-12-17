"""Finite data for F^16 pi_73(S^3) being in the image of right eta."""
from pathlib import Path
from hashlib import sha256
import sys,os,json,contextlib,io
if not __debug__:raise SystemExit("Run with assertions.")
P=Path(__file__).resolve().parent
L=P.parent
W=L.parent/'work'
D=Path(sys.argv[1]) if len(sys.argv)>1 else L/'root/core'
depth=79 if len(sys.argv)>1 else 65
eq=D/'eq.json' if len(sys.argv)>1 else P/'extend19eq.json'
sys.path[:0]=[str(L/'bockstein'),str(L/'geometry'),str(W/'lower'),str(W/'baer')]
localdb=L/'inputs/kervaire_database.zip'
if localdb.exists():os.environ.setdefault('PI200_LIN',str(localdb))
from cone_d2 import pull
from primary import Chart
from order_gate import Solve
from ranks import variables
from stable import loc,b,obj,place,ads,js
U=Chart(3,depth,D/'u')
S=Solve(eq)
with contextlib.redirect_stdout(io.StringIO()):Q=variables([D/'cmp76.txt'])
db=pull('C2_AdamsSS_t200.db')
def ss(k,s):
 return list(db.execute('select id,base,diff,level from C2_AdamsE2_ss where t-s=? and s=? order by id',(k,s)))
def d(n,s):return len(U.row(n,s))
def row(n,lo=0,hi=79):return {s:d(n,s) for s in range(lo,min(hi,depth)+1) if d(n,s)}
def cmp(n,s):
 g=Q[n,s];h=len(ss(n-4,s-1))
 assert len(g)==h*d(n,s) and max(g.values())<=1
 return [sum(g[j,i]<<j for j in range(h))for i in range(d(n,s))]
def sec(n,s,w=0):
 a=[]
 for i in range(d(n,s)):
  v=0
  for j in range(d(n+w-1,s+2)):
   u=S.reduce([(n,s,i,w,j)])
   assert not u or u=={()},(n,s,w,i,j,u)
   if u:v|=1<<j
  a.append(v)
 return a
arrows=[]
def arrow(n,s,r,i,j):
 assert ss(n,s)==[(i,'0','0',10000-r)],(n,s,ss(n,s))
 assert ss(n-1,s+r)==[(j,'0','0',r)],(n-1,s+r,ss(n-1,s+r))
 arrows.append([n,s,r,i,j])
# Comparison into M68 in filtration 13, and the possible earlier sources.
assert row(73,0,8)=={8:1} and cmp(73,8)==[0]
assert cmp(72,14)==[0,1]and sec(72,14)==[0,0]
arrow(69,7,6,544,649)
assert row(71,16)==dict.fromkeys([16,18,19,21,22,24,27,30,34,35],1)
assert cmp(72,15)==[1] and sec(72,15)==[0]
assert cmp(71,18)==cmp(71,19)==[1]
arrow(68,14,3,667,705)
arrow(67,18,3,737,774)
arrow(67,20,4,775,845)
# Paired injection, and all entries in the relevant stable band through
# ordinary filtration 79. The long replay computes the ordinary tail too.
def thresholds(n):
 i,j=[(t+13)//5+1 for t in (n,n+1)]
 a=[[i,j]]
 for r in (2,3,4):
  i,j=max(i,j+r),max(j,i-r)
  a.append([i,j])
 assert i==22 and 5*(i-1)>=n-4+25
 return a
threshold={n:thresholds(n)for n in (71,73)}
def stable(n):
 a=[]
 for s in range(21,79):
  for i,x,y,l in ss(n,s):
   assert x=='0'and len(ss(n,s))==1
   assert l in (2,3,4,9000,9998,9997,9996)and (l==9000 or y=='0')
   if l!=9000:
    r=l if l<5000 else 10000-l
    pair=ss(n+1,s-r) if l<5000 else ss(n-1,s+r)
    assert any((u,v,k)==('0','0',10000-l)for j,u,v,k in pair)
   a.append([s,i,l])
 return a
bands={n:stable(n)for n in (67,69)}
assert [s for s,i,l in bands[67]if l==9000]==[33,34]
assert not any(l==9000 for s,i,l in bands[69])
# Ordinary degree 73 and the hidden eta matrix.
assert row(73,16)=={16:2,17:1,19:2,20:1,22:1,23:1,25:1,28:1,31:1}
assert sec(74,14)==[1] and U.op(72,14,2)==[0,0]and U.op(72,15,2)==[0]
assert sec(72,14,2)==[0,2]
assert cmp(73,17)==[1]and sec(73,17)==[0]
arrow(69,16,3,739,776)
assert cmp(74,15)==[6,4]and sec(74,15)==[0,0]
assert cmp(74,16)==[1]and sec(74,16)==[0]
assert cmp(73,19)==[1,2]and cmp(73,20)==[1]
arrow(70,15,4,740,804)
assert not ss(70,16)
assert len(ss(70,14))==3 and len(ss(69,18))==2
# Moore cell coordinates from diagonal tensor minimization.
def cells(n,s):
 a=[]
 for r in (W/'baer/q198.ids').read_text().splitlines():
  m,t,i,c,j=map(int,r.split())
  if (n,s)==(m,t):
   assert i==len(a)
   a.append((c,j))
 return a
assert cells(69,13)==[(0,32),(1,31)]
assert cells(70,14)==[(0,29),(0,30),(0,31)]
assert cells(71,14)==[(1,29),(1,31)]
assert cells(69,18)==[(0,20),(0,21)]
with (W/'baer/q198.res').open()as f:
 next(f)
 labels=[];h=[0,0]
 for r in f:
  n,s,j,count,*data=map(int,r.split())
  if (n,s)==(70,14):
   for i,v in zip(data[::2],data[1::2]):
    m,t,k=labels[i]
    if (m,t)==(69,13):
     assert v==1
     h[k]^=1<<j
  labels.append((n,s,j))
assert h==[4,0]
# Sphere E2 products and *specified* differentials, in the S0.js labels.
assert loc[69,13]==[770] and loc[70,14]==[820,821,822]
assert loc[69,18]==[897,898] and loc[71,15]==[874,875]
assert not loc[69,16]and not loc[69,17]and not loc[50,11]
def prod(i,w,r,out):
 n,s=place(i)
 assert [w,r]in obj['degs_factors']
 assert [v['p'] for v in obj['prods'][str(i)] if v['p'] and place(v['p'][0])==(n+w,s+r)]==[out]
prod(350,20,4,[820,821])
prod(770,1,1,[821])
prod(820,1,1,[874])
prod(821,1,1,[874])
prod(822,1,1,[874,875])
prod(822,0,1,[852])
assert b[874]['l']==9000
for i,j in [(821,897),(875,949)]:
 assert ads[i]==dict(i=i,j=[j],r=4)and b[i]['l']==9996 and b[j]['l']==4
assert not loc[69,16] and not loc[69,17]
def sha(p):return sha256(p.read_bytes()).hexdigest()
print(json.dumps(dict(sha256=dict(sphere=sha256(js).hexdigest(),eq=sha(eq),cmp=sha(D/'cmp76.txt'),moore=sha(W/'baer/q198.res'),ids=sha(W/'baer/q198.ids')),
  ordinary={71:row(71,16),73:row(73,16)},paired_injection=threshold,
  comparison={f'{n},{s}':cmp(n,s)for n,s in [(73,8),(72,14),(72,15),(71,18),(71,19),(74,15),(74,16),(73,17),(73,19),(73,20)]},
  moore_stem_filtration_page_source_target=arrows,upper_moore=bands,
  sphere_d4=[[821,897],[875,949]],moore_eta=h,
  ordinary_eta=[U.op(72,14,2),U.op(72,15,2)],ordinary_secondary_eta=sec(72,14,2),
  ordinary_d2_74_14=sec(74,14),ordinary_d2_74_15=sec(74,15),ordinary_d2_74_16=sec(74,16)),indent=2))
