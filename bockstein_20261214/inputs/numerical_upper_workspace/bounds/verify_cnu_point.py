#!/usr/bin/env python3
"""Independent pointwise replay; no import from the Boolean producer."""
import argparse,hashlib,json
from collections import Counter
from pathlib import Path
HERE=Path(__file__).resolve().parent
BASE=HERE.parents[1]
WORK=BASE/'upper_merged_workspace'/'work'
CAPS={'200,25':1,'200,27':2,'200,29':1,'200,30':1,
      '201,19':1,'201,24':1,'201,25':2,'201,27':2,'201,29':1}
def dot(a,b):return(a&b).bit_count()&1
def image(C,x):
    ans=0
    for i,c in enumerate(C):
        if x>>i&1:ans^=c
    return ans
def quotient(Q,x):return sum(dot(q,x)<<i for i,q in enumerate(Q))
def eliminate(C):
    piv={};ker=[]
    for i,v in enumerate(C):
        x=1<<i
        while v:
            k=v.bit_length()-1
            if k in piv:v^=piv[k][0];x^=piv[k][1]
            else:piv[k]=(v,x);break
        if not v:ker.append(x)
    def split(v):
        x=rem=0
        while v:
            k=v.bit_length()-1
            if k in piv:v^=piv[k][0];x^=piv[k][1]
            else:rem^=1<<k;v^=1<<k
        return x,rem
    return split,ker,len(piv)
def rank(C):return eliminate(C)[2]
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--point',type=Path,default=HERE/'cnu284_point.json')
    ap.add_argument('--relations',type=Path,default=BASE/'numerical_upper_workspace/crossed_nu/project_dual_width18.json')
    ap.add_argument('--tag',default='cnu284')
    args=ap.parse_args();point=json.loads(args.point.read_text());t=int(point['assignment_hex'],16)
    assert t&1 and t.bit_length()<=6383
    relations=json.loads(args.relations.read_text())
    key=next(k for k in('all_joint_relations_hex','joint_relations_hex','all_relations_hex')if k in relations)
    rel=[int(x,16)for x in relations[key]]
    assert all(not dot(x,t)for x in rel)
    assert hashlib.sha256(args.relations.read_bytes()).hexdigest()==point['relations_sha256']
    paths={'U':WORK/'sub60/operations/d3_joint_solution.json','M':WORK/'sub60/moore_d3/solution_joint.json'}
    objects={k:json.loads(p.read_text())for k,p in paths.items()}
    assert objects['U']['free_parameter_names']==objects['M']['free_parameter_names']
    assert len(objects['U']['free_parameter_names'])==6382
    data={k:o['rows']for k,o in objects.items()}
    values={tag:{key:[sum(dot(int(a,16),t)<<j for j,a in enumerate(c))for c in r['columns_hex']]for key,r in rows.items()}for tag,rows in data.items()}
    budget_path=WORK/'newlemma/product_family/joint_rank_budget.json'
    budget=json.loads(budget_path.read_text())
    assert all(not dot(int(z,16),t)for z in budget['conditional_no_extra_constraints_hex'])
    for n,s in budget['conditionally_zero_rows']:assert not any(values['U'].get(f'{n},{s}',[]))
    caps={k:rank(values['U'][k])for k in CAPS}
    assert all(caps[k]<=CAPS[k]for k in CAPS)
    ors=[[t>>a&1,t>>b&1]for a,b in((3128,3129),(3362,3363))]
    assert all(any(v)for v in ors)
    counts=Counter();failed=[]
    for tag,rows in data.items():
        for k,r in rows.items():
            mid=','.join(map(str,r['target']))
            if mid not in rows:counts['missing_middle_'+tag]+=1;continue
            nxt=rows[mid];K=nxt['source_cycles'];B=r['target_B2_upper'];Q=r['quotient_tests']
            complete=nxt.get('source_cycle_domain_complete',nxt.get('source_cycles_exact',False))
            ks=eliminate(K)[0];inside=all(not ks(b)[1]for b in B)
            if not(complete or inside):
                assert not nxt['quotient_tests'],(tag,k,'unverified_nontrivial_pair')
                counts['tautological_'+tag]+=1;continue
            J=[quotient(Q,x)for x in K];split,ker,_=eliminate(J)
            A=values[tag][k];D=values[tag][mid]
            lifted=[split(v)for v in A]
            R=[rem for x,rem in lifted];E=[image(D,x)for x,rem in lifted]
            ambiguity=[image(D,x)for x in ker]
            if complete:assert not any(R),(tag,k,'cycle_image')
            if r['target_B2_is_exact']:assert not any(ambiguity),(tag,k,'boundary_factor')
            shift=len(Q)
            block=[a|(e<<shift)for a,e in zip(R,E)]+[v<<shift for v in ambiguity]
            lhs,rhs=rank(block),rank(R)+rank(ambiguity)
            if lhs!=rhs:failed.append({'tag':tag,'source':k,'lhs':lhs,'rhs':rhs})
            counts['rank_criterion_'+tag]+=1
    q=data['U']['201,24'];h,rem=eliminate(q['quotient_tests'])[0](1);assert not rem
    lift=eliminate(q['source_cycles'])[0]
    q2=[]
    for x in(4,8):
        c,rem=lift(x);assert not rem
        q2.append(dot(h,image(values['U']['201,24'],c)))
    assert any(q2)
    qflat=sum(v<<(i*len(q['quotient_tests']))for i,v in enumerate(values['U']['201,24']))
    assert qflat==point['Q2_matrix_flat']
    out={'passed':not failed,'scope':__doc__,'point_sha256':hashlib.sha256(args.point.read_bytes()).hexdigest(),
         'relations_sha256':point['relations_sha256'],'relation_rank':rank(rel),'OR_values':ors,
         'all_uncharged_endpoint_zeros':True,'endpoint_ranks':caps,'Q2_values':q2,
         'pairs_per_witness':dict(counts),'rank_criterion_failures':failed,
         'finite_necessary_system_only':True,'new_numerical_loss':False,
         'input_sha256':{str(p.relative_to(WORK)):hashlib.sha256(p.read_bytes()).hexdigest()for p in list(paths.values())+[budget_path]}}
    (HERE/f'{args.tag}_independent_replay.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items()if k!='input_sha256'},indent=2))
    assert not failed
if __name__=='__main__':main()
