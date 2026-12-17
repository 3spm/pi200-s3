"""Replay just the new calculation. See PROOF.md for the comparison argument."""
from extract import *
from collections import defaultdict
import os,tempfile,subprocess,shutil
if not __debug__:raise RuntimeError("Run without -O")
sys.path[:0]=[str(old),str(old/'right_agent'),str(old/'theory_agent')]
import secondary as c
from inputs import ROOT,CERT
from binary import rank,apply,dot,units,bits
from family import chart_rows,constrained
from d3flags import chart_value
from r_join import R
from split_rank import fixed
def cycles(P,z):
    doc=json.loads((here/'cycles.json').read_text())
    assert set(doc)=={O,S}
    total=0
    for k,d in doc.items():
        raw=(ROOT/k).read_bytes() if k==O else z.read(k)
        assert hashlib.sha256(raw).hexdigest()==d['sha256']
        lines=raw.splitlines()
        assert set(map(int,d['rows']))==set().union(*d['proofs'])
        for i,r in d['rows'].items():
            assert json.loads(lines[int(i)].rstrip(b','))==r
        for g,proof in zip(goals(k),d['proofs'],strict=True):
            a=set()
            for i in proof:a.symmetric_difference_update(readrow(d['rows'][str(i)]))
            assert a==g
        total+=len(d['rows'])
    # Moore column = (ordinary on top + T on bottom, ordinary on bottom).
    # The target top component is unquotiented, so all four equalities are checked.
    assert P.dim[169,18]==4 and P.dim[170,18]==1
    assert P.dim[169,20]==4 and P.dim[168,20]==2
    assert P.raw(1,170,18)[0]==[1,4,8,16]
    assert P.raw(1,169,20)[0]==[1,2,4,8,32]
    assert not any(P.Q(169,19,1))
    assert P.raw(8,179,18)[0]==units(8)
    assert P.raw(8,178,20)[0]==[1,32,384]
    print('PASS all nine d2 identities from',total,'distinct raw rows',flush=True)
    return total

def product(P,d,k,n,w,j,x,expected,values,test,h):
    a=n+k
    src=P.raw(k,a,18)[0];dest=P.raw(k,a-1,21)[0]
    assert apply(src,x)==(17 if k==1 else 32)
    top=P.dim[a,18];top2=P.dim[a-1,21]
    assert apply(src,x)>>top==(8 if k==1 else 4)
    assert dest==([1,2,4,8,16,32,64,128,512] if k==1 else [1,2,8,16,64,128,256])
    todo=[(n,18,v)for v in src]+[(n-1,21,v)for v in dest]
    out=d/f'c{k}'
    args=[str(d/'multi'),str(d),str(out),str(w),str(j+3),str(21+j),'18',str(n-1),str(n+w),'18']
    text=''.join(f'{m} {s} {v}\n'for m,s,v in todo)
    proc=subprocess.run(args,input=text,env=dict(os.environ,CONE=str(k)),text=True,
                       stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    if proc.returncode:raise RuntimeError(proc.stdout[-900:])
    def data(suf):
        for line in out.with_suffix('.'+suf).read_text().splitlines():yield list(map(int,line.split()))
    dim={(m,f):q for f,m,q in data('dims')}
    assert dim[w,j]==(2 if k==1 else 1)
    assert dim[w-1,j+2]==dim[w-1,j+3]==0
    cov={(m,s,v,t):cap for m,s,v,t,cap in data('cov')}
    for m,s,v in todo:assert cov[m,s,v,j]>=w
    y=defaultdict(int)
    for m,s,v,l,t,b,q in data('prod'):
        if (l,t,b)==(w,j,0):y[m,s,v]^=1<<q
    A=[y[n,18,v]for v in src]
    B=[y[n-1,21,v]for v in dest]
    assert A==expected and apply(A,x)==(24 if k==1 else 2)
    assert B==values and any(B)
    # Equality of linear forms on the entire finite-source E2 target.
    for v,b in zip(dest,B,strict=True):assert dot(b,test)==dot(v>>top2,h)
    print('PASS product',k,'raw',apply(src,x),'->',apply(A,x),'target columns',B,flush=True)
    return dict(k=k,n=n,w=w,j=j,stable_dim=dim[w,j],stable_d2_d3_targets=[0,0],
                raw_source=src,raw_target=dest,top_width=[top,top2],source_columns=A,target_columns=B,
                x=x,xy=apply(A,x),test=test,restriction_test=h)
def products():
    with tempfile.TemporaryDirectory(prefix='pi200-products-') as name, ZipFile(here/'cells.zip')as z:
        d=Path(name)
        c.HERE=d
        c.sources={8:c.sources[8]}
        P0=c.Primary(z)
        count=cycles(P0,z)
        src=base/'work/src'
        prim=old/'primary'
        shutil.copyfile(prim/'rows18.txt',d/'rows0-11.txt')
        for s in range(19,27):shutil.copyfile(prim/f'dg{s}.bin',d/f'dg{s}.bin')
        subprocess.run([os.environ.get('CXX','c++'),'-O2','-std=c++17','-pthread','-I'+str(src),
                        str(here/'multi.cpp'),'-o',str(d/'multi')],check=True)
        return count,[product(P0,d,1,169,31,5,9,[0,16,0,24],[0]*8+[32],32,8),
                      product(P0,d,8,171,28,4,32,[0,0,0,0,0,2,0,0],[0,4,0,0,2,0,1],1,16)]

def chart(q):
    C=chart_rows()
    def val(n,s,x,h):
        row=C[f'{n},{s}']
        assert row['target_B2_is_exact'] and not any(dot(h,b)for b in row['target_B2_upper'])
        v=chart_value(row,x,h)
        assert v is not None
        return v
    def row(file,i):
        return int(json.loads((old/'swarm'/(file+'.json')).read_text())['xor'][i],16)
    p=row('compatibility_joint',0)^row('fiber_wide',30)
    r=p^row('fiber_sigma',21)
    assert p==val(169,18,8,8)^1==(1<<456)^1
    assert r==val(171,18,4,16)^1==(1<<526)^1
    # The two product identities in PROOF.md have zero right-hand d3 term.
    x=val(200,23,q[0]['xy'],q[0]['test'])
    y=val(199,22,q[1]['xy'],q[1]['test'])
    assert x==1<<2257 and y==1<<2251
    assert x^row('r_join',625)==val(201,23,16,8)==1<<2470
    assert y^row('r_join',609)==val(200,22,1,1)==1<<2354
    m,_=constrained(CERT/'wide_affine.json.gz')
    u=m.data
    rr=R(m)
    def D(n,s):return fixed(u.m[n,s,0])
    def A(n,s):return fixed(rr.mat(n,s))
    assert A(200,22)==[2,4,0,16] and A(199,25)==[5,0,0,16]
    assert A(201,23)[4]==8 and A(200,26)==[4,0,0,32]
    assert val(200,23,8,32)==x
    assert val(200,22,1,4)==val(200,22,1,8)==0
    assert D(200,22)==[0,4,0,0]
    assert not any(D(200,23)+D(201,23))
    assert val(200,23,1,4)==1<<923 and val(200,23,1,32)==0
    assert val(201,23,1,1)==1<<950
    assert all(val(201,23,1,h)==0 for h in (2,4,8))
    assert all(val(200,23,24,h)==0 for h in (1,2,4,8))
    assert not val(201,23,16,2)
    assert C['200,23']['target_B2_upper']==[16]
    assert not C['201,23']['target_B2_upper'] and not C['200,22']['target_B2_upper']
    # p923 and p950 are paid in the checked previous ledger.
    assert val(200,24,1,16)==1<<2364
    assert D(200,24)==[0,16,0,0,0,0]
    assert not any(u.h[200,24]+u.h[200,25])
    hidden=fixed(u.m[200,24,1])
    assert hidden==[0,2,4,4,4,0]
    for t in range(2):
        assert apply(hidden,4^t)==4
        for v in (8,9,12,13):
            assert rank([1,v,4])==3
    assert rank([4,16,32])==3
    # Additional deductions from the three lower tests for G.
    assert A(200,25)==[2,0,0]
    for h in [1,3]:
        assert rank([h,2])==2 and not dot(4,h)
    assert rank(A(200,26)+[16,4]) - rank([16,4])==1
    assert rank(A(200,26)+[16,4,32]) - rank([16,4,32])==0
    assert rank([2,16])==2
    print('PASS forced bits 2257,2470,2251,2354 and three independent additional ranks',flush=True)
    return {'newly_forced_ones':[2257,2470,2251,2354],
            'additional_ranks':{'out22':1,'out23':1,'in26':1},
            'test_costs':{'out22':1,'out23':1,'in26':0}}
def project(z):
    b0=json.loads((CERT/'bounds.json').read_text())['caps_L_G']
    assert b0==[[39,37],[19,18],[7,7],[2,2]]
    charges=sum(z['additional_ranks'].values())
    cost=sum(z['test_costs'].values())
    bounds=[row[:] for row in b0]
    bounds[1]=[v-charges for v in bounds[1]]
    L0,G0=map(sum,zip(*bounds))
    assert (L0,G0)==(64,61)
    olddata=json.loads((here.parent/'driver/split_joint.json').read_text())
    assert olddata['counts'][-1]==1052
    prev={(a,int(b))for b,(l,h)in olddata['by_b'].items()for a in range(l,h+1)}
    assert len(prev)==1052
    pairs=set()
    for I in range(L0+1):
        for O0 in range(L0-I+1):
            L=L0-I-O0
            for J in range(min(3,O0)+1):
                amin=max(3,10-I-J)
                gmin=max(41-cost-I-2*O0+2*J,43-cost-2*I-2*O0+2*J)
                for b in range(max(0,L-G0),min((L-amin)//2,L-gmin)+1):
                    a=L-2*b
                    assert a+3*b<=87-2*J and 3*b<=79-J
                    pairs.add((a,b))
    simple={(a,b) for a in range(3,62)for b in range(27)
            if a+b<=61 and a+2*b<=64 and a+3*b<=87}
    assert pairs==simple and pairs<prev
    keys=['a','b','a+b','a+2b','a+3b']
    def columns(a,b):return (a,b,a+b,a+2*b,a+3*b)
    def describe(pairs):
        vals=list(zip(*(columns(*p)for p in pairs)))
        return {k:[min(v),max(v)]for k,v in zip(keys,vals,strict=True)}
    def csv(data):
        return ','.join(keys)+'\n'+''.join(','.join(map(str,columns(a,b)))+'\n'
                  for b,a in sorted((b,a)for a,b in data))
    files={'allowed':csv(pairs),'excluded':csv(prev-pairs)}
    print('PASS pairs',len(prev),'->',len(pairs),describe(pairs))
    return dict(former=describe(prev),bounds=describe(pairs),caps_L_G=bounds,
          counts=[len(prev),len(prev-pairs),len(pairs)],
          min_a_at_max_L=min(a for a,b in pairs if a+2*b==L0)),files
if __name__=='__main__':
    count,q=products()
    z=chart(q)
    ans,files=project(z)
    out=base/'outputs'
    checks={here/'result.json':json.dumps(dict(cycle_rows=count,products=q,**z,**ans),indent=2)+'\n'}
    for n,v in files.items():checks[out/('Pi200-transfer-'+n+'.csv')]=v
    for path,data in checks.items():
        if '--write' in sys.argv:path.write_text(data)
        else:assert data==path.read_text(),path

