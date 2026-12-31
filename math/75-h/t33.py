"""Check the Moore and primary tests at 32 and the two possible ranks at 21."""
import gzip
import json
from pathlib import Path
from w import possibilities

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

math = Path(__file__).resolve().parents[1]


def primary():
    charts = []
    for name in ('70-grade21/primary', '73-doubles/extra'):
        charts.extend(json.loads(gzip.decompress((math / (name+'.json.gz')).read_bytes())))
    cells = {(n,s,i): row for n,s,i,row in charts}
    assert len(cells) == len(charts)

    def size(n,s):
        indices = sorted(i for m,t,i in cells if (m,t) == (n,s))
        assert indices and indices == list(range(len(indices)))
        return len(indices)

    def cols(n,s,d):
        rows = [cells[n+d-1,s+1,i] for i in range(size(n+d-1,s+1))]
        return [sum(1<<i for i,row in enumerate(rows)
                    if any(e == d and k == j and v&1 for e,k,v in row))
                for j in range(size(n,s))]

    assert cols(199,30,2) == [0]*5
    assert cols(198,33,1) == [0]*7
    assert cols(198,33,2) == [0,0,32,0,0,0,64]
    assert size(199,32) == 4
    lines = (math / '44-doubling/ordinary28.txt').read_text().split('-1\n')[0].splitlines()
    d = {}
    for line in lines:
        n,s,i,m,*v = map(int,line.split())
        if (n,s) == (199,32):
            assert i not in d and len(v) == 2*m
            assert v in ([],[0,8])
            d[i] = v[1] if v else 0
    assert d == {0:0,1:8,2:8,3:8}
    assert {mask for mask in range(16) if (mask & 14).bit_count()%2 == 0} == {
        a^b^c for a in (0,1) for b in (0,12) for c in (0,6)}
    print('PASS primary right product at 30 and 33, primary double at 33 and second kernel at 32')


def cases():
    rows = list(possibilities(details=True))
    all_pairs = {r[0] for r in rows}
    assert (len(rows),len(all_pairs)) == (192,26)
    groups = [[],[]]
    for row in rows:
        pair,(_,t31,_,_),h,s,a30,a32,state,u,v,w = row
        bit = a32-w
        assert bit in (0,1) and t31 == 1+s-bit
        if s == 0:
            assert (t31 == 0) == bool(bit)
        groups[bit].append(row)
    missing = [{(24,3),(25,2),(26,1)},
               {(24,4),(25,4),(26,3),(27,3),(28,3),(29,2),(30,2),(31,1),(32,0),(32,1),(33,0)}]
    for bit,group in enumerate(groups):
        pairs = {r[0] for r in group}
        assert (len(group),len(pairs)) == [(150,23),(42,15)][bit]
        assert all_pairs-pairs == missing[bit]
        print('PASS bit',bit,'rows',len(group),'pairs',len(pairs),'removed',sorted(missing[bit]))
    assert {r[0] for r in groups[0]+groups[1]} == all_pairs
    print('PASS combined projection still has 26 pairs')


if __name__ == '__main__':
    primary()
    cases()
