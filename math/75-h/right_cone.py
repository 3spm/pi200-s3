"""Check the extension to the cone of eta in the ordinary signed tower."""
from pathlib import Path
from tempfile import TemporaryDirectory
import gzip
import json
import sys

here = Path(__file__).resolve().parent
math = here.parent
sys.path.insert(0, str(math/'41-incoming37'))
import verify as v


def run():
    v.stems, v.grades = (178,192), (24,35)
    lo,hi = v.stems
    first,last = v.grades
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
    with TemporaryDirectory() as work:
        path = Path(work)/'input'
        with path.open('w') as f:
            v.tables(f,alg)
            v.primary(f,data,alg,charts='\n'.join(chart)+'\n',limit=limit)
        v.run(path,here/'right_cone.hpp',stems=v.stems,grades=v.grades,
              widths=(12,10,8),max_gap=3,extended=True,charts=True,limit=limit)


if __name__=='__main__':
    run()
