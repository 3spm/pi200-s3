"""Finite chart verification for the actual lift of U3(42,8) over P42."""
from primary import Chart,here
from verify_matrices import comp
from cone_d2 import pull
from functools import cache
from pathlib import Path
import json
if not __debug__:raise RuntimeError('Assertions must be enabled.')
# Same recursion as work/highvanish/high.py, independent of the high-stem chart.
@cache
def qvan(n,s,t):
 if t<4*n+2 or s<2:return True
 a=s-2;b=t-4*n-2
 if b-6*a>=(0 if a>6 else -4):return False
 return all(qvan(j,s-1-e,t-4*n-d) for j in range(2*n,(t-4*n-2)//4+1)
            for d in (0,2,3,5) for e in (0,1))
def qrow(m,s):
 return all(qvan(n,s,s+m) for n in range(1,(m+s-2)//4+1))
def check():
 u=Chart(3,18,here/'../../work/wide')
 dim=lambda n,s:len(u.row(n,s))
 U={n:{s:dim(n,s) for s in range(19) if dim(n,s)} for n in [41,42,43,44]}
 assert U[41]==dict.fromkeys([7,9,12,15],1)
 assert U[42]==dict.fromkeys([7,8,9,11,14,17],1)
 assert U[43]=={8:1,10:2,13:1,16:1,18:1}
 assert U[44][11]==1
 assert u.op(42,8,1)==[0] and not dim(42,10)
 assert u.op(42,9,2)==[2] and u.op(43,10,2)==[0,1]
 assert comp(u.op(43,10,2),u.op(42,9,2))==[1]
 assert qrow(41,11)
 assert qrow(39,11) and 5*13>40+16
 assert 5*19>39+16
 sphere=pull('S0_AdamsSS_t261.db')
 assert sphere.execute('select name,s,t from S0_AdamsE2_generators where id=1').fetchone()==('h_1',1,2)
 sphere.close()
 db=pull('C2_AdamsSS_t200.db')
 def ss(n,s):
  return list(db.execute('select base,diff,level from C2_AdamsE2_ss where t-s=? and s=? order by id',(n,s)))
 def bas(n,s):
  return [x for x, in db.execute('select mon from C2_AdamsE2_basis where t-s=? and s=? order by id',(n,s))]
 for n in [37,38]:
  assert all(not bas(n,s) for s in range(18,n+1))
 assert bas(38,8)==['23'] and bas(39,9)==['9,1,13,1,1','42,1,0']
 assert bas(40,10)==['1,1,42,1,0']
 assert ('1,1,23;9,1,13,1,1;42,1,0',) in list(db.execute('select rel from C2_AdamsE2_relations where t-s=39 and s=9'))
 assert ss(41,8)==[('0','0',9998)] and ss(40,10)==[('0','0',2)]
 assert ss(39,9)==[('1',None,9000),('0','0',9996)]
 arrows=[(42,9,3),(42,11,4),(43,10,4),(43,13,4)]
 for n,s,r in arrows:
  if (n,s)!=(43,10):
   assert dim(n,s)==1 and ss(n-4,s-1)==[('0','0',10000-r)]
  assert dim(n-1,s+r)==1
  assert ss(n-5,s+r-1)==[('0','0',r)]
  assert not any(dim(n-1,s+k) for k in range(2,r))
  for k in range(2,r):
   # All earlier Moore outgoing targets and competing target preimages are absent.
   assert not bas(n-5,s-1+k) and not bas(n-4,s+r-1-k)
   # The only earlier possible incoming source other than permanent rows
   # is M(40,10), which is already hit by the explicit second differential.
   for b,d,level in ss(n-3,s-1-k):
    assert (level==9000 and d is None) or (n-3,s-1-k,level,k)==(40,10,2,2)
 assert not any(dim(43,s) for s in range(7))
 targets={(n-1,s+r) for n,s,r in arrows}
 assert {(41,s) for s in U[41] if s>=10}=={(41,12),(41,15)}<=targets
 assert {(42,s) for s in U[42] if s>=10}=={(42,11),(42,14),(42,17)}<=(targets|{(42,11)})
 return dict(nonzero_U3_filtrations_through_18=U,q44_11_surjective=True,
  eta42_9=[2],eta43_10=[0,1],q_of_eta42_9=3,forced_arrows=arrows,
  incoming_42_8=[],higher_filtrations_42_from_10_empty=True,h0_42_8=[0],
  conclusion='U3(42,8)[1] is realized by an order-two class which extends over P42 in filtration 8.')
if __name__=='__main__':print(json.dumps(check(),indent=1))
