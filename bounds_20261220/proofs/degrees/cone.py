from pathlib import Path
import json
from collections import defaultdict
def name(i):return tuple(i) if i else ()
def code(u):
 if not u:return ()
 (n,s,i),(k,r,j)=u
 return k,r,j,n+1-k,i
class Solve:
 def __init__(self,path):
    self.p={}
    for row in json.load(open(path)):
        v=self.red([code(t)for t in row])
        if v:
            assert max(v)
            self.p[max(v)]=v
 def red(self,V):
    a=set()
    for t in V:
        a.symmetric_difference_update([t])
    b=set()
    while a:
        t=max(a)
        if t in self.p:a.symmetric_difference_update(self.p[t])
        else:a.remove(t);b.add(t)
    return b
class C:
 def __init__(self,pref,src,k=2):
    by=defaultdict(list)
    for l in Path(src).read_text().splitlines()[1:]:
        n,s,j,*_=map(int,l.split())
        by[s].append((n,j))
    self.ids=defaultdict(list)
    for l in Path(pref+'.ids').read_text().splitlines():
        n,s,j,q,i=map(int,l.split())
        assert by[s][i][0]==n-q*k
        self.ids[n,s].append((q,by[s][i][1]))
    self.F=Solve(pref+'.json');self.k=k
 def col(self,n,s,i):
    A=[]
    for j in range(len(self.ids[n-1,s+2])):
        r=self.F.red([(n,s,i,0,j)])
        if r:A.append((self.ids[n-1,s+2][j],r))
    return A
 def inspect(self,w,f):
    n=w+self.k
    print(w,f,'target',self.ids[n-1,f+2],[(id,self.col(n,f,j))for j,id in enumerate(self.ids[n,f])])
if __name__=='__main__':
 C1=C('lo2','band.res')
 for w,f in [(62,7),(69,8),(76,9),(77,9)]:C1.inspect(w,f)
 C2=C('m2','mid.res')
 for w,f in [(131,9),(132,9),(139,10),(140,10),(163,10),(170,11),(171,11)]:C2.inspect(w,f)
