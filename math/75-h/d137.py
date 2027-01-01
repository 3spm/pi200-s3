"""The degree 137 relative Moore test and the two adjacent fourth obstructions."""
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from jx19 import prepare, v23, math, edit
import runpy

here = Path(__file__).resolve().parent

if not __debug__:
    raise RuntimeError('Run with assertions enabled')


def primary(folder):
    src = prepare(folder)
    alg = folder/'table'
    v23.table(alg, 16)
    code = (math/'57-moore/compare.cc').read_text()
    code = edit(code, 'if((x.n>=ceilingN',
                'if(d+(x.i>=1000)>12 && (n<186 || x.s<12))return;\n'
                ' if((x.n>=ceilingN')
    code = edit(code, 'x.s>20', 'x.s>37')
    out = folder/'rows'
    subprocess.run([v23.build(code,folder), alg,src,src,
                    '213','36','16','4','1','320',out],check=True)
    rows = v23.upper.comparison.read(out)
    for n,s,b,target in [(138,10,1,8), (137,10,2,0), (137,10,4,2), (137,14,1,1)]:
        col = {1<<j:v for (m,t,j,i),v in rows.items()
               if (m,t,1<<i)==(n,s,b) and j<1000 and v}
        assert col == ({target:1} if target else {})
    print('PASS the four primary R columns')


def tests(directory):
    setup = runpy.run_path(str(here/'a28translate19.py'))
    v = setup['primary']
    st = v.stems = (101,174)
    gr = v.grades = (4,19)
    widths = (24,22,20,18,16,14,12,10,8,6,4,2)
    alg = v.Algebra(27)
    cols = [[n,s,i,sorted(r) if s > gr[0] else []]
            for n,s,i,r in v.recover(directory,alg,first=gr[0]-1,last=gr[1],
                                     limit=27,bottom=st[0]) if n <= st[1]]
    assert len(cols) == 1889
    with TemporaryDirectory() as tmp:
        p = Path(tmp)
        setup['source'](p)
        with (p/'in').open('w') as f:
            setup['driver']['tables'](f,alg)
            v.primary(f,cols,alg,limit=27)
        run = setup['driver']['run']
        run.__globals__['source'] = p
        header = p/'joint.hpp'
        header.write_text('#define check d138_check\n#include "' +
                          str(here/'d138.hpp') + '"\n#undef check\n#include "' +
                          str(here/'d137.hpp') + '"\n')
        run(p/'in',header,stems=st,grades=gr,
                               widths=widths,max_gap=len(widths),limit=27,
                               extended=True,charts=False)


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Usage: d137.py RESOLUTION or d137.py primary')
    if sys.argv[1] == 'primary':
        with TemporaryDirectory() as td:
            primary(Path(td))
    else:
        tests(Path(sys.argv[1]))
