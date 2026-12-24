"""Check every filtration-11 compact cochain, not just pure bottom symbols."""
from pathlib import Path
from tempfile import TemporaryDirectory
import os,sys,re,json
from functools import cache,reduce
from operator import xor
z,b,W=map(int,sys.argv[1:])
P=Path(f'../orderfour-rp{b}-z{z}-{201-z}-w{W}')
path=Path(__file__).resolve().with_name('projective-rp24-rp25-top-restriction.py')
g={'__file__':str(path)}
exec(path.read_text().split('from json import dumps')[0],g)
g['src']=re.sub(r'(?<=[<>=+])18(?=[+ :\n])','1',g['src'].replace('Algebra(18)','Algebra(1)'))
S=201-z; f=11; ROOT=Path.cwd()
a={'__file__':str(g['G']),'slots':{(S,f)}}
exec(g['src'],a);a['Z']=z;a['wide']=ROOT/'work/wide'
with TemporaryDirectory() as d:
 os.chdir(d)
 try: M=a['work']('proj',range(b,S-104,z),tmax=min(204,S+5),cref=105,smax=14,low=max(142,S-20),smin=8)
 finally:os.chdir(ROOT)
raw,reps,projection=g['extract'](M,f)
rows=g['transpose'](projection,len(reps))
R=sorted(set(y for x in raw for y,v in M[0][x].items() if y[1]==x[1] and v&1))
eq=[sum((M[0][x].get(y,0)&1)<<i for i,x in enumerate(raw))for y in R]
cochains=[g['vec'](rows+eq,1<<i)for i in range(len(reps))]
p=ROOT/'bounds_20261220/proofs/degrees/rp31.py';O={'__file__':str(p)}
args=sys.argv;sys.argv=sys.argv[:1]
exec(p.read_text().split('for n,s,k,want',1)[0],O)
sys.argv=args
G,cells,words,count=[O[x]for x in ['G','cells','words','count']]
def ev(w,j):
 for h in reversed(w):
  if h%z or ((h//z)&~(j//z)):return 0
  j+=h
 return int(j==96)
def col(n,s,i,j):
 assert s==f
 top=200;cap=(top+f+1)//2;k=cells(n,f)[i]
 off=sum(count(top+1-h,cap)for h,_ in G[f][:k])
 return sum((sum(ev(w,j)for o,w in enumerate(words(top+1-n,cap))if G[f+1][q][1]>>(off+o)&1)&1)<<k
  for k,q in enumerate(cells(top,f+1)))
T=[g['bx']([col(*M[2][x])for x in raw],w)for w in cochains]
def kernel(X,n):
 B={}; out=[]
 for i in range(n):
  x=sum((r>>i&1)<<j for j,r in enumerate(X)); y=1<<i
  while x:
   k=x.bit_length()-1
   if k in B:x^=B[k][0];y^=B[k][1]
   else:B[k]=(x,y);break
  else:out.append(y)
 return out
def key(x):return None if x is None else tuple(tuple(a)for a in x)
off={}
with (P/'rp48.json').open('rb') as e:
 e.readline()
 while True:
  p=e.tell();s=e.readline().rstrip()
  if s==b']':break
  assert s
  row=json.loads(s.rstrip(b','));off[key(row[-1])]=p
e=(P/'rp48.json').open('rb')
@cache
def nf(x):
 if x not in off:return frozenset((x,))
 e.seek(off[x]);r=json.loads(e.readline().rstrip().rstrip(b','))
 return reduce(xor,(nf(key(t))for t in r[:-1]),frozenset())
ids=[list(map(int,x.split()))for x in (P/'rp48.ids').open()]
X=[((n,s,k),(h,1<<i,j))for n,s,k,h,i,j in ids if(n,s)==(S,11)]
Y=[(n,s,k)for n,s,k,*_ in ids if(n,s)==(S-1,13)]
assert [v for _,v in X]==g['labels'](reps,M[2])
if (z,b,W)==(4,40,22): assert not any((n,s)==(198,9)for n,s,*_ in ids)
E={}
for i,(x,_) in enumerate(X):
 for j,y in enumerate(Y):
  for v in nf((y,x)):E[j,v]=E.get((j,v),0)^(1<<i)
K=kernel(list(E.values()),len(X))
print('apex',T,'uniform kernel',K)
for v in K:
 print('kernel vector',[lab for i,(_,lab) in enumerate(X) if v>>i&1], 'apex',g['bx'](T,v))
print('apex image dimension restricted to uniform cycles',g['rank']([g['bx'](T,v)for v in K]))
if len(X)<=22:
 for v in range(1<<len(X)):
  if g['bx'](T,v)!=2:continue
  if any(v>>low.bit_length()-1&1 for low in K if low and low&(low-1)==0):continue
  L={}
  for (j,t),r in E.items():
   if (r&v).bit_count()&1:L.setdefault(j,set()).add(t)
  M=[]
  for row in L.values():
   y=0
   for t in row:
    if t not in M:M.append(t)
  rows=[sum(1<<M.index(t) for t in l)for l in L.values()]
  r=g['rank'](rows)
  forced=(None in M and g['rank']([*rows,1<<M.index(None)])==r)
  print('apex2 coset rep',[lab for j,(_,lab) in enumerate(X)if v>>j&1], 'unknown-system rank',r,'always obstructed?',forced)
