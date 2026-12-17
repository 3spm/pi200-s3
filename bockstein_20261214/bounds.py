"""Reconcile the filtration charges with the incoming-23 budget."""
import json, subprocess, sys
from inputs import BASE,ROOT,CERT
from family import chart_rows
from d3flags import chart_value
from binary import rank,dot

def read(path):return json.loads(path.read_text())

def check(replay=True):
    if not __debug__: raise RuntimeError('Replays require assertions')
    if replay:
        for src in ['first_cut.py','next_agent/quick31.py','compat_agent/direct.py','right_agent/replay23.py','compat_agent/standalone583.py','audit_agent/portable.py','compat_agent/beta_replay.py','mixed_agent/replay196.py','right_agent/direct694.py','strict_r.py','nonlinear_agent/linked.py','theory_agent/rank_bound.py','theory_agent/transport.py','theory_agent/wide_rank.py']:
            subprocess.run([sys.executable,'-B',src],check=True,cwd=BASE)
    cut=read(CERT/'first_cut.json')
    budget=read(ROOT/'work/sub60/audit/current_budget.json')
    changes=read(ROOT/'higher_comparison_workspace/computation/length_credit.json')
    assert changes['target']==[200,23] and changes['new_global_length']==77
    assert changes['new_global_generators']==74 and cut['upper_L_G']==[76,73]
    rows={r['filtration']:r for r in budget['rows']}
    chart=chart_rows()
    r=chart['201,14']
    assert r['target_B2_is_exact'] and r['target_B2_upper']==[10]
    assert r['source_cycles_exact'] and 8 in r['source_cycles'] and not dot(10,80)
    assert chart_value(r,8,80)==1<<2407
    blocks=budget['generator_block_constraints']
    B,=[r for r in blocks if 17 in r['filtrations']]
    assert B['cap']==14 and B['reason'].startswith('N17 + N18 + C19 >= 2')
    assert rows[17]['residual']==6 and rows[17]['length_cap_before_m19_allocation']==6
    assert rows[17]['in']==1 and not rows[17]['extra_in']
    r=chart['200,31']
    assert r['source_cycles_exact'] and r['source_B2_lower']==[6]
    assert rank(r['source_cycles'])==rank([5,6])==rank(r['source_cycles']+[5,6])==2
    assert chart_value(r,5,32)==1<<2381
    assert rows[31]['residual']==1 and rows[31]['length_cap_before_m19_allocation']==1
    assert all(31 not in b['filtrations']for b in blocks)
    bands=[[v['length'],v['generators']] for v in budget['band_caps']]
    assert bands==[[40,38],[26,24],[9,9],[3,3]]
    trace={}
    def subtract(note,i,l,g):
        bands[i][0]-=l
        bands[i][1]-=g
        L,G=map(sum,zip(*bands))
        trace[note]=[L,G,G,(L-1)//2]
    subtract('in23_prior',1,1,0)
    subtract('cut37',3,1,1)
    subtract('out31',2,1,1)
    subtract('in17',0,1,1)
    assert trace['in17']==[74,71,71,36]
    from family import promoted
    a,z=promoted()
    t=chart['201,20']
    assert t['target_B2_is_exact'] and not t['target_B2_upper']
    for v in read(BASE/'right_agent/second23_rows.json')['xor']:a.add(int(v,16))
    assert [a.reduce(chart_value(t,x,2)) for x in [1,8]]==[1,0]
    assert a.reduce(chart_value(t,8,28))==1
    assert rows[22]['out']==1 and rows[23]['in']==rows[23]['extra_in']==0
    assert 'N22 + C23 >= 2' in blocks[2]['reason']
    subtract('second_in23',1,1,1)
    assert trace['second_in23']==[73,70,70,36]
    links=read(BASE/'nonlinear_agent/linked.json')
    assert links['linked_savings_without_R']==3 and links['linked_savings_with_R']==6
    assert {k for k,v in links['without_R'].items()if v and k.endswith(('.1.1','.1.4'))}=={'201,21.1.4','200,23.1.4','201,23.1.1'}
    subtract('in24_out23_in26',1,3,3)
    assert links['linked_savings_with_direct694']==4 and links['with_direct694']['200,24.1.16']
    subtract('direct_out24',1,1,1)
    assert trace['direct_out24']==[69,66,66,34]
    assert trace['in24_out23_in26']==[70,67,67,34]
    subtract('filtered_R_out21',1,1,1)
    subtract('filtered_R_in27',2,1,1)
    assert trace['filtered_R_in27']==[67,64,64,33]
    ranks=read(BASE/'theory_agent/rank_bound.json')['table']['IN23=2,OUT21=1,OUT23=1']
    assert ranks['cap']==67 and ranks['G0']==38 and ranks['max_b']==31
    split=read(BASE/'theory_agent/split_rank.json')
    assert [split[k]['max_b']for k in ['primary','mixed']]==[31,30]
    tr=read(BASE/'theory_agent/transport.json')
    assert [(tr[k]['k'],tr[k]['G0'],tr[k]['max_b'])for k in ['primary','mixed']]==[(6,36,30),(6,39,29)]
    from joint_bound import run
    joint=run()
    assert bands==[[39,37],[19,18],[7,7],[2,2]]
    assert list(map(sum,zip(*bands)))==joint['upper'][:2]
    result=dict(scope='Subject to the geometric and computational premises of joint_bound.md.',
                order=joint['order'],upper=joint['upper'],lower=[1,1,1,0,1],
                bands=['12-19','20-26','27-36','37+'],caps_L_G=bands,
                successive_L_G={k:v[:2]for k,v in trace.items()},
                excluded=joint['excluded_by_joint_bound'],b_caps_by_length=joint['b_caps_by_length'])
    (CERT/'bounds.json').write_text(json.dumps(result,indent=2)+'\n')
    print(result['order'],result['upper'])
    return result

if __name__=='__main__':check()
