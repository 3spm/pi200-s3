"""Compute E4 and E5 at an explicit assignment in the restricted system."""
from extend27 import t3,conditions
from fifth import *
from inputs import BASE
def generate():
    t,z=t3()
    # Minimal nonzero free entries producing the required cofiber restrictions.
    z=t.system.extend(z|(1<<11401)|(1<<12673))
    seq=Sequence()
    status,h,z,p,a=conditions(t,z,seq)
    assert status=='success'
    seq.data[4]=h
    tests={3:verify(t,seq.data[3])}
    count=Counter();squares=Counter()
    for (k,n,s),d in h.items():
        target=k,n-1,s+4
        if target in h:
            assert not any(compose(h[target],d))
            squares[k]+=len(d)
        for op,(start,end,dn,ds) in TYPES.items():
            if start!=k or (end,n+dn,s+ds) not in h:continue
            top=seq.primary(4,op,n,s);bottom=seq.primary(4,op,n-1,s+4)
            assert compose(h[end,n+dn,s+ds],top)==compose(bottom,d)
            count[op]+=1
    tests[4]=dict(squares=squares,action_squares=count,variables=a.size,xor_rank=len(a.a.pivots))
    # U raw representatives are expressed in masks, modulo earlier boundaries.
    for n,s,x,y in [(200,27,2,32),(200,27,64,80),(201,29,8,8),(202,28,4,64)]:
        K='U',n,s
        assert apply(h[K],seq.raw(4,K,x))==seq.raw(4,('U',n-1,s+4),y)
    z3=evaluate_all(t,z,t.point)
    assert not z3['projected_failures']
    data=dict(scope='Restricted algebraic subsystem. The tables calculate one point, with no permanence or realizability claim. Only intervals wholly internal to 12..40 are tested. Incoming images from below the lower cutoff are omitted in the auxiliary groups. M means Moore source.',
        order=['E_M_200','beta_in','beta_out','H'],d3_point=hex(z),d4_point=hex(p),
        d3_checks=z3,tests=tests,matrices={r:[[*k,w]for k,w in R.items()]for r,R in seq.data.items()})
    for r in [4,5]:
        rows0=[]
        for s in range(12,41):
            v,i,o=seq.hom(r,200,s)
            assert v[0]==sum(v[1:])
            assert not any(compose(o,i))
            rows0.append(dict(s=s,ranks=v,beta_in=i,beta_out=o,homology=homology(v[0],o,i).reps,
                quotients={f'{k}{n}':dict(B=seq.space(r,k,n,s).boundaries,Z=seq.space(r,k,n,s).reps,
                        raw=[seq.lift(r,(k,n,s),u)for u in units(seq.dim(r,k,n,s))])
                        for k in ['M','U']for n in [199,200,201]}))
        totals={}
        for lo,hi in [(14,24),(12,26),(12,32),(12,36),(12,40),(19,35)]:
            totals[f'{lo}-{hi}']=list(map(sum,zip(*(v['ranks']for v in rows0 if lo<=v['s']<=hi))))
        data[f'E{r}']=dict(rows=rows0,groups=totals)
        print(r,totals)
    print('checks',tests)
    (CERT/'page5.json').write_text(json.dumps(data,indent=1)+'\n')
    return data

if __name__=='__main__':generate()
