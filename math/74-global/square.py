"""Check the two further coordinates of the square on the adapted basis."""
from pathlib import Path
import runpy
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here = Path(__file__).resolve().parent
driver = runpy.run_path(str(here.parent / '54-grade23/replay.py'))
base = runpy.run_path(str(here.parent / '69-incoming/replay.py'))
primary = driver['primary']
stems = primary.stems = (182, 205)
grades = primary.grades = (11, 22)
widths = (18, 17, 15, 13, 11, 9)
columns = [[n,s,i,sorted(r for r in col if s>grades[0] and r[0]<=21 and n+1-r[0]>=stems[0])]
           for n,s,i,col in driver['read_columns'](driver['early'],'')
           if stems[0]<=n<=stems[1] and grades[0]<=s<=grades[1]]
rows = (driver['early'] / 'ordinary.txt').read_text()
charts = ''.join(''.join(line+'\n' for line in section.splitlines()
                         if stems[0]<int(line.split()[0])<=stems[1] and
                         grades[0]<=int(line.split()[1])<=grades[1]-gap) + '-1\n'
                 for gap,section in enumerate(rows.split('-1\n')[:2],2))
counts = tuple(len(block.splitlines()) for block in charts.split('-1\n')[:2])
charts = base['specialize'](charts, counts=counts)
assert charts.count('\n185 12 2 1 1158 8 0\n') == 1
charts = charts.replace('\n185 12 2 1 1158 8 0\n', '\n185 12 2 0 0\n')  # §71
assert len(columns) == 1216 and counts == (962, 725)
change = runpy.run_path(str(here.parent / '63-lift185/change.py'))['change']
changes = [(192, 18, 1, 19), (192, 18, 4, 28), (192, 18, 64, 320)]
rotated, chart = change(columns, charts, *changes)
assert change(rotated, chart, *reversed(changes)) == (columns, charts)
with TemporaryDirectory() as td:
    path = Path(td) / 'input'
    alg = primary.Algebra(22)
    with path.open('w') as f:
        driver['tables'](f, alg)
        primary.primary(f, rotated, alg, charts=chart, limit=21)
    driver['run'](path, here/'square.hpp', stems=stems, grades=grades,
                  widths=widths, max_gap=len(widths), extended=True, charts=True,
                  stage_equations=here.parent/'67-chi/refine.hpp')
