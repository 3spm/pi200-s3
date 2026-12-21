"""One-loop Moore comparison, with a control omitting the Moore component."""
from pathlib import Path
import sys,os,subprocess,tempfile
from functools import reduce
from operator import xor
here=Path(__file__).resolve().parent
if not __debug__:raise RuntimeError('Run with assertions')
src=here.parents[1]/'source/bockstein_20261214/left/full21.res'
alg=here.parent/'projective/power21.alg'
def read(p):
 M={};P={0:1};d=0
 for line in p.read_text().splitlines():
  i,n,s,j,k,*terms=map(int,line.split())
  if not terms:d+=1;e=1<<d
  else:
    assert terms.pop()==i
    e=reduce(xor,(P[x]for x in terms),0)
  assert i not in P and (n,s,j,k)not in M
  P[i]=e;M[n,s,j,k]=e
 return M
def run(td,withMoore,width=12,high=17):
 s=(here/'compare.cc').read_text()
 if not withMoore:
    s=s.replace('if((x.n>=ceilingN','if(x.i>=1000)return; if((x.n>=ceilingN')
 cpp=td/'cmp.cc';cpp.write_text(s)
 exe=td/'cmp';out=td/'coeff'
 subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-I'+str(here.parent/'degrees'),cpp,'-o',exe],check=True)
 subprocess.run([exe,alg,src,src,'203',str(high),str(width),'4','1','185',out],check=True)
 return read(out)
def original():
 with tempfile.TemporaryDirectory()as w:
  td=Path(w)
  A=run(td,False)
  assert A[198,13,1,1]>1
  print('Control leaves the coefficient undetermined')
  M=run(td,True)
  assert M[6,2,0,0]==1
  def value(n,s,j,m):
     return reduce(xor,(r for (k,t,i,b),r in M.items()if (k,t,i)==(n,s,j) and m>>b&1),0)
  assert [(j,i)for (n,s,j,i),r in M.items()if (n,s)==(198,13) and j<1000 and r]==[(1,2)]
  assert M[198,13,1,2]==1
  assert sum(1 for n,s,j,k in M if (n,s)==(198,13) and j<1000)==9
  t=M[198,13,1001,1]
  assert all(r==(t if j==1000+i else 0) for (n,s,j,i),r in M.items()if(n,s)==(198,13)and 1000<=j<2000)
  print('Primary R columns at (198,13) are 0, 0, 2')
  assert value(197,16,1006,64)^value(197,16,2003,64)==t
  assert not any(r for (n,s,j,i),r in M.items()if(n,s,j)==(201,16,3))
  print('The two test coefficients sum to the scalar on the initial top')
if __name__=='__main__':original()
