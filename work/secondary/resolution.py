from milnor import *
import sys,struct,csv
from pathlib import Path
from bisect import bisect_right,bisect_left
from functools import cache
@cache
def words(d):
 if d==0:return ((),)
 return tuple((q,)+w for q in range((d+1)//2,d+1) for w in words(d-q) if not w or q>=2*w[0])
@cache
def wordleads(d):
 return tuple(w[0] if w else 0 for w in words(d))
@cache
def width(t,d):
 # Only count admissible suffixes for the wide degrees we skip.
 # Recursion on the first exponent bounds the next by half its value.
 if d<=0:return int(d==0)
 return sum(width(a,d-a) for a in range((d+1)//2,min(d,t//2)+1))
class Res:
 def __init__(self,A,low,high,stemlo,stemhi):
  self.A=A;self.low=low;self.high=high;self.stemlo=stemlo;self.stemhi=stemhi
  self.rows=defaultdict(list)
  self.dx={};self.by=defaultdict(list)
  self.index={}
 def add(self,s,n,dx):
  i=len(self.rows[n,s]);key=(n,s,i)
  self.rows[n,s].append(key)
  self.by[s].append(key)
  self.index[key]=len(self.index)
  self.dx[key]=dx
  for g,v in dx.items():
   assert g in self.dx and 0<n+1-g[0]<=self.A.M and v<(1<<len(self.A.base[n+1-g[0]]))
 def lin(self,p):
  G=defaultdict(list)
  with open(p) as file:
   r=csv.reader(file);next(r)
   for row in r:
    k,s,t,j=map(int,row[:4]);n=t-s
    if t>self.high+self.stemhi:break
    if s>self.high:continue
    while len(G[s])<j:G[s].append(None)
    assert len(G[s])==j
    if s<self.low or not self.stemlo<=n<=self.stemhi:G[s].append(None);continue
    z=Counter()
    if s>self.low:
     for raw in row[4].split('+'):
      vals,gn=raw.split(':')
      i=int(gn);x=G[s-1][i]
      if not x or n+1-x[0]>self.A.M:continue
      w=parse([int(u) for u in vals.split(',')])
      assert n+1-x[0]==self.A.deg[w]
      z[x]^=self.A.code(w)
    self.add(s,n,z)
    G[s].append(self.rows[n,s][-1])
  return self
 def unstable(self,p):
  p=Path(p);G={}
  for s in range(self.low,self.high+1):
   fn=p/f'rows{s}.txt'
   if not fn.exists():fn=p/'rows0-11.txt'
   G[s]=[t for u,t,k,*z in (map(int,l.split()) for l in open(fn)) if s==u and t<=s+self.stemhi for _ in range(k)]
   if s==self.low:
    for t in G[s]:
     if t-s>=self.stemlo:self.add(s,t-s,{})
    continue
   prev=G[s-1]
   fn=p/f'dg{s}.bin'
   with open(fn,'rb') as f:
    last=0
    for j,t in enumerate(G[s]):
     u,b,i,lenq=struct.unpack('<4i',f.read(16));assert (s,t,j)==(u,b,i)
     n=t-s
     if n<self.stemlo:f.seek(lenq*8,1);continue
     if t!=last:
      starts=[0]
      for h in prev:starts.append(starts[-1]+width(t,t-h))
      last=t
     q=int.from_bytes(f.read(lenq*8),'little')
     assert q.bit_length()<=starts[-1]
     dx={}
     l=bisect_left(prev,max(t-self.A.M,self.stemlo+s-1))
     r=bisect_left(prev,t)
     if n>=self.stemlo and s>=self.low+1:
      for k in range(l,r):
       a=starts[k];b=starts[k+1]
       if a>=q.bit_length():break
       w=(q>>a)&((1<<(b-a))-1)
       if not w:continue
       d=t-prev[k]
       val=add(self.A.sq(words(d)[b-a-i-1]) for i in bits(w))
       gi=k-bisect_left(prev,prev[k])
       if val:dx[prev[k]-s+1,s-1,gi]=val
     self.add(s,n,dx)
   if self.stemhi==200:assert not open(fn,'rb').read(1) or len(G[s])>0
  return self
 def relations(self):
  mp=self.A
  re={}
  for x,cs in self.dx.items():
   n=x[0]
   paths=defaultdict(list)
   for y,a in cs.items():
    for z,b in self.dx[y].items():
     if n-z[0]+2<=mp.M:
      paths[z].extend(product(mp.vec(a,n+1-y[0]),mp.vec(b,y[0]+1-z[0])))
   re[x]={}
   for z,t in paths.items():
    try:w=mp.secprod(t,n-z[0]+2)
    except ValueError:
     print(x,z);raise
    if w:re[x][z]=w
  return re
 def corrections(self):
  mp=self.A;re=self.relations();out={}
  for x,cs in self.dx.items():
   n=x[0];dx=Counter()
   for y,a in cs.items():
    for z,b in re[y].items():
     if n-z[0]+3<=mp.M:
      dx[z]^=add(mp.obstruction(w,b) for w in mp.vec(a,n+1-y[0]))
   out[x]=dx
  return out
if __name__=='__main__':
 A=Algebra(int(sys.argv[2]));A.test()
 R=Res(A,*map(int,sys.argv[3:7]))
 if sys.argv[1].endswith('csv'):R.lin(sys.argv[1])
 else:R.unstable(sys.argv[1])
 cc=R.corrections()
 print('gens',len(R.dx),'maps',sum(map(len,R.dx.values())),'secondary',sum(bool(x) for u in cc.values() for x in u.values()))
