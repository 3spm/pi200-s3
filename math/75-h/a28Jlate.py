"""The late left product on a degree-198 lift through 22."""
from pathlib import Path
import gzip
import json
import runpy
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here = Path(__file__).resolve().parent
math = Path("math").resolve()
stems, grades = (188, 214), (19, 32)
widths, limit = (19, 18, 16, 14, 12, 10, 9, 8, 7), 21


def inputs():
    data, charts = {}, [{}, {}]
    lo, hi = stems
    first, last = grades
    for sub, suffix in [('71-unit2', ''), ('70-grade21', ''), ('44-doubling', '28')]:
        p = math / sub
        if not suffix:
            for n, s, i, terms in json.loads(gzip.decompress((p/'primary.json.gz').read_bytes())):
                if sub == '70-grade21' and s == 20:
                    continue
                if lo <= n <= hi and first <= s <= last:
                    row = sorted([d,j,m] for d,j,m in terms
                                 if s > first and n+1-d >= lo and d <= limit)
                    assert data.setdefault((s,n,i),row) == row
        second, third, end = (p/f'ordinary{suffix}.txt').read_text().split('-1\n')
        assert not end
        for k, block in enumerate((second, third)):
            for row in block.splitlines():
                n, s, j, *_ = map(int,row.split())
                if lo < n <= hi and first <= s <= last-2-k:
                    assert charts[k].setdefault((n,s,j),row) == row
    columns = [[n,s,i,row] for (s,n,i),row in sorted(data.items())]
    chart = ''.join('\n'.join(c.values())+'\n-1\n' for c in charts)
    specialize = runpy.run_path(str(math/'69-incoming/replay.py'))['specialize']
    assert len(columns) == 1715 and sum(len(r[3]) for r in columns) == 26697
    return columns, specialize(chart, counts=tuple(map(len,charts)))


def main():
    driver = runpy.run_path(str(math/'54-grade23/replay.py'))
    p = driver['primary']
    columns, charts = inputs()
    p.stems, p.grades = stems, grades
    with TemporaryDirectory() as tmp:
        path = Path(tmp)/'input'
        alg = p.Algebra(22)
        with path.open('w') as fp:
            driver['tables'](fp,alg)
            p.primary(fp,columns,alg,charts=charts,limit=limit)
        driver['run'](path,here/'a28Jlate.hpp',stems=stems,grades=grades,
                      widths=widths,max_gap=len(widths),extended=True,limit=limit,
                      charts=True,stage_equations=math/'67-chi/refine.hpp')


if __name__ == '__main__':
    main()
