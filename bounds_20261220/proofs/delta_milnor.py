"""Positive-degree part of Nassau's D_1 -> D_0 for secondary tests."""
from collections import defaultdict,Counter
from itertools import product
from functools import cache
def bits(x):
 while x:
  yield (x&-x).bit_length()-1;x&=x-1
def add(xs):
 a=0
 for x in xs:a^=x
 return a
def xi(i):return 1<<(6*i-6) if i>0 else 0
def pwr(i):return (1<<i)-1
def deg(x):return sum(pwr(i)*((x>>(6*i-6))&63) for i in range(1,8))
def parse(x):return sum(xi(i+1)*v for i,v in enumerate(x))
def sub(x,y):
 z=x-y
 if z<0:return -1
 while y:
  if (x&63)<(y&63):return -1
  x>>=6;y>>=6
 return z
class Algebra:
 def __init__(self,M):
  assert M<63
  self.M=M
  self.base=[[0]]+[[] for i in range(M)];self.num={0:0};self.deg={0:0}
  # Dictionaries by Milnor monomial. Each list of vectors is indexed by
  # weight, with increasing lexicographically packed exponent tuple.
  for d in range(1,M+1):
   B=sorted({z+xi(i) for i in range(1,7) if pwr(i)<=d for z in self.base[d-pwr(i)]})
   self.base[d]=B
   for i,z in enumerate(B):self.num[z]=i;self.deg[z]=d
  self.mm=defaultdict(int);self.two=defaultdict(int)
  self._dual={0:{(0,0):1}}
  for d in range(1,M+1):
   for i,z in enumerate(self.base[d]):
    k=((z&-z).bit_length()-1)//6+1
    cols=defaultdict(int)
    for u in range(k+1):
     m,n=xi(k-u)<<u,xi(u)
     for (x,y),a in self._dual[z-xi(k)].items():
      cols[x+m,y+n]+=a
    self._dual[z]={key:v&3 for key,v in cols.items() if v&3}
    for key,v in self._dual[z].items():
     if v&1:self.mm[key]|=1<<i
     if v&2:self.two[key]|=1<<i
  self.mm[0,0]=1
  self.kl=[(k,l,(1<<k)+(1<<l)-1) for l in range(1,6) for k in range(l) if (1<<k)+(1<<l)-1<=M]
  self.klid={v[:2]:i for i,v in enumerate(self.kl)}
  # Our indices (k,l) are Nassau's (k-1,l-1). Degree is 2^k+2^l-1.
  self.unit=0
 def mul(self,x,y):return self.mm.get((x,y),0)
 def vec(self,a,d):
  return [self.base[d][i] for i in bits(a)]
 def code(self,a):return 1<<self.num[a]
 def mulvec(self,a,b,d,e):
  return add(self.mul(x,y) for x in self.vec(a,d) for y in self.vec(b,e))
 @cache
 def sq(self,word):
  if not word:return 1
  a,*v=word;y=self.sq(tuple(v))
  return add(self.mul(a,x) for x in self.vec(y,sum(v)))
 @cache
 def ycomponent(self,x,y):
  # k(Sq(R),xi_{k-i}^{2^i} xi_{l-i}^{2^i}) multiplied by contraction by xi_{i+1}.
  d=self.deg[x]+self.deg[y];res=[]
  for u,(k,l,dd) in enumerate(self.kl):
   if dd>d:continue
   a=0
   for i in range(k+1):
    yy=sub(y,xi(i+1))
    if yy<0:continue
    xx=sub(x,(xi(k-i)+xi(l-i))<<i)
    if xx>=0:a^=self.mul(xx,yy)
   if a:res.append((u,a))
  return tuple(res)
 @cache
 def correction(self,x,u):
  # Kernel component of Sq(x) acting on mu_0 if u=-1 or U_{k-1,l-1} otherwise.
  if u==-1:
   v=sub(x,1)
   return self.code(v) if v>=0 else 0
  k,l,d=self.kl[u];r=0
  for j in range(6):
   w=sub(x,xi(j)<<l)
   if w<0:continue
   for i in range(l+j-k,6):
    z=sub(w,xi(i)<<k)
    if z<0:continue
    r^=self.mul(xi(i+k)+xi(j+l),z)
  return r
 def corr_deg(self,u):return 0 if u==-1 else self.kl[u][2]
 def secprod(self,paths,d):
  # Input is a sequence of (a,b) in the Milnor basis of weights summing to d.
  # It is required that the sum of a b is zero modulo 2.
  lo=0;hi=0;Y=Counter()
  for a,b in paths:
   assert self.deg[a]+self.deg[b]==d
   x=self.mul(a,b)
   hi ^= (lo&x)^self.two.get((a,b),0)
   lo ^= x
   for u,v in self.ycomponent(a,b):Y[u]^=v
  if lo:raise ValueError(('not a relation',d,lo))
  Y[-1]=hi
  return [(u,x) for u,val in Y.items() for x in self.vec(val,d-self.corr_deg(u))]
 def obstruction(self,a,b):
  # b is a list of pairs (mu0 or U-index, Milnor monomial), a is a monomial.
  z=0
  for u,w in b:
   delta=self.correction(a,u)
   if not delta:continue
   d=self.deg[a]+self.corr_deg(u)-1
   for v in self.vec(delta,d):z^=self.mul(v,w)
  return z
 def test(self):
  # (1.2) and examples after Theorem 1.1
  assert self.secprod([(1,1)],2)==[(0,0),(-1,2)]
  assert self.obstruction(1,self.secprod([(1,1)],2))==0
  if self.M>=12:
   u=xi(2)*2
   assert set(self.secprod([(u,u)],12))=={(self.klid[1,3],xi(2)),(-1,xi(2)*4)}
  for k,l,d in self.kl:
   for x in self.deg:
    if d+self.deg[x]>self.M:continue
    self.correction(x,self.klid[k,l])
if __name__=='__main__':
 import sys
 A=Algebra(int(sys.argv[1]));A.test()
 print('basis',len(A.num),'products',len(A.mm),len(A.two),'Y',len(A.kl))
