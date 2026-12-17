"""Finite primary-matrix and stable-operation check for the proposed x61.
Run in this directory after generating cert3 with allres.cpp. Uses Python 3.9+.
"""
from collections import Counter,defaultdict
from functools import lru_cache
from pathlib import Path
from math import comb
import json
root=Path(__file__).resolve().parent
def toggle(y,x):
 if x in y:y.remove(x)
 else:y.add(x)
@lru_cache(None)
def adem(w):
 for i,(a,b) in enumerate(zip(w,w[1:])):
  if a<2*b:
   y=set()
   for j in range(0,1+a//2):
    if comb(b-j-1,a-2*j)%2:
     y.symmetric_difference_update(adem(w[:i]+(a+b-j,)+(j,)*(j!=0)+w[i+2:]))
   return frozenset(y)
 return frozenset({w})
def product_sum(pairs):
 out=set()
 for v,w in pairs:out.symmetric_difference_update(adem(v+w))
 return sorted(out)
def get_data():
 D=Counter(); M=defaultdict(list)
 for line in (root/'cert3/log').read_text().splitlines():
  s,t,d,*_=map(int,line.split())
  if d>=0:
   assert (t-s,s) not in D
   D[t-s,s]=d
 b=[(0,3,0)]
 for f in range(1,28):
  c=[]; cc=Counter()
  for line in (root/f'cert3/sq{f}.txt').read_text().splitlines():
   a,u,i,*q=line.split();m=int(u)-f
   assert int(a)==f and int(i)==len(c)
   j=cc[m];cc[m]+=1
   z=(f,m,j);c.append(z)
   for term in q:
    k,*w=map(int,term.split('/'))
    x=b[k]
    assert sum(w)==f+m-x[0]-x[1]
    assert all(i>=2*j for i,j in zip(w,w[1:]))
    assert w[0]-sum(w[1:])<=x[0]+x[1]
    M[z].append((x,tuple(w)))
  assert all(cc[n]==D[n,f] for n in range(3,70))
  b=c
 return D,M
def conditional131():
 # The project-wide run is only used for the conditional next step.
 run=root.parents[1]/'work'/'run'
 dim={}
 for line in (run/'rows0-11.txt').read_text().splitlines():
  f,t,d,*_=map(int,line.split())
  if d>=0:dim[t-f,f]=d
 assert all(dim[131,f]==dim[132,f]==0 for f in range(9))
 assert dim[131,9]==dim[132,9]==1
 def row(f,n):
  matches=[l.split()for l in (run/f'sq{f}.txt').read_text().splitlines()if int(l.split()[1])==n+f]
  assert len(matches)==1
  return matches[0]
 i=row(8,68)[2];r=row(9,131)
 assert r[3:].count(i+'/64')==1
 return {'input_generator_index':int(i),'output_generator_index':int(r[2]),'Sq64':1,'min_filtration_131_132':[9,9]}
def run():
 D,M=get_data()
 def rows(n,k):return [[s,D[n,s]]for s in range(k+1)if D[n,s]]
 expect={26:(27,[[6,1],[9,1]]),27:(5,[[5,1]]),28:(5,[[5,1]]),29:(5,[]),30:(6,[[6,1]]),
         54:(8,[]),55:(8,[]),58:(7,[[7,1]]),61:(9,[[7,1],[8,1],[9,2]]),62:(7,[[7,1]]),68:(8,[[8,1]]),69:(8,[[8,1]])}
 for n,(s,r)in expect.items():assert rows(n,s)==r,(n,rows(n,s))
 def primary(n,f,r):
  return [[sum(1 for a,b in M[(f+1,n+r-1,k)] if a==(f,n,j) and b==(r,))%2
           for k in range(D[n+r-1,f+1])] for j in range(D[n,f])]
 hopf=[(27,5,4,1),(30,6,32,1),(61,7,8,1),(61,7,1,0)]
 for n,f,r,h in hopf:assert primary(n,f,r)==[[h]]
 corrections={27:[((4,),(32,)),((2,),(34,)),((34,),(2,))],
              28:[((1,),(34,)),((2,),(33,)),((34,),(1,))]}
 target=(7,61,0); relations={}
 for k in (27,28):
  first=sorted((e[1],w)for e in M if e[0]==6 for t,w in M[e]if t==(5,k,0))
  assert all(m>=28 for m,w in first)
  if k==27:assert all(w!=(1,)for m,w in first)
  pairs=[(e[1],v,w)for e,v in M[target]for t,w in M[e] if t==(5,k,0)]
  raw=[(v,w) for m,v,w in pairs]
  add=corrections[k]
  assert product_sum(raw)==[(63-k,)]
  assert not product_sum(raw+add)
  # The outer-unstable Sq^34 is added once to the shared middle
  # factor K30. All other additions have unstable-zero inner maps.
  assert [(m,w) for m,w in first if m==28]==[(28,(29-k,))]
  assert add[-1]==((34,),(29-k,))
  assert all(w[0]>k+1 for v,w in add[:-1])
  # The first column has degree 28 and the second 29 on BS^3.
  # In C(v) they hit the new degree 32 and 33 cells only by Sq^4.
  # In C(w4) only Sq^32 on the bottom hits the last cell.
  hit=sum(v==(32,) and w==(4,)for v,w in raw+add)%2
  assert hit==int(k==27)
  relations[str(k)]={'first_terms':first,'paths':pairs,'stable_remainder':product_sum(raw),
                     'added_terms':add,'corrected_remainder':product_sum(raw+add),'pairing':hit}
 return {'dimensions_and_cutoffs':expect,'primary_arrows_n_f_q_value':hopf,
         'paths_format':['intermediate_absolute_degree_on_S3','outer_Sq_word','inner_Sq_word'],
         'relations':relations,'secondary_value_for_either_top_coordinate':1,
         'conditional_131':conditional131(), 'order_two_decided_by_this_primary_test':False}
if __name__=='__main__':print(json.dumps(run(),indent=1))
