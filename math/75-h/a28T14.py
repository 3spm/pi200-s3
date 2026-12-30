"""Shared degree-198 check for the lifts from 12, 14 and the Moore obstruction at 18."""
import gzip
import json
from pathlib import Path
import runpy
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError('Keep assertions enabled')
here = Path(__file__).resolve().parent
math = Path('math').resolve()
driver = runpy.run_path(str(math/'69-incoming/replay.py'))
chi = runpy.run_path(str(math/'67-chi/replay.py'))
p = driver['primary']
stems, grades = (173,214), (9,24)
widths = (24,22,20,18,16,14,12,10,8)
limit = 27


def inputs():
    lo, hi = stems
    first, last = grades
    data, charts = {}, [{}, {}]
    for name, suffix in [('71-unit2',''), ('70-grade21',''), ('44-doubling','28'), ('63-lift185','')]:
        root = math/name
        if not suffix and name != '63-lift185':
            for n,s,i,col in json.loads(gzip.decompress((root/'primary.json.gz').read_bytes())):
                if name == '70-grade21' and s == 20:
                    continue
                if lo <= n <= hi and first <= s <= last:
                    row = sorted([d,j,m] for d,j,m in col
                                 if s > first and d <= limit and n+1-d >= lo)
                    assert data.setdefault((s,n,i),row) == row
        second, third, end = (root/f'ordinary{suffix}.txt').read_text().split('-1\n')
        assert not end
        for k, block in enumerate((second,third)):
            for line in block.splitlines():
                n,s,j,*_ = map(int,line.split())
                if lo < n <= hi and first <= s <= last-2-k:
                    assert charts[k].setdefault((n,s,j),line) == line
    # Third columns on the six units, with no earlier boundaries.
    assert [charts[1][198,14,1<<i] for i in range(6)] == [
        '198 14 1 4 1251 32 2093 114 2094 4 2099 128 0',
        '198 14 2 2 1011 4 1012 4 0',
        '198 14 4 2 2106 114 2107 4 0',
        '198 14 8 0 0', '198 14 16 1 1251 32 0', '198 14 32 0 0']
    assert tuple(map(len,charts)) == (1447,1116)
    columns = [[n,s,i,r] for (s,n,i),r in sorted(data.items())]
    chart = ''.join('\n'.join((block[key] for key in sorted(block)))+'\n-1\n' for block in charts)
    chart = driver['specialize'](chart,counts=tuple(map(len,charts)))
    shifts = [*chi['changes'],(201,19,2,6),(201,19,16,20)]
    pair = chi['change'](columns,chart,*shifts)
    assert chi['change'](*pair,*reversed(shifts)) == (columns,chart)
    assert len(pair[0]) == 2140 and sum(len(v) for _,_,_,v in pair[0]) == 71770
    return pair


def source(tmp):
    src=math/'33-secondary'
    for name in ['test.cpp','linear.hpp','tower.hpp','secondary.hpp']:
        s=(src/name).read_text()
        if name=='test.cpp':
            # Compatible shifted tracks. Evaluate every pair at the
            # original placement. All shifted differences are zero.
            for u,v in [
                    ('s.solve(true,l);',''),
                    ('for (int p=0; p<=max_gap-2; ++p) {','for (int p=0; p==0; ++p) {'),
                    ('if (h==1) p=0;','p=0;'),
                    ('for (int p=0; p<=max_gap-g; ++p) stage(g,p);','stage(g,0);')]:
                assert s.count(u)==1
                s=s.replace(u,v)

        (tmp/name).write_text(s)
    driver['run'].__globals__['source']=tmp

def main():
    p.stems,p.grades = stems,grades
    columns,chart = inputs()
    with TemporaryDirectory() as td:
        tmp = Path(td)
        source(tmp)
        stage = tmp/'stage.hpp'
        stage.write_text('if(g==3){\n'
                         '    for(Id k:{1158,2182,2184,2294,2295,2301,1508,2106,2107})\n'
                         '        equations.add({ring.variable(30,k)});\n'
                         '}\n#include "'+str(math/'69-incoming/stage.hpp')+'"\n')
        path = tmp/'input'
        alg = p.Algebra(max(limit,22))
        with path.open('w') as f:
            driver['tables'](f,alg)
            p.primary(f,columns,alg,charts=chart,limit=limit)
        driver['run'](path,here/'a28T14.hpp',stems=stems,grades=grades,
                      widths=widths,max_gap=len(widths),limit=limit,
                      extended=True,charts=True,stage_equations=stage)


if __name__ == '__main__':
    main()
