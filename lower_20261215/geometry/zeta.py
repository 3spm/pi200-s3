"""Finite checks for ζσ out of π63 S³. See zeta.md and zeta.sh."""
from pathlib import Path
from order_gate import Solve
from collections import Counter
from zeta_lin import ss,query,records,row,basis,unresolved,candidates,cof
import json
if not __debug__:raise RuntimeError('Enable assertions')
bd='o28_37_90_1_20.json'
A=Solve(bd)
assert A.reduce([(71,8,0,0,0)])=={()}
def dims(path):
 with open(path) as f:
  next(f)
  return Counter(tuple(map(int,l.split()[:2]))for l in f)
D=dims('y80_18.res')
assert [D[70,s] for s in range(17)]==[0]*10+[1,0,0,1,0,0,2]
assert D[71,8]==1
m=Path('../../work/baer/q110.ids')
def layer(n,s):
 return [int(l.split()[3])for l in m.read_text().splitlines()if tuple(map(int,l.split()[:2]))==(n,s)]
assert layer(66,12)==[0,1,1] and layer(66,15)==[0,1]
def comparison(f):
 out=[0]*D[70,f]
 seen=set()
 for l in Path('zmap.txt').read_text().splitlines():
  ix,n,s,y,x,*rel=map(int,l.split())
  if (n,s)!=(70,f):continue
  assert (y,x) not in seen and rel in ([ix],[0,ix])
  seen.add((y,x))
  out[x]|=(len(rel)-1)<<y
 assert seen=={(y,x)for x in range(D[70,f])for y in range(len(layer(66,f-1)))}
 return out
assert comparison(13)==[4] and comparison(16)==[1,2]
P=('0',None,9000)
ss('C2')
assert not unresolved(60) and not unresolved(67)
assert candidates(59)==[(8,'0'),(10,'0'),(13,'0'),(29,'0'),(30,'0')]
assert basis(59,8)==['67,1,1']
assert basis(66,9)[1]=='3,1,67,1,1' and ('1',None,9000)in row(66,9)
assert basis(66,12)==['84','79,1,2','13,1,52,1,0']
assert set(row(66,12))=={P,('1',None,9000),('2','1',3)}
assert basis(66,15)==['112,1,1','8,1,9,1,32,1,0']
assert set(row(66,15))=={('1',None,9000),('0','1',9998)}
assert candidates(66,14)==[(15,'1'),(32,'0'),(33,'0'),(34,'0')]
ss('S0')
assert query('select id,name from S0_AdamsE2_generators where id in (3,67) order by id')==[(3,'h_3'),(67,'Q_2')]
assert candidates(59)==[(10,'0'),(13,'0'),(29,'0'),(30,'0'),(31,'0')] and not unresolved(60)
assert row(7,1)==[P] and basis(7,1)==['3,1']
C=cof('S0__Csigma__S0')
for s in (10,13,29,30,31):
 assert (2,59,s,'0','0',0)in C
M=cof('S0__C2__S0')
for s in (10,13,29):
 assert (0,59,s,'0','0',10000)in M and (1,59,s,'0','0',0)in M
assert (0,66,15,'0','1',10000) in M
ss('tmf')
assert not records(7)
print(json.dumps(dict(
 unstable_dimensions_70=[D[70,s]for s in range(17)],
 d2_71_8=1,comparison_columns_F13=comparison(13),comparison_columns_F16=comparison(16),
 coordinate_cells_M66_F12=layer(66,12),coordinate_cells_M66_F15=layer(66,15),
 incoming_M66_F12='bottom', surviving_M66_F15='bottom',
 M59_filtrations=[8,10,13,29,30],M59_bottom_lifts=[10,13,29],S59_sigma_zero=True,
 actual_lower_filtration_70=17
),indent=2))
