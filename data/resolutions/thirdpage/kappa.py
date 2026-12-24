"""Local chain lifts for right multiplication by a low stable sphere class.
Input coefficients are Milnor masks. Values use the generator lift determined
by Gaussian elimination in the target minimal sphere resolution.
"""
from pathlib import Path
from collections import defaultdict
from functools import cache
import sys
root=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root/'secondary'))
from milnor import Algebra,bits,add
class Resolution:
 def __init__(self,path,lo=0,hi=999):
  self.rows=defaultdict(list);self.d={}
  prev=[]
  for i,row in enumerate(Path(path).read_text().splitlines()[1:]):
   n,f,k,r,*terms=map(int,row.split())
   assert len(terms)==2*r and all(0<=p<i for p in terms[::2])
   g=(n,f,k)
   if lo<=n<=hi:
    assert len(self.rows[n,f])==k and g not in self.d
    self.d[g]={prev[q]:x for q,x in zip(terms[::2],terms[1::2]) if prev[q][0]>=lo}
    self.rows[n,f].append(g)
   prev.append(g)
def section(cols):
 piv={}
 for i,x in enumerate(cols):
  v=1<<i
  while x:
   j=x.bit_length()-1
   if j not in piv:piv[j]=(x,v);break
   y,c=piv[j];x^=y;v^=c
 def solve(x):
  initial=x;v=0
  while x:
   j=x.bit_length()-1
   assert j in piv,j
   y,c=piv[j];x^=y;v^=c
  assert initial==add(cols[i] for i in bits(v))
  return v
 return solve
class Product:
 def __init__(self,M):
  self.A=Algebra(21)
  assert all(len(c)<=64 for c in self.A.base)
  self.S=Resolution(root/'lower/lin45.res',hi=20)
  self.M=M
 @cache
 def lift(self,n,s):
  A=self.A;S=self.S
  H={};col=[];src=[]
  for v in range(n+1):
   for g in S.rows[v,s-1]:
    H[g]=len(H)*64
  for v in range(n):
   for g in S.rows[v,s]:
    e=n-v-1
    for i,x in enumerate(A.base[e]):
     src.append((g,1<<i))
     col.append(add(A.mulvec(1<<i,y,e,v+1-h[0])<<H[h] for h,y in S.d[g].items()))
  return H,src,section(col)
 def multiply(self,n,s,mask,w=14,r=4,ix=0):
  A,S,M=self.A,self.S,self.M
  @cache
  def F(g):
   v,t,i=g
   a=v-n;b=t-s
   if a<0:return []
   if not b:return [((0,0,0),1)] if not a and (mask>>i)&1 else []
   H,src,lift=self.lift(a+1,b)
   rhs=0
   for h,y in M.d[g].items():
    for q,z in F(h):
     e=v+1-h[0]
     rhs^=A.mulvec(y,z,e,h[0]-n-q[0])<<H[q]
   return [src[i] for i in bits(lift(rhs))]
  out=0
  for j,g in enumerate(M.rows[n+w,s+r]):
   for q,v in F(g):
    if q==(w,r,ix):out^=v<<j
  F.cache_clear()
  return out
if __name__=='__main__':
 M=Resolution(root/'baer/q198.res',lo=158)
 P=Product(M)
 for n,s in [(181,34),(182,31),(181,33),(182,32),(182,30),(179,33)]:
  print(n,s,[P.multiply(n,s,1<<j) for j,g in enumerate(M.rows[n,s])])
