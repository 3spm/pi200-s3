"""Audit the archived Baer comparison on candidate bottom detectors and their d3 targets."""
from pathlib import Path
import sys,os
from collections import defaultdict
nfs={(60,8),(59,11),(61,6),(67,9),(66,12),(68,7),(90,10),(89,13),(91,8),(130,10),(129,13),(131,8),(145,11),(144,14),(146,9),(153,11),(152,14),(154,9)}
base=Path.cwd()
os.environ['PI200_LIN']=str((base/'lower_20261215/inputs/kervaire_database.zip').resolve())
sys.path.insert(0,str(base/'lower_20261215/bockstein'))
from cone_d2 import pull
db=pull('C2_AdamsSS_t200.db')
B={0:1};R=defaultdict(dict)
for l in (base/'bockstein_20261214/tail_inputs/exponent/cmp44w14.txt').open():
 k,n,s,i,j,*u=map(int,l.split())
 if u:
  assert u.pop()==k
  w=0
  for a in u:w^=B[a]
 else:w=1<<k
 B[k]=w
 if(n,s)in nfs:R[n,s][i,j]=w
for n,s in sorted(nfs):
 D=R[n,s];I=max((i for i,j in D),default=-1)+1;J=max((j for i,j in D),default=-1)+1
 rs=list(db.execute('select id,base,diff,level from C2_AdamsE2_ss where t-s=? and s=? order by id',(n-4,s-1)))
 print(n,s,'dim',I,J,'columns',[[D.get((i,j),-1) if D.get((i,j),-1)<=1 else '?' for i in range(I)]for j in range(J)],'chart',rs)
# The q-chart basis order agrees with the archived degree-60 calibration.
def col(n,s,j):
 a=R[n,s]
 return sum(a[i,j]<<i for i in range(max(i for i,k in a)+1))
assert [col(60,8,j) for j in range(2)] == [0,1]
assert [col(145,11,j) for j in range(2)] == [0,0]
assert col(144,14,0)==9
q=list(db.execute("select id,base,diff,level from C2_AdamsE2_ss where t-s=140 and s=13"))
assert (4485,'0,3',None,9000) in q
assert [base for _,base,_,level in q if level==2]==[]
assert [col(153,11,j) for j in range(3)] == [1,1,1]
assert [col(152,14,j)for j in range(6)] == [0,0,2,0,0,0]
q=list(db.execute("select id,base,diff,level from C2_AdamsE2_ss where t-s=148 and s=13"))
assert (5302,'1','2',9997) in q
assert [base for _,base,_,level in q if level==2]==[]
sys.argv=[sys.argv[0]]
q2=Path(__file__).with_name('orderfour-early-ordinary-d2-columns.py').resolve()
src=q2.read_text().split('for n,s in [(145,11)',1)[0].replace("Path('../orderfour-90-153-ordinary-w20')","Path('../orderfour-90-153-ordinary-w20').resolve()")
x={};exec(src,x); dx,N=x['dx'],x['N']
assert [dx(145,11,i)for i in (1,2)]==[[frozenset()]*4]*2
assert N[144,14]==1 and all(N[146,s]==0 for s in range(7,10))
print('Degree-145 ordinary bottom rows reach page four under the adopted chart comparison.')
