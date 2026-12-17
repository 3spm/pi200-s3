from pathlib import Path
import sys
base=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(base/'inputs/work/secondary'))
from write import Algebra,Res,extract
M=int(sys.argv[1])
A=Algebra(M)
p=base/'primary'
res=Res(A,0,14,3,204).unstable(p)
print(len(res.index),sum(map(len,res.dx.values())))
extract(res,base/f'theory_agent/f{M}.res')
with open(base/f'theory_agent/p{M}.alg','w')as out:
 print(M,0,file=out)
 print(*(len(x)for x in A.base),file=out)
 for d in range(M+1):
  for x in A.base[d]:
   print(0,file=out)
   for e in range(M+1-d):
    for y in A.base[e]:print(A.mul(x,y),0,0,file=out)

