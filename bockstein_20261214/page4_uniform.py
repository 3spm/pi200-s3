"""Uniform first-Bockstein rank bounds for the fourth Adams page."""
from inputs import BASE
from common import *
from deep import DEEP
from uniform import local,group_ranges
from page4 import low_check
from d3flags import chart_value

def compressed(mat):
    # Linear image of all parameters on this block.
    seen=Solver()
    out=[]
    for col in mat:
        c=[]
        for x in col:
            seen.append(x&~1) if not seen.contains(x&~1) else None
            c.append((seen.coordinates(x&~1)<<1)|(x&1))
        out.append(c)
    return out,len(seen)

def block(t,red,s):
    a,b=t.P('M',200,s),t.Q('M',199,s)
    beta=[b.project(x) for x in compose(t.p.moore.beta(200,s),a.reps)]
    out=red['M',200,s]
    inc=red.get(('M',200,s-3),[])
    assert len(out)==len(beta)
    assert s>=15 or not inc
    # Worst dimension of forgotten cycles or forgotten boundaries, with
    # projection into Q and restriction to P treated separately.
    def error(n,f,cyc):
        if f<12:
            assert n==200
            return 0
        v,w=t.spaces('M',n,f)
        if cyc:
            d=t.actions.d('M',n,f)
            return max(len(d)-rank(evaluate(d,p))for p in points(symbols(d)))-len(v)-len(v.boundaries)
        d=t.actions.d('M',n+1,f-2)
        return len(w.boundaries)-min(rank(evaluate(d,p))for p in points(symbols(d)))
    e=[error(200,s,True),error(199,s,False),error(199,s+3,False),error(200,s-3,True)]
    assert min(e)>=0
    mat,d=compressed(out+inc)
    cut=len(out)
    def calc(z):
        a=evaluate(mat[:cut],z)
        b=evaluate(mat[cut:],z)
        return rank(b+compose(beta,kernel(a)))-rank(b)
    mn,mx=0,rank(beta)
    exact=False
    if d<=16:
        vals=Counter(calc(z) for z in range(1,1<<(d+1),2))
        mn,mx=min(vals),max(vals)
        exact=True
    return dict(projected_beta=beta,dim_out=len(t.Q('M',199,s+3)),out=mat[:cut],inc=mat[cut:],
                d=d,error=e,projected_range=[mn,mx],projected_exhaustive=exact,
                interval=[max(0,mn-sum(e[2:])),mx+sum(e[:2])])

def mandatory(t,use_r):
    """Additional tests using the ordinary E3 chart. The odd incoming at 27
    is the separately proved Q2 relation, excluded by a linear relaxation."""
    m=t.p.moore
    sys=t.system
    def entry(n,s,x,test):
        v=chart_value(t.chart[f'{n},{s}'],x,test)
        assert v is not None
        return sys.reduce(v)
    # Stable Ceta-smash-Moore calculation in next_agent/credit31.py.
    event=chart_value(t.chart['200,31'],5,32)
    assert event==1<<2381
    sys.add(event^1)
    sys.add((1<<2407)^1)
    for v in json.loads((BASE/'right_agent/second23_rows.json').read_text())['xor']:sys.add(int(v,16))
    assert entry(201,20,1,2)==1 and not entry(201,20,8,2)
    assert entry(201,14,8,80)==1
    assert all(not entry(201,14,8,t)for t in [1,16,10^32])
    assert entry(200,31,5,32)==1
    assert [entry(201,19,1,y) for y in [1,2,4,8]]==[0,0,1,0]
    for s,x,y in [(25,2,1),(29,2,1),(30,2,2)]:
        assert entry(200,s,x,y)==1
    assert [[entry(201,27,x,y) for y in (16,32)] for x in (4,8)]==[[0,1],[1,0]]
    assert [[entry(201,25,x,y) for y in (1,8)] for x in (1,8)][0]==[1,0]
    assert entry(201,25,8,8)==1
    # Exact linked losses from the standalone proofs and linked.json.
    for i in [923,950,2458,2364]+([2343,2472] if use_r else []):
        sys.add((1<<i)^1)
    assert entry(200,23,1,4)==1
    assert not entry(200,23,8,4) and not entry(200,23,16,4)
    assert entry(201,21,1,4)==1 and not entry(201,21,1,28)
    assert [entry(201,23,1,h) for h in (1,2,4,8)]==[1,0,0,0]
    assert entry(200,24,1,16)==1
    if use_r:
        assert entry(200,21,1,8)==1 and entry(201,24,1,4)==1
        assert not entry(201,24,4,4) and not entry(201,24,8,4)
    loss={}
    for s in [17,21,22,23,24,25,26,27,28,29,30,31]:
        mask=0
        for n,r in [(199,s),(200,s),(200,s-2),(201,s-2)]:
            mask|=symbols(m.differential(n,r))|symbols(m.data.m[n,r,0])
        tests=[]
        for point in points(mask):
            p=m.at(point)
            v=p.u(200,s)
            k=basis(p.k(200,s))
            j=kernel(p.j(200,s))
            r=rank(p.beta(200,s))
            if s not in (17,23,26,28):assert not j
            if s==17:
                assert all(Solver(k).contains(v.project(x))for x in [4,34,64])
                assert v.boundaries==[10] and len(k)==5
                cap=min(4,r)
            if s==21:
                assert len(k)==len(v)==5
                cap=r-int(use_r)
            if s==23:
                assert len(k)==len(v)==5
                assert compose(v.reps,j)==[8,16]
                cap=r-2
            if s==24:
                # The incoming line has bit 4, and parity 28 vanishes.
                # This is exactly membership in K, by naturality of k.
                assert len(v)==4 and len(k)==3
                assert v.boundaries==[57] and not dot(57,4)
                assert all(not dot(y,28) for y in compose(v.reps,k)+v.boundaries)
                assert Solver(k).contains(v.project(1))
                cap=r-2
            if s==26:
                assert len(k)==3 and Solver(k).contains(v.project(1))
                assert compose(v.reps,j)==[4]
                cap=r-1
            if s==22:
                assert Solver(k).contains(v.project(4))
                cap=r-1
            if s in (25,29):
                assert Solver(k).contains(v.project(2))
                cap=r-1
            if s==27:
                assert len(k)==len(v)==4 and all(not x&1 for x in v.boundaries)
                cap=r-1-int(use_r)
            if s==28:
                assert len(v)==2
                cap=0
            if s==31:
                assert len(v)==1 and Solver(k).contains(v.project(5))
                assert r==1
                cap=0
            if s==30:
                assert len(v)==5
                cap=len(v)-3
            tests.append([r,cap])
        assert s==17 or len({tuple(x)for x in tests})==1
        r=max(x[0] for x in tests)
        cap=max(x[1] for x in tests)
        loss[s]=dict(before=r,cap=cap,cases=len(tests))
    return loss

def main(use_r=False):
    m,q=constrained(DEEP)
    low_check(m)
    t=build(m)
    t.report()
    red=t.reduced()
    loss=mandatory(t,use_r)
    print('ordinary',loss)
    tables,rows={},[]
    for s in range(12,106):
        mask,table=local(m,s)
        lo,hi=min(x[2] for x in table.values()),max(x[2]for x in table.values())
        record=dict(s=s,E3_range=[lo,hi])
        cap=hi
        floor=0
        if s<=42:
            b=block(t,red,s)
            record['common']=b
            floor=b['interval'][0]
            cap=min(cap,b['interval'][1])
        if s in loss:cap=min(cap,loss[s]['cap'])
        assert floor<=cap
        record['E4_range']=[floor,cap]
        tables[s]=mask,{z:(a,i,r,min(r,cap))for z,(a,i,r,h) in table.items()}
        rows.append(record)
        if floor or cap<hi:print(s,[lo,hi],'->',[floor,cap])
    groups={}
    for lo,hi in [(14,24),(12,26),(12,32),(12,36),(12,42),(12,105)]:
        fs=range(lo,hi+1)
        g=group_ranges(tables,fs)
        cap=g['ranges'][3][1]
        floor=sum(rows[s-12]['E4_range'][0]for s in fs)
        groups[f'{lo}-{hi}']=dict(E3=g['ranges'][2],E4=[floor,cap])
    result=dict(groups=groups,ordinary=loss,new_variables=t.num-6382,checks=t.count,
        constraints=t.admissible,additional=[(tag,hex(eq))for tag,eq in t.extra],
        rows=rows)
    print(groups)
    result['primary_R']=use_r
    (CERT/('page4_uniform_R.json' if use_r else 'page4_uniform.json')).write_text(json.dumps(result,indent=1)+'\n')

if __name__=='__main__':
    main()
    main(True)
