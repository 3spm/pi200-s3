"""Check the five alpha inputs at filtrations 13 and 14 and the comparison on the cone."""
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
widths = (18, 17, 15, 13, 11)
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
def comparison():
    import sys
    sys.path.insert(0,str(here.parent/'75-h'))
    from v23 import upper, data, rows
    B=upper.comparison.read(data/'cmp44w14.txt')
    _,labels,_=rows(data/'q198.res')
    for n,inputs in [(185,range(1,5)),(200,range(4))]:
        J=[j for m,s,j in labels if (m,s)==(n-4,15)]
        assert J
        assert all(B[n,16,j,i]==0 for i in inputs for j in J)
    print("PASS B kills the obstruction on both cells of the cone",flush=True)

comparison()
with TemporaryDirectory() as td:
    path = Path(td) / 'input'
    alg = primary.Algebra(22)
    with path.open('w') as f:
        driver['tables'](f, alg)
        primary.primary(f, columns, alg, charts=charts, limit=21)
    driver['run'](path, here/'a29cone.hpp', stems=stems, grades=grades,
                  widths=widths, max_gap=len(widths), extended=True, charts=True,
                  stage_equations=here.parent/'67-chi/refine.hpp')
