"""Test pure primary bottom detectors on actual projective quotients with varied shifts."""
from functools import cache
from pathlib import Path
p=Path(__file__).with_name('orderfour-small-cell-linear.py')
g={}
exec(p.read_text().split("if '--candidate'",1)[0],g)
@cache
def ev(word,e,a):
 for d in reversed(word):
  if d%a or (d//a)&~e:return 0
  e+=d//a
 return 1
def col(n,target,e,a,i):
 C=g['entries'](n,target)
 return sum((sum(ev(w,e,a)for i0,row in enumerate(C)if i>>i0&1 for w in row[j])&1)<<j for j in range(len(C[0])))
for a in (1,2,4):
 H=[]
 for n in range(119,201):
  if (201-n)%a or not g['cells'](n,11):continue
  for e in range(64//a):
   for i in range(1,1<<len(g['cells'](n,11))):
    if col(n,201,e,a,i)!=2:continue
    if not any(col(n,m,e,a,i)for m in range(n+a,201,a)):H.append((n,e,i))
 print(a,len(H),H,flush=True)
