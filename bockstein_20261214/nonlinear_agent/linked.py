"""Minimal XOR traces for six linked ordinary d3 rank gains.
Indices in each source are zero-based. Supplementary hypotheses are tagged.
"""
from close import *
from source_data import Family
def mask(*idx):return sum(1<<i for i in idx)
def payload(names):
 raw={'promoted':read(PROMOTED+'relations.json')['all_joint_relations_hex']}
 for f in names:
  raw[f]=json.loads((SWARM/(f+'.json')).read_text())['xor']
 return {k:list(map(lambda z:int(z,16),v))for k,v in raw.items()}
def reduce(D):
 allrows=[(f,j,x)for f,r in D.items()for j,x in enumerate(r)]
 piv={}
 for idx,(_,_,x)in enumerate(allrows):
  c=1<<idx
  while x:
   k=x.bit_length()-1
   assert k,(idx,allrows[idx][:2])
   if k not in piv:piv[k]=x,c;break
   a,b=piv[k];x^=a;c^=b
 def prove(v):
  x=v;c=0
  while x:
   k=x.bit_length()-1
   if k not in piv:return None
   a,b=piv[k];x^=a;c^=b
  out=[allrows[j]for j in bits(c)]
  assert v==apply([r for _,_,r in out],(1<<len(out))-1)
  return [[f,j]for f,j,r in out]
 return prove
def charts():
 U=chart_rows()
 qu=[('200,21',1,8,1),('201,21',1,4,1),('200,23',1,4,1),('201,23',1,1,1),('200,24',1,16,1),('201,24',1,4,1),('201,24',4,4,0),('201,24',8,4,0)]
 out={}
 for k,x,h,a in qu:
  r=U[k]
  assert complete(r)and r['target_B2_is_exact']and all(not dot(z,h)for z in r['target_B2_upper'])
  v=Solver(r['source_cycles']).coordinates(x);t=Solver(r['quotient_tests']).coordinates(h)
  out[f'{k}.{x}.{h}']=combine([combine(c,t)for c in decode(r)],v)^a
 return out
def solve(D,queries=None):
 system=reduce(D)
 return {k:system(v)for k,v in (queries or charts()).items()}
def sphere4690():
 C=json.loads((ROOT/'work/continuation/products/chart/S0.js').read_text().split('=',1)[1].strip().rstrip(';'))
 Q=C['bullets'];M0=read('work/sub60/orientation/bottom_map_coupled.json')['maps']
 assert any(a['i']==11197 and a['j']==[11598]and a['r']==3 for a in C['diffs'])
 for i,k,expected in [(11197,'189,20',[1,1<<1110,1<<1111]),(11598,'188,23',[1,0,0])]:
  b=Q[i];assert k==f"{round(b['x'])},{round(b['y'])}"
  out=[combine(c,sum(1<<l for l in b['b']))for c in zip(*M0[k])]
  assert out==expected
 r=matrix_read('M')['189,20']
 assert complete(r)and r['target_B2_is_exact']
 assert r['source_cycles']==[1,2,4,8,16]and r['target_B2_upper']==[4]and r['quotient_tests']==[1,2]
 assert decode(r)==[[1<<4690,1<<4691]]+[[0,0]]*4
 return [mask(0,4690),mask(4691)]
def replay():
 noR=['compatibility_joint','fiber_wide','fiber_sigma','hidden_right','beta','mixed196']
 extras=['r_join','fiber_left']
 D=payload(noR);D['sphere4690']=sphere4690()
 trace=solve(D)
 assert trace['201,21.1.4']and trace['201,23.1.1']and trace['200,23.1.4']
 direct=solve(dict(D,direct694=payload(['direct694'])['direct694']))
 assert direct['200,24.1.16']==[['hidden_right',635],['direct694',0]]
 R=payload(noR+extras)
 full=solve(R)
 assert all(v is not None for v in full.values())
 print('without R',trace)
 print('with R',full)
 F=Family()
 for k in [(200,24,0),(200,24,1),(201,25,0),(201,24,0)]:
  assert all(x in (0,1)for col in F.m[k]for x in col)
 assert F.columns(200,24,0)==[0,16,0,0,0,0]
 assert F.columns(200,24,1)==[0,2,4,4,4,0]
 assert F.h[200,24]==[0]*6 and F.h[200,25]==[0]*3
 assert set(basis(F.columns(201,25,0)))=={32,40}
 assert not any(F.columns(201,24,0))
 for t in [0,1]:assert apply(F.columns(200,24,1),4|t)==4
 target=chart_rows()['201,23'];assert not target['target_B2_upper']
 assert decode(target)[0]==[1<<950,0,0,0]
 assert target['quotient_tests']==[1,2,4,8]
 assert target['source_cycles'][0]==1
 assert rank([4,1])==2
 rows={r['filtration']:r for r in read('work/sub60/audit/current_budget.json')['rows']}
 assert [(rows[s]['out'],rows[s]['in'])for s in (21,23,24,26,27)]==[(1,0),(0,0),(1,1),(0,0),(1,2)]
 out=dict(scope=__doc__,chart_tests={k:list(bits(v))for k,v in charts().items()},without_R=trace,with_direct694=direct,with_R=full,
  previous_ledger=[rows[s]for s in range(21,28)],linked_savings_without_R=2+int(trace['200,23.1.4']is not None),linked_savings_with_direct694=4,linked_savings_with_R=6)
 (HERE/'linked.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':replay()
