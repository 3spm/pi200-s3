"""Detect every genuine (nu,eta) lift at the primary BK symbol in degree 200."""
from pathlib import Path
import json
from verify_matrices import comp,prods,here
from primary import Chart
from chart import data,name

def verify():
 u=Chart(3,12,here/'../../work/wide')
 def dims(n):
  return [len(u.row(n,s)) for s in range(13)]
 for n,c in [(131,9),(133,11),(135,10),(200,11),(201,12)]:
  assert dims(n)[:c]==[0]*c and dims(n)[c]>0
 assert dims(131)[9]==1 and dims(200)[12]==2
 assert u.op(200,11,1)==[0]
 assert u.op(131,9,2)==u.op(131,9,4)==[0]
 assert u.op(136,10,2)==[4,0] and u.op(137,11,64)==[0,0,0]
 h=comp(u.op(137,11,64),u.op(136,10,2))
 assert h==[0,0]
 j=data()
 def entries(n,s):
  return {i:[name(j,b['i0']+a) for a in b['b']] for i,b in enumerate(j['bullets']) if (round(b['x']),round(b['y']))==(n,s)}
 def arrow(i,t):
  return any(p['p']==[t] for p in j['prods'].get(str(i),[]))
 for n in [65,67,69]:
  assert all(not entries(n,s) for s in range(3))
 assert all(not entries(67,s) for s in range(5))
 assert all(not entries(n,s) for n in [66,68,70] for s in range(2))
 assert entries(65,3)=={457:['h_1^2 h_6'],458:['h_2 h_5^2']}
 assert entries(66,2)=={456:['h_2 h_6']}
 assert entries(69,3)=={535:['h_2^2 h_6']} and arrow(456,535)
 assert entries(68,4)=={536:['d_2']} and not arrow(457,536) and not arrow(458,536)
 assert not entries(4,2)
 assert entries(64,2)=={418:['h_1 h_6']} and arrow(418,457)
 C=prods(here/'c4',131,9,1,69,3)
 assert C==[3,0]
 Csmall=prods(here/'detect_nu',131,9,1,69,3)
 W=prods(here/'detect_W',131,9,1,69,3)
 assert Csmall==C and len(W)==2 and set(W)<=set([0,3]) and 3 in W
 return dict(input='actual A:S131 to S3 with symbol 1 in filtration 9, A nu = A eta = 0',
    degree=200,filtration=12,U200_11_times_2=u.op(200,11,1),
    source_filtration_starts={str(n):next(i for i,t in enumerate(dims(n)) if t)for n in [131,133,135]},
    A_times_eta=u.op(131,9,2),A_times_nu=u.op(131,9,4),
    stable_target_top_basis={str(k):v[0] for k,v in entries(65,3).items()},
    nu_66_2_to_69_3=[456,535],eta_64_2_to_65_3=[418,457],
    right_64_2_on_U3_136_10=h,
    raw_cone_columns=Csmall,raw_joint_columns=W,
    output_by_pinch={'h_1^2 h_6':0,'h_2 h_5^2':3},
    incoming_dimensions_201_f0_to_10=dims(201)[:11],detected_mask=3,
    interpretation='For any genuine extensions and lifts with pinch (y,-gamma) as in nu65.md, the composite is nonzero and has precisely this symbol.')
if __name__=='__main__':
 print(json.dumps(verify(),indent=1))
