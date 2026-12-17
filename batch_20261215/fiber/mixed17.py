"""Signed secondary comparison equations needed for the filtration-17 test."""
import sys,json
from functools import lru_cache
from pathlib import Path
HERE=Path(__file__).resolve().parent
B=HERE.parents[1]/'bockstein_20261214'
sys.path[:0]=[str(B/'inputs/work/secondary'),str(B)]
from milnor import Algebra
from binary import bits
from collections import defaultdict
A=Algebra(10)
h='higher_comparison_workspace/'
def xor(values):
 r=set()
 for x in values:r.symmetric_difference_update(x)
 return r
def res(data,shift=0):
 G=[];D={};R=defaultdict(list)
 for l in data.splitlines()[1:]:
  n,s,j,k,*tail=map(int,l.split());q=n+shift,s+int(bool(shift)),j
  assert len(tail)==2*k and j==len(R[q[:2]])
  R[q[:2]].append(q);G.append(q);d=[]
  for i,a in zip(tail[::2],tail[1::2]):
   g=G[i];deg=q[0]+1-g[0]
   if deg<=10:d.extend((g,A.base[deg][o],deg)for o in bits(a))
  D[q]=d
 return D,R
def getC(data):
 # On the right hand side 0 is the constant 1 and the other integers are free scalar labels.
 C={};atoms={}
 for line in data.splitlines():
  if not line.strip():continue
  v,m,s,d,a,j,i,*rest=map(int,line.split())
  key=d,m-d,s,i,j,a
  assert not rest or rest[-1]==v
  C[key]=frozenset(rest[:-1] if rest else [v])
  if not rest:atoms[v]=key
 return C,atoms
def c(q,p,a=0):
 return C[q[0]-p[0],*p,q[2],a]
def H(q,p,a=0):
 return ('H',q,p,a)
def V(k,q,p,a=0):
 m=0 if k=='u' else 4
 return k,q[0]+1-p[0],p[0]-m,p[1]-bool(m),p[2],q[2],a
def mon(a,b):
 if not a or a==b:return b
 if not b:return a
 return (min(a,b),max(a,b))
def prod(x,y):
 return xor(({mon(a,b)}for a in x for b in y))
def init(z):
 global PD,P,QD,Q,C,atoms
 PD,P=res(z.read('work/prime2/w27.res'))
 QD,Q=res(z.read(h+'secondary_extension/m_v8.res'),4)
 C,atoms=getC(z.read(h+'primary_extension/nu_degree8_normalized.txt'))

@lru_cache(10000)
def cs(q,n):
 return [(p,A.base[d][op],d,t)for d in range(n+1)for p in P[q[0]-d,q[1]]for op in range(len(A.base[d]))if (t:=c(q,p,op))]
def relation(q,z):
 deg=q[0]+1-z[0];paths=[]
 for p,a,d in QD[q]:
  if d<=deg:
   for i,b in enumerate(A.base[deg-d]):
    if (t:=c(p,z,i)):paths.append((a,b,t,1))
 for p,a,d,t in cs(q,deg-1):
  for zz,b,e in PD[p]:
   if zz==z:paths.append((a,b,t,-1))
 lo=[set()for _ in A.base[deg]];hi=[set()for _ in lo];Y=defaultdict(set)
 for a,b,t,sgn in paths:
  assert A.deg[a]+A.deg[b]==deg
  for i in bits(A.mul(a,b)):
   hi[i].symmetric_difference_update(prod(lo[i],t))
   if sgn<0:hi[i].symmetric_difference_update(t)
   lo[i].symmetric_difference_update(t)
  for i in bits(A.two.get((a,b),0)):hi[i].symmetric_difference_update(t)
  for u,V in A.ycomponent(a,b):
   for i in bits(V):Y[u,i].symmetric_difference_update(t)
 assert not any(lo),(q,z,deg,lo)
 for i,t in enumerate(hi):Y[-1,i]=t
 return [(u,A.base[deg-A.corr_deg(u)][i],t)for(u,i),t in Y.items()if t]
relation=lru_cache(3000)(relation)
@lru_cache(5000)
def sq(p,z):
 deg=p[0]+2-z[0];paths=[]
 for u,a,d in PD[p]:
  if d<deg:
   paths.extend((a,b)for zz,b,e in PD[u] if zz==z)
 return A.secprod(paths,deg)
@lru_cache(None)
def action(a,u,w):return A.obstruction(a,[(u,w)])
def mixed(q,z):
 # Signed mixed relation b_M H + H b_U + V_M c + c V_U + A(b_M,r) + A(c,b_U²).
 assert q[1]==z[1]+2 and 0<=q[0]+1-z[0]<=8
 g=q[0]+1-z[0]
 rows=[set() for _ in A.base[g]]
 def add(mask,poly):
  for i in bits(mask):rows[i].symmetric_difference_update(poly)
 for e in range(g):
  for p in P[q[0]-e,q[1]-1]:
   for zz,b,d in PD[p]:
    if zz==z:
     for i,a in enumerate(A.base[e]):add(A.mul(a,b),(H(q,p,i),))
 for p,a,d in QD[q]:
  if d<=g:
   for j,b in enumerate(A.base[g-d]):add(A.mul(a,b),(H(p,z,j),))
  if d<=g:
   for u,w,t in relation(p,z):
    add(action(a,u,w),t)
 for e in range(g+1):
  for p in Q[q[0]+1-e,q[1]-2]:
   for j,b in enumerate(A.base[g-e]):
    if (t:=c(p,z,j)):
     for i,a in enumerate(A.base[e]):
      if (m:=A.mul(a,b)):add(m,{(k,V('m',q,p,i))for k in t})
 for p,a,d,t in cs(q,g):
  for j,b in enumerate(A.base[g-d]):
   if (m:=A.mul(a,b)):add(m,{(k,V('u',p,z,j))for k in t})
  if d:add(A.obstruction(a,sq(p,z)),t)
 return rows
def raw(k,n,s,d,i,j):return (k,d,n,s,i,j,0)
def expected():
 for n,s,d,xs,allow,fixed in [
  (200,14,0,[2,8,16],264,{2:16}),(200,14,1,[2,8,16],0,{2:32}),
  (201,14,0,[1,2,4,8,32,64],4,{})]:
  for x in xs:
   for j in bits(((1<<len(Q[n+d,s+1]))-1)&~allow):
    row={H((n+d,s+1,j),(n,s,i))for i in bits(x)}
    yield ('H',n,s,d,x,j),(fixed.get(x,0)>>j)&1,row
 for x in [4,10,34]:
  row={H((200,18,j),(200,17,i))for i in bits(x)for j in bits(3)}
  row^={(0,raw('u',200,17,2,i,3))for i in bits(x)}
  yield ('joint',200,17,x),int(x==34),row
 yield ('primary',1983),0,{1983}
 yield ('secondary','m',174,10,0,2,0),0,{(0,raw('m',174,10,0,2,0))}

def solve():
 d=json.loads((HERE/'v17_mixed.json').read_text())
 R=[mixed(tuple(q),tuple(z))[i]for q,z,i in d['keys']]
 assert len(R)==106 and len(d['goals'])==74
 assert set(range(len(R)))=={i for _,_,ids in d['goals']for i in ids}
 forms=[]
 for (label,b,ids),(want,b0,row) in zip(d['goals'],expected(),strict=True):
  assert tuple(label)==want and b==b0 and b in (0,1)
  B=xor(R[i]for i in ids)^row
  if b:B^={0}
  assert not any(isinstance(t,tuple)and t[0]=='H'for t in B)
  # Each coefficient on the remaining archived V terms is a primary
  # monomial. No identification of free V parameters is needed.
  L=defaultdict(set)
  for t in B:
   if isinstance(t,int):L[t].add(())
   elif isinstance(t[1],int):L[t].add(())
   else:L[t[0]].add(t[1])
  forms.append((want,L))
 return forms
