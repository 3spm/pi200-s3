"""Scan stable permanent Hopf monomials acting on the ordinary early rows."""
from pathlib import Path
import contextlib,io,re,sys
sys.path.insert(0,str(Path('work/lower').resolve()))
import stable as S
bas=Path('bounds_20261220/proofs/degrees/rp31.py').resolve()
raw=bas.read_text().split('for n,s,k,want',1)[0]
ns={'__file__':str(bas)}
with contextlib.redirect_stdout(io.StringIO()):exec(raw,ns)
hop,cells=ns['hop'],ns['cells']
def apply(cols,x):
 k=0
 for i,c in enumerate(cols):
  if x>>i&1:k^=c
 return k
def monomial(name,f):
 A=[]
 for tok in name.split():
  v=re.fullmatch(r'h_(\d+)(?:\^(\d+))?',tok)
  if not v:return None
  A.extend([1<<int(v[1])]*int(v[2]or 1))
 return A if len(A)==f else None
counts={(201,12):11,(200,12):8,(199,12):12}
remaining={}
for target,tfil in [(201,12),(201,13),(200,12),(200,13),(199,12),(199,13)]:
 products=[]; other=[]
 for (w,f),ids in S.loc.items():
  if not (1<=f<tfil and 0<w<target-2 and target<=2*(target-w)-2):continue
  n,s=target-w,tfil-f
  if s<1 or not cells(n,s):continue
  for key in ids:
   if S.b[key]['l']!=9000:continue
   name=S.name(key);m=monomial(name,f)
   if m is None:
    other.append((n,s,key,name))
    continue
   assert sum(x-1 for x in m)==w
   vals=[]
   for x in range(len(cells(n,s))):
    q=1<<x;N,F=n,s
    for k in m:
     q=apply(hop(N,F,k),q)
     N+=k-1;F+=1
     if not q:break
    vals.append(q)
   products.append((n,s,key,name,vals))
 hits=[v for v in products if any(v[4])]
 if tfil==12:
  assert len(products)==counts[target,tfil] and not hits and not other
 else:
  left=[]
  for n,f,k,label in other:
   if label.endswith('h_6'):
    # Put the h6 factor first in the stable Ext multiplication.
    assert not cells(n+63,f+1) and not any(hop(n,f,64))
   else:left.append((n,f,k,label))
  remaining[target]=left
 print('target',target,tfil,'tested Hopf monomials',len(products),'hits',hits,'other',other,flush=True)
assert {n:[(a,s,k)for a,s,k,_ in v]for n,v in remaining.items()}=={
 201:[(132,9,565)],200:[(131,9,565)],199:[(130,9,565)]}
assert S.loc[69,4]==[565] and S.b[565]['l']==9000
print('PASS: stable-range filtration-12 scan and the remaining non-Hopf filtration-13 product.')
