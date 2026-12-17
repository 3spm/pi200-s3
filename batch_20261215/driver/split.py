"""Batch tests of split rank in degree 200. Run without -O."""
from pathlib import Path
import sys, json
from itertools import product
if not __debug__: raise RuntimeError("Assertions required")
BASE=Path(__file__).resolve().parents[2]
OLD=BASE/'bockstein_20261214'
LOW=BASE/'lower_20261215'
sys.path[:0]=[str(OLD),str(OLD/'theory_agent'),str(LOW/'root/scale')]
from binary import rank,apply,dot,compose,units
from family import constrained
from inputs import CERT
from r_join import R
from actions import Actions
from split_rank import fixed
import selection

from batch import test, quotient, cut, uniform_loss, exact_lift

def ledger(k,g0,L0=67,with17=False):
    rows=[]
    for I in range(L0+1):
        for O in range(L0+1-I):
            for J in range(O+1 if with17 else 1):
                L=L0-I-O
                lo=max(3,k-I-J)
                hi=min((L-lo)//2,L-g0+I+2*O-2*J)
                if hi<0 or L-hi>64: continue
                a=L-2*hi
                assert a>=lo and L-hi>=g0-I-2*O+2*J
                assert 3*hi+J<=2*L0-k-g0 and 2*hi+O-J<=L0-k
                rows.append(dict(I=I,O=O,J=J,L=L,a=a,b=hi,G=L-hi,H=L+hi))
    ans=dict(L0=L0,G0=g0,k=k)
    for label in ('b','H'):
        top=max(row[label] for row in rows)
        attaining=[r for r in rows if r[label]==top]
        ans['max_'+label]=top
        ans['attaining_'+label]=attaining
    ans['min_a_at_L0']=min(row['a'] for row in rows if row['L']==L0)
    return ans

def check(with17=False):
    lower=selection.check()
    assert lower['filtrations_12_13_masks']==[[3],[1]]
    residues,remaining=uniform_loss([1,2],[1,0],[],[2])
    assert residues==[2] and not remaining
    assert lower['rank_after_selection']==len(remaining)
    assert exact_lift([2],[2])==[(1,1,0)]
    upper=json.loads((CERT/'bounds.json').read_text())
    assert upper['upper']==[67,64,64,29,94]
    m,_=constrained(CERT/'wide_affine.json.gz')
    u=m.data
    r=R(m)
    act=Actions(m)
    def D(n,s):return fixed(u.m[n,s,0])
    def RR(n,s):return fixed(r.mat(n,s))
    assert not m.k(200,10)
    assert len(m.k(200,11))==1 and m.differential(200,11)[0][4]==1
    k=m.k(200,12)
    j=m.j(201,12)
    assert k==[1,2,0,0] and j==[4,8]
    assert [c[9] for c in m.differential(200,12)]==[1,1,0,0]
    bottom=[x for x in range(1<<len(k)) if apply(k,x)==3]
    assert bottom==[3,7,11,15]
    capacity={}
    cases=0
    for x,T in product(bottom,([], [4],[8],[12],j)):
        p=2-rank(T)
        assert rank(T+[x,1])==len(T)+2
        capacity[p]=len(k)-rank(T+[x,1])
        assert capacity[p]==p
        cases+=1
    assert not any(u.h[200,12]+u.h[200,13])
    assert RR(201,13)==[16,16,4,0,0,0]
    assert RR(201,14)==[67,56,0,0,0,0,0]
    assert D(201,14)==[0,0,0,0,4,0,0]
    T=u.m[200,12,1]
    assert all(c[0]==0 and c[4]==d[4] for c,d in zip(T,u.m[200,12,0],strict=True))
    assert all(not a or i in (1,3,5) for c in u.m[201,12,0] for i,a in enumerate(c))
    r13=quotient([1,4,16],[1]+RR(201,13))
    r14=quotient([1,16],RR(201,14),[2,8,32])
    assert D(201,15)==[10,0,0,0,0] and D(201,16)==[0]*5
    assert fixed(m.differential(200,13))==[0]*12
    assert fixed(m.differential(200,14))==[0]*10+[512,0,0]
    assert act.get('coextension',200,13)==[0]*12
    co=act.get('coextension',199,16)
    assert compose(co,m.j(200,16))==[4,0,0,0]
    assert apply(co,512)==0
    assert D(202,15)==[0]*7
    r15=quotient([2048],compose(m.j(200,15),RR(201,15)[1:]))
    r16=quotient([4],compose(co,compose(m.j(200,16),RR(201,16))))
    assert [r13,r14,r15,r16]==[3,2,1,1]
    targets={15:r15,16:r16}
    if with17:
        targets[17]=1  # only with c17.py and p2506 proof
    flows={p:cut({12:c},targets,{(12,t):1 for t in targets}) for p,c in capacity.items()}
    assert all(flows[p]<=p for p in capacity)
    # f12 and high, f13 includes the new bottom 1
    k=2+r13+r14+sum(targets.values())
    old=json.loads((OLD/'theory_agent/transport.json').read_text())
    assert [old[t]['G0']for t in ('primary','mixed')]==[36,39]
    g=old['primary']['G0']+1+int(with17)
    res={t:ledger(k,g+v,with17=with17) for t,v in (('primary',0),('mixed',3))}
    return dict(lift_cases=cases,capacities=capacity,max_flow=flows,tests=[1,r13,r14,*targets.values(),1],**res)

if __name__=='__main__':
    stats=check()
    for z in ('primary','mixed'):
        print(z,{k:x for k,x in stats[z].items() if isinstance(x,int)})
    assert stats['mixed']['max_b']==28
    Path(__file__).with_suffix('.json').write_text(json.dumps(stats,indent=2)+'\n')
