"""From the pi200-s3 checkout run python3 -B /path/to/step6.py."""
import gzip
import json
import sys
from collections import defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory
if not __debug__:
    raise RuntimeError("Keep assertions enabled")
math = Path('math').resolve()
here = Path(__file__).resolve().parent
sys.path[:0] = [str(math/'75-h'),str(math/'60-targets15')]
import upper
import stable as st
import h30sigma

def comparison():
    dim, rows = upper.compare()
    for n,s,want in [(179,24,[0,1,2,8]),(178,28,[4,4,0,8,0]),(178,29,[1,0,10,4,16])]:
        assert len(want) == dim[n,s]
        for i,u in enumerate(want):
            assert u < (1<<dim[n-1,s])
            for j in range(dim[n-1,s]):
                assert rows[n,s,j,i] == ((u>>j)&1), (n,s,i,j)
    print('PASS three primary R matrices from the ordinary comparison',flush=True)

def products():
    p=st.Product.__new__(st.Product)
    p.A = st.Algebra(21)
    p.S = st.Resolution(st.res/'lin38.res')
    p.M = m = st.Resolution.__new__(st.Resolution)
    m.rows, m.d = defaultdict(list), {}
    data = json.loads(gzip.decompress((math/'62-lambda/primary.json.gz').read_bytes()))['high']
    for n,s,i,terms in data:
        assert i==len(m.rows[n,s])
        m.rows[n,s].append((n,s,i))
        m.d[n,s,i]={(n+1-d,s-1,j):op for d,j,op in terms if d<=21}
    assert len(p.S.rows[20,4]) == 1
    for n,s,want in [(179,24,[1,2,4,0]),(178,24,[4,8,0,0]),(178,29,[1,2,16,8,16])]:
        got=[p.multiply(n,s,1<<i,20,4) for i in range(len(m.rows[n,s]))]
        assert got==want,(n,s,got)
    assert all(not any(u[0]==178 for u in m.d[y]) for y in m.rows[178,26])
    d2=(math/'70-grade21/ordinary.txt').read_text().split('-1\n')[0]
    assert {line for line in d2.splitlines() if line.startswith('179 24 ')}=={
        f'179 24 {i} 0' for i in range(4)}
    print('PASS three primary g matrices and the first Moore test',flush=True)

def signed():
    setup=h30sigma.setup
    stems,grades=(173,188),(20,34)
    widths=(15,14,12,10,8,6,4)
    limit=22
    primary=setup['primary']
    primary.stems,primary.grades=stems,grades
    cols,charts=setup['inputs'](stems,grades,limit)
    alg=primary.Algebra(limit)
    with TemporaryDirectory() as td:
        tmp=Path(td)
        setup['source'](tmp)
        path=tmp/'input'
        with path.open('w') as out:
            setup['driver']['tables'](out,alg)
            primary.primary(out,cols,alg,charts=charts,limit=limit)
        stage=math/'67-chi/refine.hpp'
        header=tmp/'report.hpp'
        header.write_text('#include "'+str(math/'66-hidden19/sigma_common.hpp')+'"\n'+(here/'step6.hpp').read_text())
        setup['driver']['run'](path,header,stems=stems,grades=grades,widths=widths,max_gap=len(widths),
                               limit=limit,extended=True,charts=True,stage_equations=stage)

if __name__=='__main__':
    for task in sys.argv[1:] or ('products','comparison','signed'):
        {'products':products,'comparison':comparison,'signed':signed}[task]()
