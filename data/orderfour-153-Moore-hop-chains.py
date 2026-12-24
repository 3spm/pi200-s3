"""Find possible leading symbols from short Moore Hopf coextension chains."""
from itertools import product
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
P=Path('bounds_20261220/proofs/degrees/rp31.py').resolve()
g={'__file__':str(P)}
with redirect_stdout(StringIO()):exec(P.read_text().split('for n,s,k,want',1)[0],g)
C,H=g['cells'],g['hop']
def apply(a,x):
 b=0
 for i,v in enumerate(a):
  if x>>i&1:b^=v
 return b
def span(a):return {__import__('functools').reduce(int.__xor__,(v for i,v in enumerate(a)if x>>i&1),0)for x in range(1<<len(a))}
for target in (145,153):
 for l in range(1,5):
  for chain in product((2,4,8,16,32,64),repeat=l):
   n=target-sum(x-1 for x in chain);s=11-l
   if not(3<=n and C(n,s)):continue
   # Remain in the stable range of the corresponding Hopf representative.
   q=[1<<i for i in range(len(C(n,s)))];N=n;F=s
   for k in chain:
    if k>=N:break
    q=[apply(H(N,F,k),x)for x in q]
    N+=k-1;F+=1
    if not any(q):break
   if N==target and (6 if target==153 else 1) in span(q):print(target,n,s,chain,q)
