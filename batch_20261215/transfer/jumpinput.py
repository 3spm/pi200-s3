"""Reconcile the global jump program with the prior filtration ledger."""
from bshort import *
from verify import R,fixed
from jumps import cap,grades,edges
from jumpflow import later,third_excluded
def run():
    ledger=json.loads((ROOT/'work/sub60/audit/current_budget.json').read_text())
    c={r['filtration']:r['length_cap_before_m19_allocation'] for r in ledger['rows']if 12<=r['filtration']<=36}
    # Location of the rank from source 19 in the original 21--22 budget.
    assert fixed(u.m[201,19,0])==[0]*5
    row=chart['201,19']
    assert row['target_B2_is_exact'] and not row['target_B2_upper']
    assert [chart_value(row,1,h)for h in [1,2,4,8]]==[0,0,1,0]
    for s,v in {17:1,21:1,22:2,23:4,24:2,26:2,27:1,31:1}.items():
        c[s]-=v
    c[37]=1
    assert c==cap
    # Counts charged before z. All ordinary d2 ranks are already in the ledger.
    for s in range(12,37):
        r=next(x for x in ledger['rows']if x['filtration']==s)
        D=u.m[200,s,0]
        vals={rank(evaluate(D,p))for p in points(symbols(D))}
        if s==12:assert vals<={0,1}
        else:assert vals=={r['out']},(s,vals,r['out'])
        credit=r['extra_out']+int(s in [21,22,24,31])+2*int(s==23)
        assert later.get(s,0)==credit,(s,credit)
    A=R(m)
    assert fixed(A.mat(201,15))==[276,40,256,0,256]
    assert fixed(u.m[201,15,0])==[10,0,0,0,0]
    assert fixed(A.mat(201,16))==[1,0,2,4,0]
    assert fixed(u.m[201,16,0])==[0]*5
    assert fixed(u.m[201,14,0])==[0,0,0,0,4,0,0]
    # Known T17 and T24 coordinates. A choice of lift cannot affect these tests.
    assert not any(u.h[200,17]+u.h[200,24]+u.h[200,25])
    assert set(u.h[200,18])=={0,8}
    assert u.m[200,17,1][4][2]==1
    assert fixed(u.m[200,24,1])==[0,2,4,4,4,0]
    assert not any(compose(fixed(u.m[200,24,0]),[1,4]))
    assert chart_value(chart['200,24'],1,16)==1<<2364
    for y in [8,9,12,13]:assert rank([y,1,4])==3
    assert chart_value(chart['201,23'],16,8)==1<<2470
    assert chart_value(chart['201,23'],1,1)==1<<950
    R3=json.loads((here/'bshort.json').read_text())
    assert {s['t']for s in R3['kernels']if s['cap']}=={14,15,17,19,26}
    assert R3['jump_one_cap']==0 and R3['jump_two_cap']==7
    assert {r['t']for r in json.loads((here/'bthird.json').read_text())}==third_excluded
    # Only 15 and 19 can contribute an h0 exception in the finite lifting argument.
    add=ordinary()
    for t in grades:
        if t in (15,19):
            assert rank(u.h[200,t-1])<=1
            continue
        if t==23:
            # 16 is a boundary and 8 has outgoing third differential, see ordinary().
            assert set(u.h[200,22])=={0,8,16} and add[23]==[16]
            continue
        B=u.m[201,t-2,0]
        for p in points(symbols(B)):
            b=evaluate(B,p)+add.get(t,[])
            assert rank(b+u.h[200,t-1])==rank(b) or cap[t]==0,(t,b,u.h[200,t-1])
    print('PASS filtration allowances, paid outgoing ranks, R directions, hidden and primary supports')
if __name__=='__main__':run()
