"""Export the universal operations and the finite resolution slice to the sparse solver."""
from resolution import *
from time import perf_counter
def export(A,prefix):
 A.test()
 with open(prefix+'.alg','w') as o:
  put=lambda *x:print(*x,file=o)
  put(A.M,len(A.kl))
  put(*[len(b) for b in A.base])
  put(*[d for k,l,d in A.kl])
  for d in range(A.M+1):
   for x in A.base[d]:
    put(*[A.correction(x,u) if A.corr_deg(u)+d<=A.M else 0 for u in range(-1,len(A.kl))])
    for e in range(A.M-d+1):
     for y in A.base[e]:
      z=A.ycomponent(x,y)
      put(A.mul(x,y),A.two.get((x,y),0),len(z),*(v for u,w in z for v in (u,w)))
def extract(R,file):
 with open(file,'w') as o:
  print(R.low,R.high,R.stemlo,R.stemhi,len(R.index),file=o)
  for x,i in R.index.items():
   dx=R.dx[x]
   print(*x,len(dx),*(w for g,z in dx.items() for w in (R.index[g],z)),file=o)
if __name__=='__main__':
 p=sys.argv[1];M=int(sys.argv[2]);prefix=sys.argv[7];stem='power'+str(M)
 A=Algebra(M)
 if not Path(stem+'.alg').exists():export(A,stem)
 R=Res(A,*map(int,sys.argv[3:7]))
 if p.endswith('.csv'):R.lin(p)
 else:R.unstable(Path(p))
 extract(R,prefix+'.res')
 print('written',prefix,len(R.index),sum(map(len,R.dx.values())))
