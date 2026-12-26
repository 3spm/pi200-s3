"""Recover certified lower ranks of the Moore map from projected chain equations."""
from pathlib import Path
from collections import defaultdict,Counter
import sys
def basis(v):
 P={}
 for x in v:
  while x:
   k=x.bit_length()-1
   if k in P:x^=P[k]
   else:P[k]=x;break
 return list(P.values())
def rank(v):return len(basis(v))
def xor(v):
 a=0
 for x in v:a^=x
 return a
def dimensions(file,d1,d2):
 c=Counter()
 with open(file) as f:
  next(f)
  for l in f:
   n,q,i,*_=l.split(maxsplit=3)
   c[int(n)+d1,int(q)+d2]+=1
 return c
def variables(files):
 ind={};G=defaultdict(dict);P={};eq=0
 for file in files:
  U={0:0}
  for line in open(file):
   j,n,f,k,i,*vals=map(int,line.split())
   v=ind.setdefault((n,f,k,i),len(ind)+1);G[n,f][k,i]=v;U[j]=v
   row={U[u] for u in vals}
   while row:
    t=max(row);assert t
    if t in P:row^=P[t]
    else:P[t]=row;eq+=1;break
 sol={0:1};free=0
 for t in range(1,len(ind)+1):
  if t not in P:free+=1;sol[t]=1<<free
  else:sol[t]=xor(sol[k] for k in P[t] if k!=t)
 print('unit coefficients',len(ind),'forced relations',eq,'independent variables',free)
 return {a:{(k,i):sol[x] for (k,i),x in t.items()} for a,t in G.items()}
def minimum(m,n,M):
 # U -> V; dim U=m, dim V=n.
 if not m or not n:return 0,0
 if not M:return 0,m*n
 assert len(M)==m*n
 A=defaultdict(int)
 for (k,i),v in M.items():
  while v:
   j=v&-v;v^=j
   A[j]^=1<<(k*m+i)
 c=A.pop(1,0);L=basis(A.values())
 mask=(1<<m)-1
 rows=lambda T:[(T>>(m*k))&mask for k in range(n)]
 a=rank(rows(c))
 if not a:return 0,len(L)
 if len(L)>15:
  R=[r for v in L for r in rows(v)]
  return max(rank(R+rows(c))-rank(R),rank(L+[c])-len(L)),len(L)
 for i in range(1,1<<len(L)):
  c^=L[(i&-i).bit_length()-1]
  a=min(a,rank(rows(c)))
  if not a:break
 return a,len(L)
if __name__=='__main__':
 Y,Q,n,f,*files=sys.argv[1:]
 U=dimensions(Y,0,0);V=dimensions(Q,4,1);R=variables(files)
 f=int(f);n=int(n);miss=0;tests=0
 for x in range(5,n+1):
  t=[0]*6
  for j in range(1,f+1):
   m,r=U[x,j],V[x,j]
   a,b=minimum(m,r,R.get((x,j)))
   if 5*j>x+13 and x>=7 and m+r:
    assert m==r,(x,j,m,r)
    if m!=a:miss+=1
    tests+=1
   t=[t[k]+b for k,b in enumerate([m,r,a,m-a,r-a,b])]
   if x==n and m+r:print(f'  f {j} U {m} M {r} rank >= {a} free {b}')
  if x>=n-6:print(x,'U M rank ker coker free',*t)
 print('Mahowald-isomorphism check',tests,'not uniquely forced in',miss)

