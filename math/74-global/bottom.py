"""Construct the Moore input on 12 through 15 with bottom through 18."""
from pathlib import Path
from tempfile import TemporaryDirectory
import runpy
import gzip
import json

if not __debug__:
    raise RuntimeError('Keep assertions enabled')
here = Path(__file__).resolve().parent
src = here.parent / '69-incoming'
driver = runpy.run_path(str(src / 'replay.py'))
primary = driver['primary']
columns = json.loads(gzip.decompress((src/'primary.json.gz').read_bytes()))
assert len(columns) == 1771
charts = driver['specialize']((src/'ordinary.txt').read_text())
assert charts.count('\n185 12 2 1 1158 8 0\n') == 1
charts = charts.replace('\n185 12 2 1 1158 8 0\n','\n185 12 2 0 0\n')  # §71
# A connecting obstruction on the remaining plane 16,32 must be
# a third cycle. The ordinary chart gives the two values modulo 16.
d2, d3, end = (here.parent / '45-no15/ordinary.txt').read_text().split('-1\n')
assert not end
assert '184 18 16 1 0 8 1 16' in d3.splitlines()
assert '184 18 32 0 1 16' in d3.splitlines()
print('PASS third kernel on the bottom obstruction plane is the line 32', flush=True)
with TemporaryDirectory() as td:
    path = Path(td)/'input'
    alg = primary.Algebra(27)
    with path.open('w') as f:
        driver['tables'](f, alg)
        primary.primary(f, columns, alg, charts=charts, limit=27)
    driver['run'](path, here/'bottom.hpp', stems=primary.stems, grades=primary.grades,
                  limit=27, widths=driver['widths'], max_gap=6, extended=True,
                  charts=True, stage_equations=src/'stage.hpp')
