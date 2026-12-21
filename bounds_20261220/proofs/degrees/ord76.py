"""Run via check.py after regenerating the compact inputs."""
from s76 import *
from cone import C
import linmod as L

A=C('lz1','y.res',1)
B=C('lz2','y.res',2)
def check(K,w,s,I,O,M):
 n=w+K.k
 assert K.ids[n,s]==I and K.ids[n-1,s+2]==O
 assert [K.col(n,s,i) for i in range(len(I))]==[[(O[j],{()}) for j in range(len(O)) if (x>>j)&1] for x in M]
check(A,76,9,[(0,0),(1,0),(1,1)],[(0,0),(0,1),(1,0)],[1,1,1])
assert op(76,9,1)==[0,0] and op(76,10,1)==[0,0] and d(77,9)==[1]
assert dim(76,12)==1 and d(77,10)==[1,0]
assert c(76,13)==[3,2] and levels(72,12)==[9000,9000] and d(76,13)==[0,0]
for k in range(2):L.survives('C2',72,12,str(k))
for i,j in [(0,0),(1,2)]:
 assert (12,str(i),str(j),10000) in L.cof('C2__C2_C2__C2',0,72)
 L.survives('C2_C2',72,12,str(j))
assert op(76,13,1)==[1,0] and dim(76,14)==1 and dim(76,15)==0
assert tags(72,15)==[0,1,1] and lin(72,15)==[('0','0',9996),('1',None,9000),('2',None,9000)]
assert [x.endswith(',0') for x in basis(72,15)]==[False,False,True]
assert (15,'1','1',10000) in L.cof(L.Mo,1,72)
L.survives('S0',71,15,'1')
check(B,76,16,[(1,0),(1,1),(1,2)],[(0,0),(0,1),(1,0)],[1,2,1])
assert op(76,17,2)==[0] and dim(78,16)==0 and c(77,18)==[2,1]
assert levels(73,17)==[9000,9997] and d(77,18)==[0,0]
L.survives('C2',73,17,'1')
assert rows(76,17,22)=={17:1,19:2,20:1,21:1,22:1}
assert c(76,19)==[2,1] and levels(72,18)==[9996,9998]
assert c(76,20)==[1] and levels(72,19)==[9996]
assert c(76,21)==[1] and levels(72,20)==[3] and levels(73,17)==[9000,9997]
assert c(76,22)==[1] and levels(72,21)==[3] and levels(73,18)==[9997]
assert c(77,19)==[1] and d(77,19)==[0]
assert 5*19>77+13 and 5*18<=77+13 and 22>72/5+5
assert (3**36-1)%4==0
print('Order-two correction checks passed.')
