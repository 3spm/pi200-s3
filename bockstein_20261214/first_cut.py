"""Extract the comparisons giving the improved cut at 37."""
import json,sys,hashlib,gzip
from collections import Counter
from inputs import ROOT,BASE,CERT
from binary import apply,rank,units,kernel
from family import Affine

def run():
    w=BASE.parent/'work'
    working=BASE/'tail_inputs'
    s={'exponent/cmp44w14.txt','baer/M24.json','stabletails/hv30.json',
       'stabletails/hv30.res','lower/lin45.res','lower/lin45.ids','baer/q198.ids'}
    working.mkdir(exist_ok=True)
    for name in s:
        dst=working/name
        if not dst.exists():
            dst.parent.mkdir(exist_ok=True,parents=True)
            dst.write_bytes((w/name).read_bytes())
    hashes={k:hashlib.sha256((working/k).read_bytes()).hexdigest() for k in sorted(s)}
    cone=Counter(tuple(map(int,l.split()[:2]))for l in (working/'stabletails/hv30.res').read_text().splitlines()[1:])
    target=[cone[197,a-2] for a in range(35,42)]
    assert target==[0,2,2,0,1,0,0] and cone[196,38]==1
    def equations(name):
        sy=Affine()
        terms={}
        def bit(u):
            return 1<<terms.setdefault(tuple(tuple(i)for i in u),len(terms)+1)
        for row in json.loads((working/name).read_text()):
            val=0
            for term in row:val^=1 if term is None else bit(term)
            sy.add(val)
        def coeff(n,f,i,j):
            return sy.reduce(bit(((n-1,f+2,j),(n,f,i))))
        return sy,coeff
    sy,d=equations('stabletails/hv30.json')
    assert len(sy.pivots)==230
    assert [d(198,32,i,j)for i,j in [(0,0),(0,1),(1,1)]]==[1,0,1]
    assert d(198,35,0,0)==1 and [d(197,35,i,0)for i in range(2)]==[1,0]
    nu={}
    for l in (working/'exponent/cmp44w14.txt').read_text().splitlines():
        a,n,f,i,j,*rest=map(int,l.split())
        if n==200 and i==3 and f in {37,40}:
            assert rest==[a]
            nu.setdefault(str(f),[]).append([j,a])
    assert [x[0] for x in nu['40']]==list(range(7))
    assert [x[0] for x in nu['37']]==list(range(6))
    sy,d=equations('baer/M24.json')
    def col(f,i,h):
        c=[d(197,f,i,j) for j in range(h)]
        assert all(k<2 for k in c)
        return sum(k<<j for j,k in enumerate(c))
    source=[col(36,i,9) for i in range(6)]
    incoming=[col(37,i,8) for i in range(9)]
    assert apply(source,17)==0 and not any(v&8 for v in incoming)
    sys.path.insert(0,str(ROOT/'work/thirdpage'))
    from kappa import Resolution,Product,Algebra
    S=Resolution(working/'lower/lin45.res')
    P=Product.__new__(Product);P.A=Algebra(21);P.S=S;P.M=S
    powers=[]
    for n,f,k in [(136,24,3),(35,7,8)]:
        assert len(S.rows[n,f])==len(S.rows[20,4])==1
        x=1
        for _ in range(k):
            x=P.multiply(n,f,x,20,4)
            powers.append([n,f,x])
            n+=20;f+=4
        assert x==1
    def H(n,f):
        return [sum(S.d[g].get(v,0)<<i for i,g in enumerate(S.rows[n,f+1]))for v in S.rows[n,f]]
    assert H(196,36)==[0,0,16] and H(195,39)==[0,4,0,0,0,0] and not any(H(196,37))
    sid={(f,x):(n,i)for n,f,i,c,x in (map(int,l.split())for l in (working/'lower/lin45.ids').read_text().splitlines())}
    top={}
    for line in (working/'baer/q198.ids').read_text().splitlines():
        n,f,i,c,x=map(int,line.split())
        if c and (n,f) in [(197,36),(196,39)]:
            v,h=sid[f,x]
            assert v==n-1
            top.setdefault(f,[]).append([i,h])
    assert top=={36:[[4,0],[5,1]],39:[[3,0],[4,2],[5,3],[6,4],[7,5]]}
    path=ROOT/'work/continuation/products/chart/S0.js'
    chart=json.loads(path.read_text().split('=',1)[1].strip().rstrip(';'))
    hashes['chart']=hashlib.sha256(path.read_bytes()).hexdigest()
    arrow,=[r for r in chart['diffs']if r['i']==15683]
    assert arrow==dict(i=15683,r=3,j=[16118])
    def monomial(i):
        b=chart['bullets'][i]
        j,=b['b']
        mon=chart['basis'][b['i0']+j]
        return [round(b['x']),round(b['y']),{chart['gen_names'][k]:v for k,v in zip(mon[::2],mon[1::2])}]
    labels=[monomial(i)for i in (15683,16118)]
    assert labels==[[196,36,{'g':3,'x_{136,24}':1}],[195,39,{'g':8,'m':1}]],labels
    ledger=json.loads((ROOT/'work/sub60/audit/current_budget.json').read_text())
    last=json.loads((ROOT/'higher_comparison_workspace/computation/length_credit.json').read_text())
    prefix=[ledger['prefix']['length']-last['independent_additional_length_credit'],ledger['prefix']['generators']]
    assert prefix==[74,71]
    e3=sum(target)-2-1-1
    e4=e3-1
    assert e4==0
    upper=[v+2+e4 for v in prefix]
    out=dict(premises='Baer resolution and comparison cone as in cone.md, stable chart and first-image bound as in missing37.md',
           inputs=hashes,nu_zero_tests_mask8=nu,source_d2=source,incoming_d2=incoming,
           cell_labels=top,powers=powers,labels=labels,d3=arrow,cone_E2_from_a35_to41=target,
           cone_d2_losses=[2,1,1],cone_E3_max=e3,cone_incoming_d2_source=target[3],
           cone_d3_rank=1,cone_E4_remaining=e4,first_image_at_most=2,
           prefix=prefix,upper_L_G=upper,upper_a_b=[upper[1],(upper[0]-1)//2])
    (CERT/'first_cut.json').write_text(json.dumps(out,indent=1)+'\n')
    print('cut 37',upper,out['upper_a_b'])

if __name__=='__main__':run()
