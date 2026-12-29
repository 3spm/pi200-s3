"""Check the direct projections for eta and nu, and the shifted product columns."""
from collections import defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory
import gzip
import json
import os
import sys

here = Path(__file__).resolve().parent
math = Path(os.getenv('PI200_MATH', here.parent))
sys.path.insert(0, str(math/'41-incoming37'))
import verify as v
import stable as st


def products():
    p = st.Product.__new__(st.Product)
    p.A = st.Algebra(21)
    p.S = st.Resolution(st.res/'lin38.res')
    p.M = m = st.Resolution.__new__(st.Resolution)
    m.rows, m.d = defaultdict(list), {}
    rows = json.loads(gzip.decompress((math/'62-lambda/primary.json.gz').read_bytes()))['high']
    for n,s,i,terms in rows:
        assert i == len(m.rows[n,s])
        m.rows[n,s].append((n,s,i))
        m.d[n,s,i] = {(n+1-d,s-1,j):op for d,j,op in terms if d<=21}

    def cols(n,s,w,r):
        assert len(p.S.rows[w,r]) == 1
        return [p.multiply(n,s,1<<i,w,r) for i in range(len(m.rows[n,s]))]

    assert cols(179,29,20,4) == [1,2,4,8,32,0]
    assert cols(181,18,20,4) == [4,4,0]
    assert cols(180,22,20,4) == [1,0,0,0]
    assert cols(181,27,20,4) == [1,4,16]
    assert cols(179,33,20,4) == [1,2,4,16,32]
    assert cols(201,23,1,1)[0] == 0
    a,d = (set(x.splitlines()) for x in
           (math/'70-grade21/ordinary.txt').read_text().split('-1\n')[:2])
    assert {'180 26 0 0','180 27 0 1 0 8','180 27 1 1 0 40'} <= a
    assert '180 26 1 1 0 2 2 8 40' in d
    assert {'184 28 1 0','184 29 1 1 0 8','201 23 0 0'} <= a
    assert {'184 28 2 1 0 2 1 8','201 23 1 1 0 1 0'} <= d
    print('PASS primary products and ordinary columns')


def run(lo,hi,first,last,widths):
    v.stems, v.grades = (lo,hi), (first,last)
    limit = 22
    data = []
    for name in ('70-grade21/primary.json.gz','73-doubles/extra.json.gz'):
        data += json.loads(gzip.decompress((math/name).read_bytes()))
    data = [[n,s,i,[[d,j,w] for d,j,w in terms
                   if d<=limit and n+1-d>=lo and s>first]]
            for n,s,i,terms in data if lo<=n<=hi and first<=s<=last]
    chart = []
    for k,section in enumerate((math/'70-grade21/ordinary.txt').read_text().split('-1\n')[:2],2):
        for line in section.splitlines():
            n,s,*_ = map(int,line.split())
            if lo<n<=hi and first<=s<=last-k:
                chart.append(line)
        chart.append('-1')
    alg = v.Algebra(limit)
    assert alg.base[4][0] == 4
    with TemporaryDirectory() as work:
        path = Path(work)/'input'
        with path.open('w') as f:
            v.tables(f,alg)
            v.primary(f,data,alg,charts='\n'.join(chart)+'\n',limit=limit)
        v.run(path,here/'right_eta.hpp',stems=v.stems,grades=v.grades,
              widths=widths,max_gap=len(widths),extended=True,charts=True,limit=limit)


if __name__=='__main__':
    products()
    run(173,187,20,34,(14,12,10,8,6,4,2))
    run(188,208,23,33,(16,14,12,10,8,6,4))
