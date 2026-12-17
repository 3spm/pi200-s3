#!/usr/bin/env python3
"""Linear consequences of genuine d2 square-zero and coefficient square-zero."""
from common import *
from scan_cross_eta import orth
from collections import Counter

def pa(a):return {frozenset()if k==()else frozenset([k])for k in a}
def pm(a,b):
 out=set()
 for x in a:
  for y in b:
   z=x|y
   if z in out:out.remove(z)
   else:out.add(z)
 return out

def run(include_eta=False):
 u,m,J,V=setup();records=[];counts=Counter();nonlinear=[]
 def impose(poly,label,loc):
  counts[label]+=1
  if any(len(v)>1 for v in poly):
   counts[label+'_quadratic']+=1
   return
  row={next(iter(v))if v else ()for v in poly}
  row=J.normal(row)
  if row:
   J.add(row);records.append({'kind':label,'position':loc,'row':sorted(row)})
 def entry(n,s,i,j,op=0):return J.pair('u'if not op else f'uh{op}',n,s,1<<i,1<<j)
 def primary_naturality():
  for n in range(188,203):
   for s in range(12,24):
    for op in [1,2,4,8]:
     if n+op-1>204:continue
     A=u.H(n,s,op);B=u.H(n-1,s+2,op)
     if not A or not B:continue
     for i,a in enumerate(A):
      for j in range(u.D[n+op-2,s+3]):
       row=J.pair('u',n+op-1,s+1,a,1<<j)
       test=sum(((v>>j)&1)<<k for k,v in enumerate(B))
       row^=J.pair('u',n,s,1<<i,test)
       impose(pa(row),'primary_naturality',[n,s,op,i,j])
 def differential_square():
  for n in range(188,203):
   for s in range(12,24):
    A=[[entry(n,s,i,k)for k in range(u.D[n-1,s+2])]for i in range(u.D[n,s])]
    B=[[entry(n-1,s+2,k,j)for j in range(u.D[n-2,s+4])]for k in range(u.D[n-1,s+2])]
    for i,a in enumerate(A):
     for j in range(u.D[n-2,s+4]):
      poly=set()
      for k,x in enumerate(a):poly^=pm(pa(x),pa(B[k][j]))
      impose(poly,'D2square',[n,s,i,j])
 def coefficient_square(op):
  for n in range(188,203):
   for s in range(12,24):
    E=u.H(n,s,op);K=aff(E,0)[1]
    target=n+op-2;middle=n+op-1
    Q=orth(u.H(n-1,s+3,op),u.D[target,s+4])
    E2=u.H(n-1,s+2,op)
    for x in K:
     a=[J.pair('u',n,s,x,1<<i)for i in range(u.D[n-1,s+2])]
     b=[J.pair(f'uh{op}',n,s,x,1<<i)for i in range(u.D[middle,s+2])]
     if op==2:
      carry=sum(((sum((v>>j&1)for i,v in enumerate(E)if x>>i&1)//2)%2)<<j for j in range(u.D[middle,s+1]))
      corr=comb(u.H(middle,s+1,1),carry)
      b=[v^({()}if corr>>i&1 else set())for i,v in enumerate(b)]
     for h in Q:
      poly=set()
      for k,bk in enumerate(b):poly^=pm(pa(bk),pa(J.pair('u',middle,s+2,1<<k,h)))
      for i,ai in enumerate(a):poly^=pm(pa(ai),pa(J.pair(f'uh{op}',n-1,s+2,1<<i,h)))
      if op==2:
       pull=sum(((v&h).bit_count()%2)<<j for j,v in enumerate(u.H(target,s+3,1)))
       for i,ai in enumerate(a):
        for k in range(i+1,len(a)):
         if(E2[i]&E2[k]&pull).bit_count()%2:poly^=pm(pa(ai),pa(a[k]))
      impose(poly,f'coefficient{op}_square',[n,s,x,h])
 for loop in range(3):
  old=len(J.piv);primary_naturality();differential_square();coefficient_square(1)
  if include_eta:coefficient_square(2)
  print('LOOP',loop,'new',len(J.piv)-old,'rank',len(J.piv),flush=True)
  if len(J.piv)==old:break
 queries=[]
 for n in [200,201]:
  for s in range(12,26):
   queries.append({'position':[n,s],'D2':cols(J,'u',u,n,s)})
 ans={'include_eta':include_eta,'counts':dict(counts),'new_relations':records,'queries':queries}
 (HERE/('square_closure_eta.json'if include_eta else'square_closure.json')).write_text(json.dumps(ans,indent=2)+'\n')
 print('TOTAL',len(records),dict(counts),flush=True)
 for q in queries:
  if q['position'][0]==200:print(q,flush=True)
 return u,m,J,V,ans

if __name__=='__main__':run('--eta'in sys.argv)
