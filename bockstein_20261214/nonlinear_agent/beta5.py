"""Fifth page upper caps from the ordinary n27 and m33 ranks."""
from close import *
from page4_uniform import constrained,DEEP,local,points,group_ranges
from inputs import CERT
from moore import symbols as support
from binary import compose
def chart():
 U=matrix_read('U');M0=matrix_read('M')
 N=read('work/newlemma/nonlinear/nu_product_refinement.json')['rows']
 def cols(k):
  C=decode(N[k]);assert not support(C)
  return evaluate(C,1)
 assert cols('200,27')==[0,16,0,0,0,0,4]
 assert apply(cols('201,29'),8)==1
 r=U['201,29']
 assert 8 in r['source_cycles']and r['target_B2_is_exact']and not any(decode(r)[r['source_cycles'].index(8)])
 r=U['201,30'];assert complete(r)and r['target_B2_is_exact']and r['target_B2_upper']==[32,64]and not any(map(any,decode(r)))
 r=M0['197,29'];assert complete(r)and r['target_B2_is_exact']and r['target_B2_upper']==[16,128]
 for h in [8,256]:
  assert not any(c[r['quotient_tests'].index(h)]for c in decode(r))
 v=cols('200,33');assert v==[176,144,4,8,464,128,16,256]
 # m33 via bottom inclusion, pulled from tests 8 and 256.
 assert [x for x in [2,8,10,128,130,136,138]if apply(v,x)&264==8]==[8,10]
def losses(m):
 cases={}
 for s in [27,33]:
  mask,_=local(m,s)
  for n,f in [(199,s),(200,s),(200,s-2),(201,s-2)]:
   mask |= support(m.differential(n,f))|support(m.data.m[n,f,0])
  for point in points(mask):
   p=m.at(point);v=p.u(200,s);K=basis(p.k(200,s));J=kernel(p.j(200,s))
   assert not J
   if s==27:
    assert len(K)==len(v)==4 and rank(p.beta(200,s))==4
    assert not any(x&1 for x in v.boundaries)
    assert rank([v.project(x)for x in [2,64]])==2
   else:
    assert len(K)==2 and len(v)==3 and rank(p.beta(200,s))==2
    assert len(v.boundaries)==2 and rank(v.boundaries+[32,64])==2
    assert rank(K+[v.project(x)for x in [8,10]])==2
    assert v.project(8) and v.project(10)
  cases[s]=1<<mask.bit_count()
 return cases
def check():
 chart()
 m,_=constrained(DEEP)
 out={'local_cases':losses(m),'premises':['E4 caps','n27 outgoing rank at least 2 through d4','m33 stable d4 test 8 one and 256 zero']}
 initial={s:local(m,s)for s in range(12,106)}
 for use_R in (False,True):
  d=json.loads((CERT/('page4_uniform_R.json'if use_R else 'page4_uniform.json')).read_text())
  rows={r['s']:r for r in d['rows']}
  tables={}
  for s,(mask,table)in initial.items():
   cap=rows[s]['E4_range'][1]
   if s==27:
    assert cap==3-int(use_R)
    cap=1-int(use_R)
   if s==33:
    assert cap==2
    cap=1
   tables[s]=mask,{p:(a,i,r,min(r,cap))for p,(a,i,r,h) in table.items()}
  groups={}
  for k,g in d['groups'].items():
   lo,hi=map(int,k.split('-'));u=group_ranges(tables,range(lo,hi+1))['ranges'][3][1]
   assert u==g['E4'][1]-2*int(lo<=27<=hi)-int(lo<=33<=hi)
   groups[k]=u
  out['R'if use_R else 'direct']=groups
 print(out,flush=True)
 (HERE/'beta5.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':check()
