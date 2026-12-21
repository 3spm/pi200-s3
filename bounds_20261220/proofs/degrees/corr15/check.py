"""The finite checks in the filtration-15 correction."""
if not __debug__:raise RuntimeError('Enable assertions')
import sys,os
from pathlib import Path
here=Path.cwd()
os.chdir(here.parent)
sys.path.insert(0,str(Path.cwd()))
from low import row,c
import linmod as L
from cone import C
os.chdir(here)
assert row(31)=={6:1,7:1,10:1,14:1,15:1}
assert row(32)=={8:1,9:1,16:1}
assert row(30)=={6:1,7:1,8:1,12:1,13:1,14:1,15:1}
for f in (7,10,14,15):assert c(31,f)==[1]
for f in (12,13,14,15):assert c(30,f)==[1]
assert (9,'0','0',9998) in L.ss(L.M,27)
assert (11,'0','0',2) in L.ss(L.M,26)
for f in (12,13,14):L.survives(L.M,26,f,'0')
for f in (6,13,14):
 L.survives(L.M,27,f,'0')
 b='0,1' if f==6 else '0'
 L.survives('C2_C2',27,f,b)
 assert (f,'0',b,10000)in L.cof('C2__C2_C2__C2',0,27)
def lines(p):return [tuple(map(int,x.split())) for x in Path(p).read_text().splitlines()]
A='susp51_35_101_-20'
B='unst31_15_77_7'
def dim(D,n):return {s:q for s,t,q,*_ in lines(D+'/dims') if t-s==n and q}
def mat(D,m,s,f=0):return [(i,j)for _,k,u,t,r,i,j in lines(D+'/u.prod')if (k,u,t,r)==(f,0,m,s)]
assert dim(A,75)=={s:1 for s in (4,5,6,10,16,17,18)}
for j in range(1,16):assert max(t[0]for t in L.ss(L.M,45-2*j))<=22
assert 5*24>44+20+2
for s in [4,5,6,10,16,17,18]:assert mat(A,75,s)==[(0,0)]
for s in [12,15,16]:
 assert dim(A,76)[s]==1 and mat(A,76,s)==[(0,0)]
for s,r in [(12,4),(15,2),(16,2)]:
 assert (s,'0','0',10000-r) in L.ss(L.S,45)
 assert (s+r,'0','0',r) in L.ss(L.S,44)
L.survives(L.S,44,4,'0')
assert L.basis(L.S,44,4)==['43,1']
L.survives(L.S,45,5,'1')
assert (4,'0','1',9999) in L.cof(L.Et,2,44)
assert (5,'1','0',9997) in L.cof(L.Et,2,45)
L.survives(L.S,46,8,'0')
assert L.basis(L.S,46,8)==['52,1']
assert (8,'0','1',3) in L.cof(L.Et,0,46)
assert L.basis(L.S,45,5)==['8,1,18,1','1,1,43,1']
assert L.basis(L.S,45,6)==['0,1,8,1,18,1']
assert L.basis(L.S,45,7)==['0,2,8,1,18,1']
for f in (5,6,7):L.survives(L.S,45,f,'0')
assert dim(A,76)[5]==3 and dim(A,76)[6]==2
sq4=[x.split()for x in Path(A+'/sq4.txt').read_text().splitlines()if int(x.split()[1])==79]
sq5=[x.split()for x in Path(A+'/sq5.txt').read_text().splitlines()if int(x.split()[1])==81]
assert len(sq4)==1 and len(sq5)==3
assert [sq4[0][2]+'/2' in r for r in sq5]==[False,True,False]
K=C('s31e','s31.res',2)
assert K.ids[78,5]==[(0,0),(0,1),(1,1),(1,2)]
assert K.ids[77,7]==[(0,0),(0,2)]
assert K.col(78,5,2)==[]
assert dim(A,77)[8]==2 and mat(A,77,8)==[(0,0)]
assert mat('susp38_8_84_-7',77,8)==[(0,0)]
assert dim(B,84)[8]==1 and mat(B,84,8,7)==[(0,0)]
print('Checked order, suspension, hidden eta, Ceta obstruction and product.')
