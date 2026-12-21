"""The high reduction in degree 77. Run nubit.py and corr15/replay.sh separately."""
import os,sys
from pathlib import Path

sys.path.insert(0,str(Path.cwd()))
from ord76 import *
V=variables([source/'bockstein_20261214/left/r16.txt'])
assert V[77,14]=={(0,0):1}
assert V[77,16]=={(0,0):1,(1,0):0,(2,0):0}
assert op(76,13,1)==op(76,13,2)==[1,0]
assert op(76,14,2)==[0] and dim(76,15)==0
check(B,76,13,[(1,1)],[(0,0),(0,1),(0,2)],[4])
assert rows(77,14,22)=={14:1,15:3,16:1,18:2,19:1,21:1,22:2}
assert rows(77,0,7)=={}
assert c(76,16)==[1,4,2] and d(76,16)==[0,0,0]
assert tags(72,15)==[0,1,1] and [j.endswith(',0')for j in basis(72,15)]==[False,False,True]
assert (15,'2',None,9000) in L.ss(L.M,72)
assert not [(s,b,r,t)for s,b,r,t in L.ss(L.M,73)if t>9000 and s+10000-t<=15 and s>=7 and (r is None or s+10000-t==15)]
assert op(76,16,2)==[0,0,0] and op(76,17,2)==[0]
assert d(77,18)==[0,0] and c(77,18)==[2,1]
assert not [(s,b,r,t)for s,b,r,t in L.ss(L.M,74)if t>9000 and s+10000-t<=17 and (r is None or s+10000-t==17)]
assert lin(73,17)==[('0','0',9997),('1',None,9000)]
assert d(77,19)==[0] and c(77,19)==[1] and lin(73,18)==[('0','0',9997)]
assert c(77,21)==[1] and lin(73,20)==[('0','0',9996)]
assert c(77,22)==[1,2] and lin(73,21)==[('0','0',9996),('1','0',2)]
assert d(78,20)==[0,2]
assert 5*19>78+13 and 5*18>76+13
assert 22>73/5+5 and 21>71/5+5
assert [(s,x)for s,x,g,r in L.ss(L.M,72)if g is None and r>=9000 and s>=22]==[(35,'0'),(36,'0')]
print('The reduction from filtration 14 to exact eta vanishing checks passed.')
