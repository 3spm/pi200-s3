"""Use the ordinary boundary dimensions inside the cutoff-13 calculation."""
from bshort import *
from verify import R,fixed
from actions import Actions
from itertools import product
from collections import defaultdict
from binary import rows
import csv

def matrixcheck():
    rr=R(m)
    assert u.dim[201,12]==2
    assert [u.dim[200,s] for s in range(12,18)]==[2,6,7,9,4,7]
    assert [u.dim[201,s] for s in range(13,18)]==[6,7,5,5,3]
    assert fixed(u.m[201,13,0])==[0]*6
    assert fixed(u.m[201,14,0])==[0]*4+[4,0,0]
    assert fixed(u.m[201,15,0])==[10,0,0,0,0]
    assert fixed(rr.mat(201,13))==[16,16,4,0,0,0]
    assert fixed(rr.mat(201,14))==[67,56,0,0,0,0,0]
    P=Actions(m)
    C=lambda s:compose(P.get('coextension',199,s),m.j(200,s))
    assert rows(C(16),3)[2]==1
    assert fixed(rr.mat(200,17))==[11,4,0,4,12,4,8]
    K=[4,10,34]
    Y=fixed(rr.mat(200,17))
    T=[(v & ~8) | (dot(w,128)<<4)for v,w in zip(Y,C(17))]
    assert rank(T)==3 and not any(compose(T,K)) and not any(compose(Y,K))
    assert dot(C(17)[4]^C(17)[5]^C(17)[6],128)==1
    assert not any(fixed(u.m[200,17,0]))
    assert u.dim[200,16]-1-1==2
    assert u.dim[200,17]-rank(T)-1-2==1
    assert all(not any(col[:8])for col in u.m[200,13,1])
    assert not any(u.h[200,13]+u.h[200,15])
    assert set(u.h[200,14])=={0,256}
    # At most the outer 12 contribution and the inner 15,16,17 slots.
    assert 30-(1+1+2+1)==25
    assert 25+(1+17-2+3-1-2-2)==39
    # The earlier cut at 14 has G coefficient 41 after transfer.
    d=json.loads((here.parent/'driver/split_joint.json').read_text())
    assert d['mixed']['max_H']==91 and 2*67-91==43
    assert sum(json.loads((here/'result.json').read_text())['test_costs'].values())==2
    return {'prefix_length':30,'through_17':39,'through_18':41}

def joint_projection(ref):
    # Adding 3-h tests at 32,34,37 can use one of the J rebates.
    caps=json.loads((ROOT/'work/sub60/audit/current_budget.json').read_text())
    rows={x['filtration']:x['length_cap_before_m19_allocation']for x in caps['rows']}
    assert rows[32]==rows[34]==1
    assert [x['t'] for x in json.loads((here/'bthird.json').read_text())]==[22,32,34,37]
    table=[]
    for h in range(4):
        # rho=7 is the most permissive choice.
        pairs=set()
        for p,k,J in product(range(3),range(21),range(4)):
            I=p+k
            for O in range(J,62-I):
                L=64-I-O
                low=max(3,10-I-J)
                g=max(39-p+2*J,41-I-min(k,4)+2*J,44-h-I-min(k,4)+J)-2*O
                for b in range(max(0,L-61),min((L-low)//2,L-g)+1):
                    a=L-2*b
                    assert 6*b<=153+h-J and a+3*b<=84+h
                    pairs.add((a,b))
        assert pairs<=ref and (h==3 or max(b for a,b in pairs)<26)
        table.append(dict(h=h,count=len(pairs),b_max=max(b for a,b in pairs),
                          H_max=max(a+3*b for a,b in pairs)))
    assert pairs==ref
    return table

def endpoints():
    ref={(int(r['a']),int(r['b'])) for r in csv.DictReader((base/'outputs/Pi200-transfer-allowed.csv').open())}
    assert len(ref)==960
    # K = I13+...+I16. Overestimate by all K up to the row capacities.
    cap=sum(u.dim[201,s]for s in range(13,17))-3
    assert cap==20
    result=[]
    for rho in range(8):
        pairs=set()
        top=[]
        for p,K,J in product(range(3),range(cap+1),range(4)):
            I=p+K
            for O in range(J,62-I):
                L=64-I-O
                low=max(3,10-I-J)
                Glo=max(39-p,48-rho-I-min(4,K))-2*O+2*J
                for b in range(max(0,L-61),min((L-low)//2,L-Glo)+1):
                    a=L-2*b
                    assert 3*b<=min(79-K,70+rho+min(4,K))-J
                    assert 6*b<=149+rho-2*J
                    assert 3*b-a<=71
                    pairs.add((a,b))
                    if b==26:top.append(dict(a=a,p=p,K=K,J=J,O=O))
        assert pairs<=ref
        result.append(dict(rho=rho,count=len(pairs),b_max=max(b for a,b in pairs),
                         min_a_at_25=min((a for a,b in pairs if b==25),default=None),
                         H_max=max(a+3*b for a,b in pairs),b26=top))
        if rho<7:assert not top
        else:
            assert top==[dict(a=9-p,p=p,K=1,J=0,O=2)for p in range(3)]
            assert pairs=={(a,b)for a,b in ref if 3*b-a<=71}
    ans=dict(ranks=matrixcheck(),bounds_by_h=joint_projection(pairs),bounds_by_rho=result,before=len(ref),after=len(pairs),
             removed=sorted(ref-pairs))
    def format_pairs(x):
        return 'a,b,a+b,a+2b,a+3b\n'+''.join(f'{a},{b},{a+b},{a+2*b},{a+3*b}\n'for b,a in sorted((b,a)for a,b in x))
    print('PASS',ans['before'],'->',ans['after'],'pairs. New exclusions',ans['removed'])
    print('b,counts for rho=0..7',[(v['b_max'],v['count'])for v in result])
    out=base/'outputs'
    for path,data in [(here/'bend.json',json.dumps(ans,indent=2)+'\n'),
                      (out/'Pi200-b-allowed.csv',format_pairs(pairs)),
                      (out/'Pi200-b-excluded.csv',format_pairs(ref-pairs))]:
        if '--write' in sys.argv:path.write_text(data)
        assert data==path.read_text(),path
if __name__=='__main__':endpoints()
