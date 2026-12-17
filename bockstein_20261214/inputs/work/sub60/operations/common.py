from pathlib import Path
import sys,json
HERE=Path(__file__).resolve().parent;WORK=HERE.parents[1]
sys.path[:0]=[str(WORK/'continuation/three_cell'),str(WORK/'thirdpage'),str(WORK/'secondary'),str(WORK/'baer')]
from probe import Primary,aff,basis,comb,fmt
from joint import Joint
from kappa import Product,Resolution
from milnor import Algebra
from ranks import variables

def load_hidden(J,tag,path):
 for eq in json.loads(path.read_text()):
  row=set()
  for v in eq:
   if v is None:k=()
   else:
    (m,t,j),(n,s,i)=v;d=m+1-n
    assert t==s+2 and d in(0,1,2)
    k=(tag if not d else f'{tag}h{d}',n,s,i,j)
   row^={k}
  J.add(row)

def setup(low=True):
 u=Primary(WORK/'prime2/w27.res'if low else WORK/'prime2/wid35.res');m=Primary(WORK/'lower/m200.res');J=Joint()
 for s in range(19,49):J.load('u',WORK/f'secondary/q{s}.json')
 for s in(22,25,27,30,35):J.load('u',WORK/f'prime2/w{s}.json')
 load_hidden(J,'u',WORK/'bound_improvement/closure/u_hidden35.json')
 if (HERE/'u_low27_hidden18.json').exists():load_hidden(J,'u',HERE/'u_low27_hidden18.json')
 if (HERE/'u_low27_hidden28.json').exists():load_hidden(J,'u',HERE/'u_low27_hidden28.json')
 load_hidden(J,'m',WORK/'bound_improvement/closure/m_hidden37.json')
 V=variables([WORK/'bound_improvement/ledger/local_nu_baseline18.txt'])
 return u,m,J,V

def column(J,tag,n,s,x,dim):
 vs=[fmt(J.pair(tag,n,s,x,1<<j))for j in range(dim)]
 return sum(v<<j for j,v in enumerate(vs))if all(isinstance(v,int)for v in vs)else vs

def cols(J,tag,p,n,s,r=0):return[column(J,tag if r==0 else f'{tag}h{r}',n,s,1<<i,p.D[n-1+r,s+2])for i in range(p.D[n,s])]

def nu(V,m,u,n,s):
 vs=[[V[n,s][j,i]for j in range(m.D[n-4,s-1])]for i in range(u.D[n,s])]
 return[sum(v<<j for j,v in enumerate(c))if all(v in(0,1)for v in c)else c for c in vs]

class RightProduct(Product):
 def __init__(self,path):
  self.A=Algebra(28);self.S=Resolution(WORK/'continuation/products/medium_sphere.res');self.M=Resolution(path,lo=140)
