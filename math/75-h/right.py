"""Check the two right products into X32 and transport to Y36."""
from collections import Counter, defaultdict
from pathlib import Path
import csv
import gzip
import json
import sys

math = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(math/'74-rank'))
import primary as p

if not __debug__:
    raise RuntimeError("Keep assertions enabled")


def strip():
    # §74-rank in the high strip only, retaining grades through 37.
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
        if not (177 <= n <= 200 and 24 <= s <= 37):
            continue
        assert i == len(groups[n,s])
        groups[n,s].append((n,s,i))
        edges[n,s,i] = [((n+1-d,s-1,j),d,adm(d,op))
                        for d,j,op in terms if n+1-d >= 177 and d <= 21]
    return groups,edges


def products():
    cols = {
        (180,28,20,4): (2,4,8,64),
        (180,29,20,4): (2,4,16,32,64,128,0),
        (180,30,20,4): (1,4),
        (177,32,20,4): (1,2,4,16,32),
        (178,30,1,1): (0,16,0,0,0,0),
        (178,30,20,4): (2,0,4,8,32,0),
        (179,30,20,4): (13,1,4,8,16,0),
        (179,30,0,1): (16,0,0,0,0,0),
        (179,31,20,4): (1,2,4,8,0),
        (179,32,20,4): (1,2,4,32,64,128),
        (182,32,17,4): (32,64,128),
        (183,28,17,4): (4,8,272,64),
        (183,28,1,1): (0,0,8,0),
        (183,29,1,1): (0,0,0,0,0,0,0),
        (198,35,1,1): (0,0,0,0,0,0),
    }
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
    span = p.F.span
    g = cols[179,32,20,4]
    assert len(span(g)) == 64
    assert span((7,64,128)) <= span(g)
    for w in range(128):
        if w & 32:
            assert span(cols[179,30,20,4]) & span((1,4,72,64,w)) == span((1,4,8))
    assert span(cols[179,31,20,4]) & span((23,2,4)) == span((2,4))
    assert (g[0]^g[1]^g[2],g[4],g[5]) == (7,64,128)
    print("PASS primary products and the inverse image of the obstruction space")


def charts():
    c = p.v.load_s0()
    b = c['bullets']
    def name(i):
        x = b[i]
        assert x['b'] == [0]
        a = c['basis'][x['i0']]
        return tuple((c['gen_names'][j],m) for j,m in zip(a[::2],a[1::2]))
    assert name(55) == (('e_0',1),) and name(71) == (('g',1),)
    assert name(62) == (('h_1',2),('d_0',1))
    assert [d for d in c['diffs'] if d['i']==55] == [{'i':55,'j':[62],'r':2}]
    assert b[71]['l'] == 9000
    def row(n):
        return {i:round(z['y']) for i,z in enumerate(b) if round(z['x']) == n}
    assert row(3) == {5:1,8:2,10:3}
    assert all(b[i]['l']==9000 for i in (5,8,10))
    assert c['prods']['8'][0]['p']==[10] and dict(name(10))=={'h_0':2,'h_2':1}
    assert row(14) == {32:2,37:3,42:4,46:5,52:6}
    assert row(15) == {31:1,36:2,41:3,45:4,50:5,51:5,56:6,63:7,68:8}
    assert row(16) == {40:2,62:6,67:7}
    assert {i:s for i,s in row(17).items() if s<=4} == {49:3,55:4}
    assert all(b[i]['l']==9000 for i in (40,42,49,50,51,67,75))
    assert b[46]['l']==b[52]['l']==3
    assert name(42)==(('d_0',1),) and name(67)==(('Pc_0',1),)
    for i,j in [(40,49),(42,50),(50,62),(67,75)]:
        h = dict(name(i))
        h['h_1'] = h.get('h_1',0)+1
        assert dict(name(j)) == h
        assert any(d['p']==[j] for d in c['prods'][str(i)])
    a,d = (set(x.splitlines()) for x in
           (math/'70-grade21/ordinary.txt').read_text().split('-1\n')[:2])
    assert {'180 28 0 1 0 2', '180 28 1 0', '180 28 2 0', '180 28 3 0',
            '180 29 0 0', '180 29 3 0', '180 29 4 0', '180 29 6 0', '180 29 1 1 0 2', '180 29 2 1 0 4', '180 29 5 0',
            '181 26 0 1 0 4', '181 26 1 0',
            '183 28 0 0', '183 28 1 0', '183 28 2 1 0 8', '183 28 3 0',
            '185 28 0 1 0 16','185 29 0 1 0 1'} <= a
    assert {'180 28 2 0 2 2 4', '180 28 4 0 2 2 4', '180 28 8 0 2 2 4',
            '181 25 1 0 1 4', '181 25 2 1 0 8 1 4', '181 25 4 1 0 8 1 4',
            '183 28 1 1 1085 4 1 40', '183 28 2 1 0 4 1 40'} <= d
    print("PASS stable chart and the ordinary second and third columns")


def counts():
    with (math/'74-global/late_signatures.csv').open() as f:
        rows = list(csv.DictReader(f))
    for t,count in [('I',31),('C',27),('S',27),('IC',38),('SC',35)]:
        pairs = {(int(z['a']),int(z['b'])) for z in rows if z['state'][3] in t}
        assert len(pairs) == count
        print(t, count, "pairs")


if __name__ == '__main__':
    products()
    charts()
    counts()
