from first12 import *
import first12
for j in [2196,2306,2307,2308,*range(2382,2389),*range(2390,2395)]:t.tx.add(1<<j)
for j in [923,2257,2381,2251,2470,2354,2364,2458,2343,2407,2472,950]:t.tx.add((1<<j)^1)
operations=[('lift',(1,0,14,1,((1,0,1),))),('dual',(0,1,15,1,((0,0,1),))),('A',(1,1,15,1,((0,0,1),(1,1,1),(1,0,1))))]
t.commute(operations=lambda:iter(operations))
vals=V(t)
first12.vals=vals
if __name__=='__main__':
 for i in [1156,1155,1158,2075,2178,1161]:print(i,list(bits(t.tx.reduce(1<<i))))
 for k,n,s in [(1,186,12),(1,201,13),(1,201,17),(1,201,19),(0,199,12)]:show(k,n,s)
