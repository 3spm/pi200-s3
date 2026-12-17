from pathlib import Path
from order_gate import Solve
from certify61 import get_data
import sys,json
root=Path(__file__).resolve().parent
def test(name):
 A=Solve(name+'.json')
 D,M=get_data()
 def entries(n,s,h):
  return [A.reduce([(n,s,i,h,j)]) for i in range(D[n,s])for j in range(D[n-1+h,s+2])]
 def arrow(n,s,r):
  return [sum(1<<k for k in range(D[n+r-1,s+1])if ((s,n,i),(r,))in M[s+1,n+r-1,k])for i in range(D[n,s])]
 def row(n,s):return [D[n,j]for j in range(s+1)]
 req=[(61,7,1),(58,7,0),(62,7,0),(65,9,0)]
 sec=[]
 for n,s,h in req:
  a=entries(n,s,h)
  assert a and not any(a),(n,s,h,a)
  sec.append([n,s,h,len(a),[0 for _ in a]])
 pri=[(61,7,1,0),(61,8,1,0),(61,10,4,1),(62,7,4,1),(58,7,8,2),(57,10,8,0),(61,12,8,0),(61,13,8,0)]
 for n,s,r,b in pri:assert arrow(n,s,r)==[b],(n,s,r,arrow(n,s,r))
 assert arrow(58,11,4)==[1,0] and D[57,13]==0
 assert D[57,14]==1 and D[60,15]==1 and D[68,15]==2
 mu=[ [w for t,w in M[s,n,i] if t==(14,57,0)] for n,s,i in ((60,15,0),(68,15,0),(68,15,1))]
 assert mu==[[],[(11,1)],[]]
 assert D[41,9]==D[61,13]==1 and D[40,11]==D[40,12]==0
 stable={(a,b):d for a,b,d in (map(int,l.split()) for l in open(root/'g61.dims'))}
 assert all(not stable[a,b]for a in range(1,4) for b in (20,28))
 assert stable[4,20]==1
 assert '41 9 0 4 28' in (root/'g61.cov').read_text().splitlines()
 assert (root/'g61.prod').read_text().splitlines().count('41 9 0 20 4 0 0')==1
 assert arrow(61,14,8)==[0,0]
 assert row(65,8)==[0]*8+[2] and D[64,11]==1 and D[61,11]==0
 return {'secondary_band':name,'affine_rank':len(A.p),
         'sec_n_s_operation_degree_entry_count_values':sec,
         'primary_n_s_sq_degree_output_mask':pri,
         'dims_U65_through_8':row(65,8),'dims_U64_11_U61_11':[D[64,11],D[61,11]],
         'nu_from_58_11':arrow(58,11,4),'U57_13':D[57,13],
         'paths_from_57_14_into_U60_15_and_U68_15':mu,
         'g_product':[41,9,0,20,4,0,0],'Sq8_on_U61_14':[0,0],
         'lower_filtration_of_doubles':{'61':12,'68':16}}
if __name__=='__main__':print(json.dumps(test(sys.argv[1]),indent=1))
