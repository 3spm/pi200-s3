"""Link the right eta product through 34 and the obstruction at 37."""
from pathlib import Path
import gzip
import json
from tempfile import TemporaryDirectory
import h30sigma

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
ctx = h30sigma.setup
w = ctx['primary']


def run():
    lo,hi = w.stems = (187,214)
    first,last = w.grades = (29,40)
    widths = (19,17,15,13,11,9)
    _,chart = h30sigma.inputs()
    file = here.parent/'41-incoming37/primary.json.gz'
    data = json.loads(gzip.decompress(file.read_bytes()))
    columns = [[n,s,i,[[d,j,t] for d,j,t in v if s>first and n+1-d>=lo and d<=21]]
               for n,s,i,v in data if lo<=n<=hi and first<=s<=last]
    charts = ''
    for k,block in enumerate(chart.split('-1\n')[:2]):
        for line in block.splitlines():
            n,s,j,*_ = map(int,line.split())
            if lo<n<=hi and first<=s<=last-2-k:
                charts += line+'\n'
        charts += '-1\n'

    with TemporaryDirectory() as name:
        d = Path(name)
        for name in ('test.cpp','linear.hpp','tower.hpp','secondary.hpp'):
            text = (here.parent/'33-secondary'/name).read_text()
            if name=='test.cpp':
                for a,b in [('s.solve(true,l);',''),
                            ('for (int p=0; p<=max_gap-2; ++p) {','for (int p=0; p==0; ++p) {'),
                            ('if (h==1) p=0;','p=0;'),
                            ('for (int p=0; p<=max_gap-g; ++p) stage(g,p);','stage(g,0);')]:
                    assert text.count(a)==1
                    text = text.replace(a,b)
            (d/name).write_text(text)
        ctx['driver']['run'].__globals__['source'] = d
        with (d/'input').open('w') as f:
            alg = w.Algebra(22)
            ctx['driver']['tables'](f,alg)
            w.primary(f,columns,alg,charts=charts,limit=21)
        ctx['driver']['run'](d/'input',here/'edge37.hpp',stems=w.stems,grades=w.grades,
                             widths=widths,max_gap=len(widths),limit=21,extended=True,charts=True)


if __name__=='__main__':
    import sys
    if not sys.argv[1:] or 'sphere' in sys.argv:
        h30sigma.main(here/'edge37.hpp')
    if not sys.argv[1:] or 'late' in sys.argv:
        run()

    import h30B
    dim,rows = h30B.comparison(36)
    assert dim[201,32]==8
    assert all(rows[201,31,j,1]==0 for j in range(dim[200,31]))
    for i in (1,2,3,5,6,7):
        assert rows[201,32,0,i] ^ rows[201,32,2,i] == int(i==2)
    print("PASS R on Z31 and the [5] test on Z32")
