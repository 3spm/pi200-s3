import os,sys,contextlib,io
from pathlib import Path
base=Path(__file__).resolve().parent
source=base.parents[1]/'source'
L=source/'lower_20261215'
W=source/'work'
sys.path[:0]=[str(L/'bockstein'),str(W/'baer')]
from primary import Chart
from order_gate import Solve
from ranks import variables
import linmod
db=linmod.db('C2_AdamsSS')
def ss(k,s):
 return list(db.execute('select id,base,diff,level from C2_AdamsE2_ss where t-s=? and s=? order by id',(k,s)))
D=Path.cwd()
U=Chart(3,50,D/'u')
def dim(n,f):return len(U.row(n,f))
def row(n,a=0,b=50):return {f:dim(n,f) for f in range(a,b+1) if dim(n,f)}
def op(n,f,k):return U.op(n,f,k)
sec=Solve(D/'d2.json')
with contextlib.redirect_stdout(io.StringIO()):Q=variables([D/'cmp.txt'])
def d(n,f):
 out=[]
 for i in range(dim(n,f)):
  c=0;exp=[]
  for j in range(dim(n-1,f+2)):
   a=sec.reduce([(n,f,i,0,j)])
   if a and a!={()}:exp.append((j,a))
   if () in a:c|=1<<j
  out.append((c,exp) if exp else c)
 return out
def c(n,f):
 L=Q.get((n,f),{})
 h=len(ss(n-4,f-1))
 x=[]
 for i in range(dim(n,f)):
    r={}
    for j in range(h):
        z=L[j,i]
        while z:
            l=z&-z;r[l.bit_length()-1]=r.get(l.bit_length()-1,0)|(1<<j);z^=l
    x.append(r if any(k for k in r) else r.get(0,0))
 return x
