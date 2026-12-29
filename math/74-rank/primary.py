"""Project every primary right product through stable stem twenty."""
from collections import Counter, defaultdict
from pathlib import Path
import csv
import gzip
import json
import sys

import flags as F
if not __debug__:
    raise RuntimeError('Use assertions')

math = F.math
sys.path.insert(0, str(math / '60-products15'))
import verify as v
sys.path.insert(0, str(math.parent / 'data/resolutions/secondary'))
from milnor import Algebra

def columns():
    alg = Algebra(21)
    change = {}
    for d in range(1, 22):
        for j, w in enumerate(v.basis[d]):
            op, mask = alg.sq(w), 1 << j
            while (d, op.bit_length()) in change:
                q, r = change[d, op.bit_length()]
                op, mask = op ^ q, mask ^ r
            assert op
            change[d, op.bit_length()] = op, mask
        assert len(v.basis[d]) == len(alg.base[d])
    def admissible(d, op):
        out = 0
        while op:
            q, r = change[d, op.bit_length()]
            op, out = op ^ q, out ^ r
        return out
    lo = json.loads(gzip.decompress((math/'71-unit2/primary.json.gz').read_bytes()))
    hi = json.loads(gzip.decompress((math/'62-lambda/primary.json.gz').read_bytes()))['high']
    out = {}
    groups = defaultdict(list)
    for n,s,i,terms in [*lo, *hi]:
        if not 179 <= n <= 200 or s > 34:continue
        key = n,s,i
        edges = sorted(((n+1-d, s-1, j), d, admissible(d,op))
                       for d,j,op in terms if n+1-d >= 179 and d <= 21)
        if key in out:
            if s > 18:assert edges == out[key]
            continue
        assert i == len(groups[n,s])
        groups[n,s].append(key)
        out[key] = edges
    # The compact strip through 12 checks that no input was missed.
    keys = []
    for name in ['57-moore/lower.res.gz', '60-targets15/upper.res.gz']:
        for row in gzip.decompress((math/name).read_bytes()).decode().splitlines():
            n,s,i,k,*terms = map(int,row.split())
            if 179 <= n <= 200 and s <= 34:
                e = sorted((keys[j], n+1-keys[j][0], admissible(n+1-keys[j][0],op))
                           for j,op in zip(terms[::2], terms[1::2]) if keys[j][0] >= 179)
                assert e == [z for z in out[n,s,i] if z[1] <= 12]
            keys.append((n,s,i))
    assert set(out) <= set(keys)
    return groups,out

def products():
    groups, edges = columns()
    dims = Counter()
    for row in (math.parent/'data/resolutions/lin45.ids').read_text().splitlines():
        w,r,*_ = map(int,row.split())
        dims[w,r] += 1
    stable = [(w,r) for w,r in dims if 0 <= w <= 20 and 1 <= r <= 33]
    cases=defaultdict(set)
    tests=defaultdict(set)
    checks=0
    limit=0
    for N, targets in [(200,F.x), (199,F.y)]:
        for S, masks in targets.items():
            for w,r in stable:
                n,s = N-w,S-r
                if not groups[n,s]: continue
                checks += dims[w,r]*len(masks)*len(groups[n,s])
                assert N <= 2*n-2
                limit=max(limit,w+r)
                support = {S:{y for y in groups[N,S] if any(a>>y[2]&1 for a in masks)}}
                for g in range(S-1,s-1,-1):
                    support[g] = {p for y in support[g+1] for p,_,_ in edges[y] if p[0]>=n}
                for x in support[s]:
                    if x[0] != n:continue
                    for g in range(s+1,S+1):
                        for y in support[g]:
                            cases[y[0]-n+g-s,g-s].add((x,y))
                    for y in support[S]:
                        for a in masks:
                            if a>>y[2]&1:tests[x,y].add(a)
    ans = Counter()
    births, entries = defaultdict(list), {}
    for t in range(limit+1):
        size = len(v.basis[t])
        v.offsets[0,t]=[(0,0,(1<<size)-1)]
        kernel = [1<<i for i in range(size)] if t else []
        for r in range(1,t+1):
            solve,kernel,first = v.extend(t,r,births[r],kernel)
            assert len(v.matrices[r,t])-first == dims[t-r,r]
            for x,y in cases[t,r]:
                rhs=0
                for u,d,op in edges[y]:
                    if value := entries.get((x,u), int(x==u)):
                        rhs ^= v.multiply(r-1,t-d,d,op,value)
                residual,value = solve(rhs)
                assert not residual
                if value:entries[x,y]=value
                for a in tests.get((x,y),()):
                    ans[y[0],y[1],a,x] ^= value>>first
    assert checks == 3437 and limit == 30
    assert sorted((k,b) for k,b in ans.items() if b) == [
        ((199, 28, 6, (179, 24, 1)), 1),
        ((199, 28, 6, (179, 24, 2)), 1),
        ((199, 29, 4, (198, 28, 0)), 1),
        ((200, 18, 8, (185, 17, 0)), 1),
        ((200, 18, 8, (186, 16, 0)), 1),
        ((200, 18, 8, (193, 17, 0)), 1),
        ((200, 32, 5, (180, 28, 1)), 1),
        ((200, 32, 5, (183, 28, 0)), 1)]
    print('PASS 3437 coordinates in the eleven right-product tests')


def ranks():
    values = defaultdict(set)
    new = defaultdict(set)
    late = defaultdict(set)
    with (math/'74-global/signatures.csv').open() as f:
        for row in csv.DictReader(f):
            a,b,r,A = (int(row[k]) for k in ('a','b','r','A32'))
            w = [row['state'][i] for i in (1,2,4)]
            q = r-1+A+sum(x!='S' for x in w)
            p = r-1+A+w.count('I')
            assert 0 <= p <= q <= 6 and 0 <= q-p <= 3
            assert 0 <= b-(q-p) <= 2
            assert a+b != 23 or q==6
            assert a+b != 33 or q==0
            values[a,b].add(q)
            if r <= 2:
                h = row['state'][2:].count('S')
                assert 2 <= q+h <= 6 and q <= 5
                assert a+b != 24 or q==5
                new[a,b].add(q)
                if r == 1 and int(row['A29']) <= (row['state'][4]=='I'):
                    assert 2 <= q+h <= 5 and q <= 4
                    assert a+b != 25 or q==4
                    late[a,b].add(q)
    assert len(values) == 49
    print('rank / equal / at most / at least')
    for k,want in enumerate([(13,13,49),(18,20,47),(24,28,45),(28,36,41),
                             (28,42,35),(22,46,25),(16,49,16)]):
        n = tuple(sum(test(v) for v in values.values()) for test in
                  [lambda v:k in v, lambda v:min(v)<=k, lambda v:max(v)>=k])
        assert n==want
        print(k,*n)
    assert len(new)==46
    print('After r <= 2')
    for k,want in enumerate([(13,13,46),(18,20,44),(24,28,42),
                             (28,36,38),(28,42,32),(21,46,21)]):
        n = tuple(sum(test(v) for v in new.values()) for test in
                  [lambda v:k in v, lambda v:min(v)<=k, lambda v:max(v)>=k])
        assert n==want
        print(k,*n)

    assert len(late)==40
    print('After r = 1 and A29 <= i34')
    for k,want in enumerate([(11,11,40),(17,19,38),(23,27,36),
                             (27,35,32),(21,40,21)]):
        n = tuple(sum(test(v) for v in late.values()) for test in
                  [lambda v:k in v, lambda v:min(v)<=k, lambda v:max(v)>=k])
        assert n==want
        print(k,*n)

if __name__=='__main__':
    products()
    ranks()
