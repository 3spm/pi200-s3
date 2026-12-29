"""Check stable terminal columns and conditional rank projections."""
import csv
import json
import gzip
from pathlib import Path
from collections import Counter
root=Path.cwd()
if not __debug__:
    raise RuntimeError("Keep assertions enabled")


def terminal():
    def data(name):
        with (root/'data/resolutions'/name).open() as f:
            for line in f:
                yield tuple(map(int,line.split()))
    lin = [x for n,s,i,k,x in data('lin38.ids') if (n,s)==(195,34)]
    assert len(lin) == 2
    top = {i:x for n,s,i,k,x in data('q198.ids') if (n,s)==(196,34) and k}
    assert top == dict(enumerate(lin,4))
    cols = {(i,j):set(terms[:-1]) for v,n,s,i,j,*terms in data('cmp44w14.txt')
            if (n,s)==(200,35) and terms and terms[-1]==v}
    for i in top:
        for j in range(7):
            assert cols[i,j] == ({0} if (i,j) in ((4,0),(5,4)) else set())
    print('PASS stable terminal columns 1,0,0,0,2,0,0')
    for name in ('41-incoming37/primary', '73-doubles/extra'):
        rows = json.loads(gzip.decompress((root/'math'/(name+'.json.gz')).read_bytes()))
        target = [(i,col) for n,s,i,col in rows if (n,s)==(200,35)]
        assert len(target)==7
        right = [sum(1<<i for i,col in target
                     if any(d==2 and k==j and m&1 for d,k,m in col))
                 for j in range(6)]
        assert right == [0,0,0,0,0,64]
    print('PASS primary eta on the terminal left corrections Y34[2] and Y34[16]')


def counts():
    with (root/'math/74-global/late_signatures.csv').open() as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 981
    tests = [set() for _ in range(3)]
    for row in rows:
        a,b = (int(row[k]) for k in ('a','b'))
        state = row['state']
        h,s = state[2:].count('S'),int(state[2]=='S')
        if a+b>29+h+s:
            continue
        triple=a,b,h
        tests[0].add(triple)
        if state[3:] != 'CC':
            tests[1].add(triple)
        if state[3:] not in ('CC','CI'):
            tests[2].add(triple)
    expected=[
        ((40,26,31), (26,26,18,11),set(),set()),
        ((37,23,30), (23,24,18,11),
         {(22,5,0),(23,5,0),(25,4,0),(26,4,1),(28,3,1)},
         {(22,5),(23,5),(26,4)}),
        ((36,22,30), (22,24,18,11),
         {(22,4,0),(22,5,0),(23,5,0),(25,4,0),(26,4,1),(28,3,1)},
         {(22,4),(22,5),(23,5),(26,4)})
    ]
    for t, (counts, by_h, lost, lost_pairs) in zip(tests,expected):
        pairs={(a,b) for a,b,h in t}
        zero={(a,b) for a,b,h in t if h==0}
        positive={(a,b) for a,b,h in t if h}
        assert counts == (len(pairs),len(zero),len(positive))
        assert Counter(h for a,b,h in t) == dict(enumerate(by_h))
        assert tests[0]-t == lost
        assert {(a,b) for a,b,h in tests[0]}-pairs == lost_pairs
        print('PASS total, zero, positive and by rank', counts,by_h)


if __name__=='__main__':
    terminal()
    counts()
