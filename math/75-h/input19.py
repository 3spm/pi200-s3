"""Three simultaneous projections of the ordinary input at grade 19."""
import gzip
import inspect
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError('Keep assertions enabled.')

here = Path(__file__).resolve().parent
math = Path.cwd()/'math'
sys.path.insert(0, str(math/'75-h'))
import mixed_low as m
import a32eta20 as eta
from ninth_symmetry import estables as e

blocks = ['45-no15', '44-doubling', '70-grade21']

def columns(stems, grades, moore=False):
    assert not moore and stems == (183,202) and grades == (17,30)
    lo, hi = stems
    a,b = grades
    ordinary = {}
    for root in blocks:
        name = 'primary28' if root=='44-doubling' else 'primary'
        data = math/root/(name+'.json.gz')
        for n,s,i,col in json.loads(gzip.decompress(data.read_bytes())):
            if not (lo<=n<=hi and a<=s<=b):
                continue
            if (root=='70-grade21' and s==20) or (root=='44-doubling' and s==18):
                continue
            v = sorted((d,j,z) for d,j,z in col if s>a and d<=21 and n+1-d>=lo)
            assert ordinary.setdefault((n,s,i),v)==v
    _,ids,stable = m.v23.rows(m.v23.data/'lin38.res')
    targets = [(n+4,s+3,i,[(n+1-ids[k][0],ids[k][2],x) for k,x in col.items()
                           if ids[k][0]+4>=lo and s+3>a and n+1-ids[k][0]<=21])
               for (n,s,i),col in stable.items() if lo<=n+4<=hi and a<=s+3<=b]
    assert len(ordinary)==1236 and len(targets)==1318
    return [(*k,ordinary[k]) for k in sorted(ordinary)], targets

def extend(known):
    for root in blocks:
        name = 'ordinary28' if root=='44-doubling' else 'ordinary'
        data = (math/root/(name+'.txt')).read_text().split('\n-1')[0]
        for line in data.splitlines():
            n,s,i,r,*terms = map(int,line.split())
            if 183<n<=202 and 17<=s<=28 and (not r or r==1 and terms[0]==0):
                col = dict(zip(terms[::2],terms[1::2]))
                assert known.setdefault((n,s,i),col)==col

def replay(tmp):
    source = inspect.getsource(m.build)
    assert source.count('    second=[]')==1
    source = source.replace('    second=[]','    extend(known)\n    second=[]')
    ns = dict(m.__dict__, columns=columns, extend=extend)
    exec(source,ns)
    ns['build'](tmp,(183,202),(17,30),(17,16,14,12,10,8,6,4),m.compare(tmp))
    m.patch(tmp)
    path = tmp/'test.cpp'
    code = path.read_text()
    for left,right in [('s.solve(true,l);',''),
                       ('for (int p=0; p<=max_gap-2; ++p) {','for (int p=0; p==0; ++p) {'),
                       ('if (h==1) p=0;','p=0;'),
                       ('for (int p=0; p<=max_gap-g; ++p) stage(g,p);','stage(g,0);')]:
        assert code.count(left)==1
        code=code.replace(left,right)
    path.write_text(code)
    subprocess.run(['c++','-std=c++20','-O3','-DPI200_WINDOW','-DPI200_EXTENDED',
                    f'-DPI200_CHECK="{here/"input19.hpp"}"','-I',tmp,
                    '-I',math/'66-hidden19',path,'-o',tmp/'test'],check=True)
    with (tmp/'inputs').open() as f:
        subprocess.run([tmp/'test'],stdin=f,cwd=tmp,check=True)

def stable():
    run = e.run
    def use(_):
        with TemporaryDirectory() as td:
            h = Path(td)/'stable.hpp'
            h.write_text('#define STABLE_INPUT19\n'+(here/'input19.hpp').read_text().replace(
                'sigma_common.hpp',str(math/'66-hidden19'/'sigma_common.hpp')))
            run(h)
    e.run = use
    e.stems = (165,205)
    e.grades = (17,36)
    e.widths = (19,18,16,14,12,10,8,7,6,5,4,3)
    e.moore.changes = [(195,23,0,4),(195,24,1,2),(195,25,2,3),(195,20,0,2)]
    eta.run(2)

if __name__=='__main__':
    with TemporaryDirectory() as td:
        replay(Path(td))
    stable()
