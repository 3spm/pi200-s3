"""Replay the numerical part of the filtered James–Hopf bound.
Run python3 -B theory_agent/rank_bound.py in bockstein_20261214.
The rank inequality and geometric hypotheses are in rank_bound.md.
"""
from pathlib import Path
import json,sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from inputs import BASE,ROOT,CERT
from family import constrained,chart_rows,promoted
from binary import rank,basis,kernel,apply,compose,dot,bits
from d3flags import chart_value
from r_join import R
from moore import evaluate,symbols
from hidden_certificate import check as check_hidden

def xor(xs):
    v=0
    for x in xs:v^=x
    return v

def fixed(cols):
    assert not symbols(cols)
    return evaluate(cols,1)

def projected_rows():
    names=['hidden_right','fiber_left','r_join']
    data={z:json.loads((BASE/'swarm'/(z+'.json')).read_text())for z in names}
    v={z:[int(x,16)for x in data[z]['xor']]for z in names}
    parity={185:[('fiber_left',28)],
            2375:[('hidden_right',636)],
            934:[('fiber_left',29),('hidden_right',530),('hidden_right',567)]}
    parity[2376]=parity[934]+[('hidden_right',370),('hidden_right',641),('r_join',629)]
    eq=promoted()[0]
    for j,terms in parity.items():
        assert xor(v[n][k]for n,k in terms)==1<<j
        eq.add(1<<j)
    chart=chart_rows()
    def get(s,x,tests):
        row=chart[f'200,{s}']
        out=[chart_value(row,x,y)for y in tests]
        assert None not in out
        return [eq.reduce(a)for a in out]
    assert chart_value(chart["200,21"],1,8)==1<<2343
    c=chart['200,27']
    assert c['source_cycles']==[1,2,4,8,32,64]
    assert c['quotient_tests']==[1,2,4,8] and c['target_B2_upper']==[16]
    for x in c['source_cycles']:assert get(27,x,[1,2,4,8])==[0]*4
    for x in chart['200,24']['source_cycles']:assert get(24,x,[4])==[0]
    assert get(30,2,[1,2,4,16,32])==[0,1,0,0,0]
    assert get(25,2,[1])==get(29,2,[1])==[1]
    return dict(proofs=parity,hypotheses={n:d['scope'] for n,d in data.items()})

def check():
    ex=check_hidden()
    assert ex=={'17/4/32':1,'24/1/4':0,'24/4/4':1,'26/2/4':1}
    xor27=projected_rows()
    m,q=constrained(CERT/'wide_affine.json.gz')
    r=R(m)
    def D(s):return fixed(m.data.m[200,s,0])
    def M(s):return r.mat(200,s)
    assert m.data.h[200,13]==[0]*6
    assert set(m.data.h[200,14])=={0,256}
    T=m.data.m[200,13,1]
    assert len(T)==6 and all(len(c)==9 and not any(c[:8]) for c in T)
    prefix=[2,6,6,8]
    assert [m.data.dim[200,s]for s in range(12,16)]==[2,6,7,9]
    for s,xs,test in [(17,[4],32),(24,[1,4],4),(26,[2],4)]:
        v=fixed(M(s));w=fixed(M(s+1))
        for x in xs:assert apply(v,x)==apply(D(s),x)==0
        assert all(not dot(test,y)for y in w+D(s-1))

    ranks={}
    for s in [17,19,20,21,22,24,25,26,29,30,33]:
        W=kernel(D(s))
        A=M(s)
        assert all(not symbols([A[i]]) for x in W for i in bits(x))
        cols=compose(evaluate(A,1),W)
        if s==17:
            for c in m.data.m[200,15,0]:
                assert all(x==0 or i==3 for i,x in enumerate(c))
            assert m.data.m[200,15,0][0][3]==1
            B=[8]
        else:B=basis(D(s-2))
        if s==33:
            assert B==[8]
            B.append(2)
        if s in (21,24,25):
            x=2 if s==25 else 1
            assert apply(D(s),x)==apply(fixed(A),x)==0
        cost=int(s in (29,30,33))
        ranks[s]=dict(W=W,R=cols,B=B,paid_outside_kernel_allowance=cost,
                      non_double=rank(B+cols)-rank(B)-cost)
    assert [d['non_double'] for d in ranks.values()]==[2,2,1,3,2,1,1,2,1,1,1]
    primary=sum(d['non_double']for d in ranks.values())
    g0=(sum(prefix)-3)+primary+3+1
    assert g0==40
    ledger=json.loads((ROOT/'work/sub60/audit/current_budget.json').read_text())
    costs={f['filtration']:(f['out']+f['extra_out'],f['in']+f['extra_in'])
           for f in ledger['rows']}
    assert [costs[s]for s in [24,25,27,29,30,33]]==[(1,1),(1,0),(3,3),(2,1),(2,3),(4,3)]
    assert [f['residual']for f in ledger['rows']if 12<=f['filtration']<=15]==prefix
    bycap={}
    for c23 in [1,2]:
        for out21 in [0,1]:
            for out23 in [0,1]:
                cap=73-c23-2*out21-2*out23
                base=g0-out21-out23
                pairs=[]
                for L in range(1,cap+1):
                    g=max((L+2)//2,base-2*(cap-L))
                    if g<=L:pairs.append([L,g,L-g])
                bycap[f'IN23={c23},OUT21={out21},OUT23={out23}']=dict(cap=cap,G0=base,
                    max_b=max(r[2]for r in pairs),top=pairs[-6:])
    out=dict(conditional_on='rank_bound.md, including the chosen ledger cap and signed filtered R',
             prefix=prefix,prefix_double_cap=3,primary=primary,hidden=3,known_high=1,
             ranks=ranks,hidden_tests=ex,d3_27=xor27,G0=g0,table=bycap)
    (HERE/'rank_bound.json').write_text(json.dumps(out,indent=1)+'\n')
    for name,o in bycap.items():print(name,'G >=',o['G0'],'- 2*(',o['cap'],'-L), b <=',o['max_b'])
    return out
if __name__=='__main__':check()

