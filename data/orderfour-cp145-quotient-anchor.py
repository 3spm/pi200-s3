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
assert not any((n,s)==(200,9)for n,s,*_ in ids)
E={}
for i,(x,_) in enumerate(X):
 for j,y in enumerate(Y):
  for v in nf((y,x)):E[j,v]=E.get((j,v),0)^(1<<i)
assert (z,b,W)==(2,40,16)
with TemporaryDirectory() as d:
 os.chdir(d)
 try: Q=a['work']('quotient',range(48,S-104,z),tmax=min(204,S+5),cref=105,smax=14,low=max(142,S-20),smin=8)
 finally:os.chdir(ROOT)
big,small,q=g['cochain'](M,Q,11)
assert big==[c for _,c in X]
c=sum(1<<i for i,(n,k,j) in enumerate(small) if (n,j)==(153,48) and k&6)
assert c==1<<11
qv=g['bx'](q,c)
assert g['bx'](T,qv)==2
print('known CP24 quotient class pulls back to compact mask',qv,flush=True)
print('labels', [lab for i,(_,lab) in enumerate(X) if qv>>i&1],flush=True)
# Use d2(qv)=0 as an independently known secondary anchor. Build a
# row echelon basis of relations on the affine parameters, and then
# transpose each column's reduced forms back to constraints on the input.
keys={}
def code(t):
 if t is None:return 0
 if t not in keys:keys[t]=len(keys)+1
 return keys[t]
def reduce_by(B,x):
 for j,y in sorted(B.items(),reverse=True):
  if x>>j&1:x^=y
 return x
A={}
for (j,t),r in E.items():
 if (r&qv).bit_count()&1:A[j]=A.get(j,0)^(1<<code(t))
B={}
for x in A.values():
 x=reduce_by(B,x)
 if x:
  assert x!=1
  B[x.bit_length()-1]=x
E2={}
for (j,t),r in E.items():
 x=reduce_by(B,1<<code(t))
 while x:
  lo=x&-x;x^=lo
  E2[j,lo]=E2.get((j,lo),0)^r
print('anchor imposes',len(B),'scalar equations',flush=True)
assert all(not ((r&qv).bit_count()&1) for r in E2.values())
E=E2
K=kernel(list(E.values()),len(X))
print('uniform kernel with independently anchored CP24 quotient:',K)
for v in K:print('cycle',[lab for i,(_,lab) in enumerate(X)if v>>i&1],'apex',g['bx'](T,v))

assert qv==256 and K==[2,256,1024]
assert [g['bx'](T,k)for k in K]==[2,2,0]
cert={'complex_cells':[145,199,2],'compact_source':[lab for _,lab in X],
      'known_quotient_pullback':qv,'number_of_new_linear_relations':len(B),
      'uniform_E3_basis':K,'apex':[g['bx'](T,k)for k in K],
      'incoming_d2_source_dimension':0}
(Path(__file__).resolve().parent/'orderfour-cp145-quotient-anchor.json').write_text(json.dumps(cert,indent=2)+'\n')
