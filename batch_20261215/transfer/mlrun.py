import sys
import jumpcones as jc
cl=jc.c.closure
jc.c.closure=lambda M:cl(M,[64^int(sys.argv[1])])
from moorer import *
useR()
commute('../../bockstein_20261214/left/e16.txt.c.gz',1,1)
commute('../../bockstein_20261214/left/n16.txt.c.gz',3,2)
report()
for s in range(13,22):
 k=1,201,s;print(s,'d2cols',compose(P.raw(1,200,s+2)[0],evaluate(t.m[k],1)))
