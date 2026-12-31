"""Test the grade-23 input at 34 in a single signed comparison."""
import gzip
import json
from pathlib import Path
import runpy
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

here = Path(__file__).resolve().parent
math = Path.cwd() / 'math'
setup = runpy.run_path(str(math / '75-h/a28translate19.py'))
primary = setup['primary']
stems, grades = (173, 214), (19, 36)
limit, widths = 27, (24, 22, 20, 18, 16, 14, 12, 10, 8, 6, 4, 3, 2)


def inputs():
    raw, charts = {}, [{}, {}]
    lo, hi = stems
    first, last = grades
    for sub, suffix in [('71-unit2', ''), ('70-grade21', ''), ('73-doubles', ''),
                        ('44-doubling', '28'), ('63-lift185', '')]:
        root = math / sub
        if sub not in ('44-doubling', '63-lift185'):
            doc = 'extra.json.gz' if sub == '73-doubles' else 'primary.json.gz'
            for n, s, i, terms in json.loads(gzip.decompress((root / doc).read_bytes())):
                if not (lo <= n <= hi and first <= s <= last):
                    continue
                if sub == '70-grade21' and s == 20:
                    continue
                row = sorted([d, j, m] for d, j, m in terms
                             if s > first and d <= limit and n+1-d >= lo)
                assert raw.setdefault((s, n, i), row) == row
        if sub == '73-doubles':
            continue
        second, third, end = (root / f'ordinary{suffix}.txt').read_text().split('-1\n')
        assert not end
        for k, block in enumerate((second, third)):
            for line in block.splitlines():
                n, s, j, *_ = map(int, line.split())
                if lo < n <= hi and first <= s <= last-2-k:
                    assert charts[k].setdefault((n, s, j), line) == line

    columns = [[n, s, i, v] for (s, n, i), v in sorted(raw.items())]
    assert len(columns) == 3722 and sum(len(col[3]) for col in columns) == 103279
    txt = ''.join('\n'.join(tab[k] for k in sorted(tab))+'\n-1\n' for tab in charts)
    txt = setup['driver']['specialize'](txt, counts=(1730, 1116))
    changes = [(200, 21, 16, 18), (200, 23, 4, 12), (199, 28, 4, 6)]
    change = setup['change']
    data = change(columns, txt, *changes)
    assert change(*data, *reversed(changes)) == (columns, txt)
    return data


def main(check=None):
    with TemporaryDirectory() as td:
        tmp = Path(td)
        setup['source'](tmp)
        if check is None:
            check = tmp / 'check.hpp'
            h = (here / 'chi_zero.hpp').read_text()
            h = h.replace('"xi19.hpp"', f'"{here / "xi19.hpp"}"')
            h = h.replace('"h30invol.hpp"', f'"{here / "h30invol.hpp"}"')
            h = h.replace('"h30xi.hpp"', f'"{here / "h30xi.hpp"}"')
            check.write_text(h.replace('../66-hidden19/', str(math / '66-hidden19')+'/'))
        columns, charts = inputs()
        primary.stems, primary.grades = stems, grades
        alg = primary.Algebra(limit)
        path = tmp / 'input'
        with path.open('w') as out:
            setup['driver']['tables'](out, alg)
            primary.primary(out, columns, alg, charts=charts, limit=limit)
        # Combine the two comparisons with exactly one copy of §67 refinement.
        stage = tmp / 'stage.hpp'
        src = (math / '73-doubles/last-stage.hpp').read_text()
        refine = '#include "../67-chi/refine.hpp"'
        assert src.count(refine) == 1
        stage.write_text(src.replace(refine, f'#include "{math / "70-grade21/stage.hpp"}"'))

        # Increase only the upper bound on the gap accepted by the driver.
        driver = math / '41-incoming37/high_driver.py'
        source = driver.read_text()
        assert source.count('12 if extended') == 1
        namespace = {'__file__': str(driver)}
        exec(compile(source.replace('12 if extended', '13 if extended'),
                     str(driver), 'exec'), namespace)
        namespace['source'] = tmp
        namespace['run'](path, check, stems=stems, grades=grades, limit=limit,
                         widths=widths, max_gap=len(widths), extended=True,
                         charts=True, stage_equations=stage)


if __name__ == '__main__':
    main()
