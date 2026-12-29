"""Two Moore-source lifts and a universal right product test."""
import gzip,json,runpy,sys,tempfile
from pathlib import Path
if not __debug__:
    raise RuntimeError('Keep assertions enabled')
here=Path(__file__).resolve().parent
math=Path('math').resolve()
def signed(lo,hi,first,last,widths=(18,17,15,13)):
    dr=runpy.run_path(str(math/'45-no15/replay.py'))
    p=dr['primary']
    p.stems,p.grades=(lo,hi),(first,last)
    raw=json.loads(gzip.decompress((math/'62-lambda/primary.json.gz').read_bytes()))['high']
    col=[[n,s,i,sorted(v for v in c if s>first and n+1-v[0]>=lo)]
         for n,s,i,c in raw if lo<=n<=hi and first<=s<=last]
    charts='-1 -1\n'
    if lo>162:
        driver=runpy.run_path(str(math/'54-grade23/replay.py'))
        p.stems,p.grades=(lo,hi),(first,last)
        col,charts=driver['combined']()
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/'input'
        alg=p.Algebra(22)
        with path.open('w') as fp:
            dr['tables'](fp,alg)
            p.primary(fp,col,alg,charts=charts,limit=21)
        dr['run'](path,here/'a28g25.hpp',stems=p.stems,grades=p.grades,widths=widths,max_gap=len(widths),
                  extended=True,charts=lo>162,limit=21,stage_equations=math/'67-chi/refine.hpp')

from collections import Counter,defaultdict
sys.path.insert(0,str(math/'74-rank'))
import primary as p
sys.modules.pop('verify')

def strip():
    # §74-rank in the high strip, from grades 21 through 25.
    alg, change = p.Algebra(21), {}
    for d in range(1,22):
        for j,w in enumerate(p.v.basis[d]):
            op,mask = alg.sq(w), 1 << j
            while (d,op.bit_length()) in change:
                a,b = change[d,op.bit_length()]
                op,mask = op^a,mask^b
            assert op
            change[d,op.bit_length()] = op,mask
        assert len(p.v.basis[d]) == len(alg.base[d])

    def adm(d,op):
        mask = 0
        while op:
            a,b = change[d,op.bit_length()]
            op,mask = op^a,mask^b
        return mask

    groups,edges = defaultdict(list), {}
    rows = json.loads(gzip.decompress((math/'62-lambda/primary.json.gz').read_bytes()))['high']
    for n,s,i,terms in rows:
        if not (163 <= n <= 183 and 21 <= s <= 25):
            continue
        assert i == len(groups[n,s])
        groups[n,s].append((n,s,i))
        edges[n,s,i] = [((n+1-d,s-1,j),d,adm(d,op))
                        for d,j,op in terms if n+1-d >= 163 and d <= 21]
    return groups,edges


def products():
    cols = {(163,21,20,4):(2,4,0,0)}
    groups,edges = strip()
    dims = Counter()
    for line in (math.parent/'data/resolutions/lin45.ids').read_text().splitlines():
        n,s,*_ = map(int,line.split())
        dims[n,s] += 1
    cases,tests = defaultdict(set), {}
    out = {k:[0]*len(groups[k[:2]]) for k in cols}
    for k in cols:
        n,s,w,r = k
        assert dims[w,r] == 1
        support = {s+r:set(groups[n+w,s+r])}
        for a in reversed(range(s,s+r)):
            support[a] = {u for y in support[a+1] for u,_,_ in edges[y] if u[0]>=n}
        for x in support[s]:
            if x[0] != n:
                continue
            for a in range(s+1,s+r+1):
                for y in support[a]:
                    cases[y[0]-n+a-s,a-s].add((x,y))
            for y in support[s+r]:
                tests[x,y] = k

    v = p.v
    births,entries = defaultdict(list), {}
    for t in range(25):
        size = len(v.basis[t])
        v.offsets[0,t] = [(0,0,(1<<size)-1)]
        kernel = [1<<j for j in range(size)] if t else []
        for r in range(1,t+1):
            solve,kernel,first = v.extend(t,r,births[r],kernel)
            assert len(v.matrices[r,t])-first == dims[t-r,r]
            for x,y in cases[t,r]:
                rhs = 0
                for u,d,op in edges[y]:
                    if value := entries.get((x,u),int(x==u)):
                        rhs ^= v.multiply(r-1,t-d,d,op,value)
                residual,value = solve(rhs)
                assert not residual
                if value:
                    entries[x,y] = value
                if (x,y) in tests:
                    out[tests[x,y]][x[2]] |= (value>>first)<<y[2]
    assert {k:tuple(v) for k,v in out.items()} == cols
    raw=json.loads(gzip.decompress((math/'45-no15/primary.json.gz').read_bytes()))
    h4=[0]*4
    for n,s,i,c in raw:
        if (n,s)==(199,15):
            for a,j,v in c:
                if a==16:
                    h4[j]^=(v&1)<<i
    assert h4==[0,224,32,363]
    print('PASS g columns at grade 21 and Sq16 columns at grade 14')

def charts():
    c = p.v.load_s0()
    b = c['bullets']
    def row(n,s0=0,s1=1000):
        return {i:round(z['y']) for i,z in enumerate(b)
                if round(z['x'])==n and s0<=round(z['y'])<=s1}
    def name(i):
        assert b[i]['b']==[0]
        a = c['basis'][b[i]['i0']]
        return tuple((c['gen_names'][j],m) for j,m in zip(a[::2],a[1::2]))
    def prod(i,n,s,j):
        assert [n,s] in c['degs_factors']
        u,v = (round(b[i][q]) for q in ('x','y'))
        assert j in row(n+u,s+v,s+v)
        assert [a['p'] for a in c['prods'][str(i)] if a['p'] and
                a['p'][0] in row(n+u,s+v,s+v)]==[[j]]
    assert row(20,0,4)=={71:4} and name(71)==(('g',1),)
    assert row(21,0,3)=={70:3}
    assert row(27,0,12)=={} and row(28,14)=={}
    assert row(34,14)=={280:18}
    prod(280,1,1,300)
    assert row(35,0,7)=={162:5,184:7}
    assert row(36,0,3)=={}
    assert name(130)==(('d_1',1),)
    prod(130,3,1,162)
    assert {'i':184,'j':[194],'r':2} in c['diffs']
    assert all(b[i]['l']==9000 for i in (70,71,130,162,280,300))
    print('PASS sphere chart through the stable comparison')


if __name__=='__main__':
    charts()
    products()
    signed(144,186,18,28,(19,18,16,14,12))
    signed(183,207,21,30,(19,18,16,14))
