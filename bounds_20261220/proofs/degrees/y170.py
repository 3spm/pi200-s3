"""Run via check.py after regenerating the compact inputs."""
from ord76 import *
from stunted import hop,vanish,cells
assert [(s,b)for s,b,d,l in L.ss(L.S,62)if d is None and l>=9000]==[(2,'0'),(6,'0'),(8,'1'),(10,'0,1')]
for s,i,j in [(2,'0','0'),(6,'0','0'),(8,'1','2'),(10,'0,1','0,1')]:
 L.survives(L.S,62,s,i)
 L.survives('C2',62,s,j)
 assert (s,i,j,10000) in L.cof(L.Mo,0,62)
assert 2*76-2>62+76
# The d2 rows for the suspended Ceta source at bottom degree 76.
check(B,76,9,[(0,0),(1,0),(1,1)],[(1,0)],[0,0,0])
assert op(76,9,2)==[0,0] and op(76,10,2)==[0,0]
assert vanish(62,6) and vanish(63,7) and hop(62,7,16)==(1,)
assert vanish(76,7) and vanish(77,7) and vanish(78,8)
assert len(cells(76,8))==len(cells(77,8))==1
assert len(cells(78,9))==1
assert vanish(139,9) and vanish(140,9)
assert hop(76,9,64)==(1,2)
assert hop(139,10,32)==(1,2,0)
assert vanish(170,10) and vanish(171,10)
assert 171-78==93 and 93&(93-1)
print('All degree 170 checks passed.')
