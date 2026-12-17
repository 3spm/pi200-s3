"""Replay the Moore-source test of the filtered rank transport theorem."""
from pathlib import Path
import sys,json
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from inputs import CERT,ROOT
from binary import rank,apply,compose,kernel
from family import constrained
from r_join import R
from actions import Actions
from split_rank import check as split,fixed

def ledger(k,g0,L0=67):
    rows=[]
    for I in range(L0+1):
        for O in range(L0+1-I):
            L=L0-I-O
            lo=max(1,k-I)
            hi=min((L-lo)//2,L-g0+I+2*O)
            if hi<0:continue
            a=L-2*hi
            assert a>=lo and L-hi>=g0-I-2*O
            assert 3*hi<=2*L0-k-g0 and 2*hi+O<=L0-k
            rows.append(dict(I=I,O=O,L=L,a=a,b=hi,G=L-hi))
    top=max(r['b']for r in rows)
    return dict(L0=L0,G0=g0,k=k,max_b=top,attaining=[r for r in rows if r['b']==top])

def check():
    split()
    m,_=constrained(CERT/'wide_affine.json.gz')
    u=m.data
    r=R(m)
    act=Actions(m)
    # Candidates chosen after d2. The d2 on source unit 1 is already paid.
    assert fixed(r.mat(201,15))==[276,40,256,0,256]
    assert fixed(u.m[201,15,0])==[10,0,0,0,0]
    assert fixed(r.mat(201,16))==[1,0,2,4,0]
    assert fixed(u.m[201,16,0])==[0]*5
    assert not any(u.h[200,15])
    assert not any(u.h[200,12]+u.h[200,13])
    assert set(u.h[200,14])=={0,256}
    assert all(not any(c[:8]) for c in u.m[200,13,1])
    assert all(u.m[200,14,1][i]==u.m[200,14,1][0] for i in (0,2,6))
    assert all(not any(u.m[200,14,1][i])for i in (1,3,4,5))
    assert fixed(u.m[200,14,0])==u.h[200,14]
    # Terminal first layer at which the shared Moore-source charge is possible.
    assert not m.k(200,10)
    assert len(m.k(200,11))==1 and m.differential(200,11)[0][4]==1
    assert m.k(200,12)==[1,2,0,0]
    assert m.j(201,12)==[4,8]
    assert [x[9] for x in m.differential(200,12)]==[1,1,0,0]
    # The earlier incoming boundary tests. All masks at pure top are literal.
    assert fixed(m.differential(200,13))==[0]*12
    assert fixed(m.differential(200,14))==[0]*10+[512,0,0]
    assert m.j(200,15)==[256,512,1024,2048,4096,8192,16384,32768,0]
    assert apply(m.j(200,15),40)==10240
    assert m.j(200,16)==[128,256,512,1024]
    assert act.get('coextension',200,13)==[0]*12
    co=act.get('coextension',199,16)
    assert compose(co,m.j(200,16))==[4,0,0,0]
    assert apply(co,512)==0
    assert fixed(u.m[202,15,0])==[0]*7
    # Through f16, 25 prefix symbols. At most 2+1+2 of them are doubles.
    budget=json.loads((ROOT/'work/sub60/audit/current_budget.json').read_text())
    rows={x['filtration']:x for x in budget['rows']}
    assert [rows[s]['residual']for s in range(12,17)]==[2,6,6,8,3]
    assert fixed(u.m[201,14,0])==[0,0,0,0,4,0,0]
    assert 4-rank([4])-1==2
    # The coextension test at f16 contributes to *both* independent ledgers.
    k=1+2+2+1+1-1
    pre=25-(2+1+2)
    primary=pre+1+17-2
    assert (k,pre,primary)==(6,20,36)
    res=dict(primary=ledger(k,primary),mixed=ledger(k,primary+3))
    assert [r['max_b']for r in res.values()]==[30,29]
    (HERE/'transport.json').write_text(json.dumps(res,indent=2)+'\n')
    for tag,r in res.items():print(tag,'k',r['k'],'G0',r['G0'],'max b',r['max_b'])
    return res

if __name__=='__main__':check()

