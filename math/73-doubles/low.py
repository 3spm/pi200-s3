"""Compare the fourth differential in stem 164 with the incoming test at 18."""
from pathlib import Path
from tempfile import TemporaryDirectory
import gzip
import json
import runpy

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

here = Path(__file__).resolve().parent
src = here.parent / '71-unit2'
base = runpy.run_path(str(src / 'replay.py'))['base']
primary = base['primary']
left, right = primary.stems = (142, 214)
first, last = primary.grades = (6, 20)
widths = (24, 22, 20, 18, 16, 14)


def retain(line, gap):
    n, s = map(int, line.split()[:2])
    return left < n <= right and first <= s <= last - gap


def main():
    raw = json.loads(gzip.decompress((src / 'primary.json.gz').read_bytes()))
    columns = [[n, s, i, sorted(v for v in c if s > first and n + 1 - v[0] >= left)]
               for n, s, i, c in raw if left <= n <= right and first <= s <= last]
    assert len(columns) == 2448
    chart = base['specialize']((src / 'ordinary.txt').read_text(), counts=(1408, 766))
    sections = chart.split('-1\n')
    assert len(sections) == 3 and not sections[-1]
    chart = ''.join(''.join(l + '\n' for l in part.splitlines() if retain(l, g)) + '-1\n'
                    for g, part in enumerate(sections[:2], 2))
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / 'input'
        alg = primary.Algebra(27)
        with path.open('w') as f:
            base['tables'](f, alg)
            primary.primary(f, columns, alg, charts=chart, limit=27)
        base['run'](path, here / 'low.hpp', stems=primary.stems, grades=primary.grades,
                    widths=widths, max_gap=len(widths), extended=True, charts=True,
                    limit=27, stage_equations=here.parent / '69-incoming/stage.hpp')


if __name__ == '__main__':
    main()
