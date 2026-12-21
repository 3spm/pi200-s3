"""Run via check.py after regenerating the compact inputs."""
from low import *
if not __debug__:raise RuntimeError('Enable assertions')
def rows(n,a,b):return {f:dim(n,f) for f in range(a,b+1) if dim(n,f)}
def tags(w,s):
 return [int(l.split()[3]) for l in (W/'baer/q198.ids').read_text().splitlines() if tuple(map(int,l.split()[:2]))==(w,s)]
def lin(w,s):
 return sorted((b,h,l) for i,b,h,l in ss(w,s))
def levels(w,s):return sorted(x[-1] for x in ss(w,s))
def basis(w,s):return [x for x, in db.execute('select mon from C2_AdamsE2_basis where t-s=? and s=? order by id',(w,s))]
assert rows(77,0,7)=={} and c(76,9)==[0,2] and d(76,9)==[0,0]
assert levels(72,8)==[9000,9000]
assert rows(75,11,21)=={11:1,13:2,14:1,15:1,17:2,18:1,20:2,21:2}
assert c(73,9)==[2,0] and d(73,9)==[0,0] and tags(69,8)==[0,0,1]
assert lin(69,8)==[('0','0',2),('1','1',9997),('2','0',9998)]
assert basis(69,8)==['3,1,63','108,1,0','2,1,95,1,0']
assert tags(68,11)==[0,1] and c(72,12)==[1] and lin(68,11)==[('0',None,9000),('1','1',3)]
assert op(73,9,4)==[1,3] and op(72,12,4)==[2] and d(76,11)==[0,0]
assert c(75,13)==[3,0] and levels(71,12)==[9000,9000]
assert c(75,14)==[4] and c(75,15)==[2] and d(75,14)==[0] and d(75,15)==[0]
assert c(75,17)==[1,2] and levels(71,16)==[9996,9997] and d(75,17)==[0,0]
assert c(75,18)==[1] and levels(71,17)==[9996] and d(75,18)==[0]
assert c(76,17)==[1] and levels(72,16)==[9997] and d(76,17)==[0]
assert c(76,16)==[1,4,2] and levels(72,15)==[9000,9000,9996] and d(76,16)==[0,0,0]
assert c(75,20)==[2,1] and levels(71,19)==[3,4]
assert c(75,21)==[2,1] and levels(71,20)==[2,9997] and d(76,19)==[0,2]
assert 5*18>76+13 and 5*17<=75+13 and 21>71/5+5
print('Degree 76 checks passed.')
