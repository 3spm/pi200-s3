"""Read sparse primary actions from compact.cpp's binary differential format."""
import struct,sys
from pathlib import Path
from functools import cache
here=Path(__file__).resolve().parent
@cache
def count(d,b):
 if not d:return 1
 return sum(count(d-a,a//2)for a in range((d+1)//2,min(d,b)+1))
def offset(w,b):
 if not w:return 0
 d=sum(w)
 a=w[0]
 assert d>=a>0 and a<=b
 return sum(count(d-c,c//2)for c in range(a+1,min(d,b)+1))+offset(w[1:],a//2)
class Chart:
 def __init__(self,target,depth,source=None):
  self.G=[[(target,1)]]
  for s in range(1,depth+1):
   p=(Path(source) if source else here/'u61' if s<=5 else here/'u61more')/f'dg{s}.bin'
   gs=[];self.G.append(gs)
   with p.open('rb') as f:
    while b:=f.read(16):
     d,t,k,r=struct.unpack('<IIII',b)
     assert s==d and k==len(gs)
     gs.append((t,int.from_bytes(f.read(8*r),'little')))
 def row(self,n,s):return [i for i,(t,_)in enumerate(self.G[s]) if t==n+s]
 def op(self,n,s,a):
  t=n+s+a
  k=self.row(n+a-1,s+1)
  src=self.row(n,s)
  out=[0]*len(src)
  for j,i in enumerate(src):
   h=sum(count(t-u,t//2)for u,b in self.G[s][:i])
   for r in k:
    y=self.G[s+1][r][1]>>h
    coeff=(y>>offset((a,),t//2))&1
    if a==36:coeff^=(y>>offset((32,4),t//2))&1
    if a==68:coeff^=(y>>offset((64,4),t//2))&1
    if coeff:out[j]|=1<<k.index(r)
  return out
if __name__=='__main__':
 U=Chart(61,5)
 for n,s,a in [(61,0,8),(68,1,32),(99,2,36),(68,1,64),(68,1,68),(131,2,4),(131,2,1),(134,3,1),(131,3,4)]:
  print(n,s,a,U.op(n,s,a))
