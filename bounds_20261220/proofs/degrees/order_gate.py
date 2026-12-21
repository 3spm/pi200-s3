import json,sys
def code(a):
 if a is None:return ()
 (n,s,i),(k,r,j)=a
 assert s==r+2
 return k,r,j,n+1-k,i
class Solve:
 def __init__(self,name):
  self.p={}
  for rr in json.load(open(name)):self.add(list(map(code,rr)))
 def reduce(self,q):
  r=set()
  for a in q:
   if a in r:r.remove(a)
   else:r.add(a)
  for a in sorted(self.p,reverse=True):
   if a in r:r.symmetric_difference_update(self.p[a])
  return r
 def add(self,q):
  z=self.reduce(q)
  if z:
   a=max(z)
   assert a
   self.p[a]=z
 def test(self,n,s):
  for d in [0,1]:
   for i in range(2):print((n,s,d,i),self.reduce([(n,s,0,d,i)]))
if __name__=='__main__':
 a=Solve(sys.argv[1]); print(len(a.p))
 for n,s in ((61,7),(62,7),(68,8),(69,8),(61,8)): a.test(n,s)
