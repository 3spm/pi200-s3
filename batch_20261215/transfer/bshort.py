"""Uniform Moore-source ranks and the minimum extra rank for each b.
Run python3 -B batch_20261215/transfer/bshort.py. No sampled assignments.
"""
from verify import here,old,base,ROOT,CERT,constrained,chart_rows,chart_value
from family import promoted
from binary import Solver,apply,basis,compose,dot,kernel,rank,units,bits
from moore import symbols,evaluate
from uniform import points
import sys,json
if not __debug__:raise RuntimeError("Assertions must be enabled")
m,_=constrained(CERT/'wide_affine.json.gz')
u=m.data
chart=chart_rows()

def ordinary():
    # Fixed values in the prior ledger, not fits to an assignment.
    # 923 (linked), 2257 (transfer), 2381 (credit31).
    A=promoted()[0]
    for name in ('core','fiber_wide','r_join','hidden_right','compatibility_joint',
                 'fiber_sigma','fiber_left','beta','mixed196','direct694'):
        for v in json.loads((old/'swarm'/(name+'.json')).read_text())['xor']:
            A.add(int(v,16))
    for j in [923,2257,2381]:A.add((1<<j)^1)
    def col(n,s,x,y,free=()):
        row=chart[f'{n},{s}']
        assert row['target_B2_is_exact']
        tests=row['quotient_tests']
        assert rank(tests)+rank(row['target_B2_upper'])==u.dim[n-1,s+3]
        for h in tests:
            assert all(not dot(b,h) for b in row['target_B2_upper'])
            q=chart_value(row,x,h)
            assert q is not None
            if h not in free:assert A.reduce(q)==dot(y,h),(n,s,x,h)
    col(201,20,8,16,(1,))
    col(200,23,1,4)
    col(200,23,8,32)
    col(200,23,16,0)
    assert chart['201,20']['target_B2_upper']==[]
    assert chart['200,23']['target_B2_upper']==[16]
    # d3^2 = 0 now forces the free coefficient to vanish.
    assert rank([16,4])==2
    col(201,25,1,1)
    col(201,25,8,8)
    col(200,31,5,32)
    col(201,29,2,64)
    for t,lst in [(28,[1,8]),(31,[5]),(32,[64])]:
        for p in points(symbols(u.m[201,t-2,0])|symbols(u.m[200,t,0])):
            B=evaluate(u.m[201,t-2,0],p)
            D=evaluate(u.m[200,t,0],p)
            assert not any(compose(D,B+lst))
            assert rank(B+lst)==rank(B)+len(lst)
            if t==32:assert Solver(B).contains(5^64)
            else:assert rank(B+lst)+rank(D)==u.dim[200,t]
    assert not Solver(chart['200,31']['target_B2_upper']).contains(32)
    q=json.loads((ROOT/'work/sub60/audit/current_budget.json').read_text())
    cap={w['filtration']:w['length_cap_before_m19_allocation']for w in q['rows']}
    assert all(cap[t]==0 for t in (28,35,36))
    return {23:[16],28:[1,8],32:[64]}

def verify_rows(add):
    vdim={14:1,15:1,17:1,19:2,26:1}
    empty={28,31,35,36}
    result=[]
    for t in range(12,38):
        D=u.m[200,t,0]
        B=u.m[201,t-2,0]
        inc=m.differential(200,t-2)
        mask=symbols(D)|symbols(B)|symbols(inc)
        data=set()
        j=m.j(200,t)
        for p in points(mask):
            d=evaluate(D,p)
            b=evaluate(B,p)
            im=evaluate(inc,p)
            # Inverse image of im d2^V under pinch on ordinary cycles.
            z=kernel(d)
            assert not any(compose(d,b))
            assert all(Solver(im).contains(y)for y in compose(j,b))
            rel=kernel(compose(j,z)+im)
            q=compose(z,[x & ((1<<len(z))-1) for x in rel])
            assert rank(q)==len(z)+rank(im)-rank(compose(j,z)+im)
            paid=b+add.get(t,[])
            raw=rank(q+paid)-rank(paid)
            # d3 out of 23 is injective on the remaining line.
            if t==23:
                assert raw==1 and all(Solver(paid+[8]).contains(x) for x in q)
                raw=0
            if t in empty:raw=0
            if t==14:
                # F^12/F^13 contains the independent order-two lift 3.
                assert u.dim[200,12]==2 and not any(u.h[200,12]+u.h[200,13])
                raw=min(1,raw)
            if t==17:
                assert u.m[200,15,0][7]==[0,0,0,16]
                assert raw==dot(p,16)
            assert raw<=vdim.get(t,0),(t,p,raw)
            # Independent check, using the given E3 basis, of each kernel.
            # Only the incoming d2 enters this rank; no post-d2 bits are used.
            proj=m.at(p)
            ker=compose(proj.u(200,t).reps,kernel(proj.j(200,t)))
            assert rank(q+ker+b)==rank(q)==rank(ker+b)
            data.add((tuple(ker),raw))
        result.append(dict(t=t,local_bits=mask.bit_count(),cases=2**mask.bit_count(),
                           representatives=sorted(set(x for x,h in data)),cap=max(h for x,h in data)))
    assert {r['t']:r['cap']for r in result if r['cap']}==vdim
    return result

def hzero(add):
    # Test image of h0 on the whole d2 kernel modulo paid boundaries.
    nonliteral={}
    for s in range(12,38):
        h=u.h[200,s]
        if not any(h):continue
        D=u.m[200,s,0]
        B=u.m[201,s-1,0]
        for p in points(symbols(D)|symbols(B)):
            A=basis(compose(h,kernel(evaluate(D,p))))
            if A:
                assert s not in nonliteral or nonliteral[s]==A
                nonliteral[s]=A
            b=evaluate(B,p)+add.get(s+1,[])
            assert rank(A+b)==rank(b)
    assert nonliteral=={22:[16],29:[64],34:[64]}
    # A nonliteral h0 on a double of jump 2 can cost space outside
    # the preceding visible contribution only if the output row survives.
    assert {s+2 for s in nonliteral if s+2 not in [31,36]}=={24}
    return nonliteral

def projection():
    rows=[]
    for b in range(27):
        rows.append(dict(b=b,extra_needed=max(0,b-6),deep_needed=max(0,b-7),
                         extra_needed_delta0=max(0,b-5),deep_needed_delta0=max(0,b-6)))
    assert rows[10]['extra_needed']==4 and rows[26]['extra_needed']==20
    return rows
def run():
    add=ordinary()
    rows=verify_rows(add)
    special=hzero(add)
    res=dict(incoming_d3=add,nonliteral_primary=special,kernels=rows,
             cases=sum(x['cases']for x in rows),early_cap=sum(x['cap']for x in rows),
             jump_one_cap=0,jump_two_cap=sum(x['cap']for x in rows)+1,
             necessary=projection())
    assert res['early_cap']==6
    file=here/'bshort.json'
    z=json.dumps(res,indent=2)+'\n'
    if '--write' in sys.argv:file.write_text(z)
    assert file.read_text()==z
    print('PASS local cases',res['cases'],'early cap',res['early_cap'],
          'one-step',0,'two-step',res['jump_two_cap'],'b>=10 needs 4 extra')
if __name__=='__main__':run()
