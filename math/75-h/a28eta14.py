"""Eta product on the ordinary symbol X14[68]."""
import gzip
import json
import runpy
from pathlib import Path
from tempfile import TemporaryDirectory

here = Path(__file__).resolve().parent
math = Path.cwd()/'math'
if not __debug__:
    raise RuntimeError('Keep assertions enabled')


def source(name, td):
    hdr = Path(td)/name
    text = (here/name).read_text()
    for f in ('66-hidden19/sigma_common.hpp', '69-incoming/stage.hpp'):
        text = text.replace('../'+f, str(math/f))
    hdr.write_text(text)
    return hdr


def early():
    specialize = runpy.run_path(str(math/'69-incoming/replay.py'))['specialize']
    change = runpy.run_path(str(math/'63-lift185/change.py'))['change']
    driver = runpy.run_path(str(math/'45-no15/replay.py'))
    primary = driver['primary']
    assert primary.stems == (182,212) and primary.grades == (9,22)
    widths = (22,20,18,16,14,12,2)
    columns = json.loads(gzip.decompress((math/'45-no15/primary.json.gz').read_bytes()))
    assert len(columns) == 1432
    chart = (math/'45-no15/ordinary.txt').read_text()
    counts = tuple(len(q.splitlines()) for q in chart.split('-1\n')[:2])
    chart = specialize(chart, counts=counts)
    shifts = ((200,14,1,67), (200,14,16,56), (200,14,4,68), (200,15,1,65))
    columns, chart = change(columns, chart, *shifts)
    algebra = primary.Algebra(27)
    with TemporaryDirectory() as td:
        path = Path(td)/'input'
        with path.open('w') as f:
            driver['tables'](f, algebra)
            primary.primary(f, columns, algebra, charts=chart, limit=27)
        stage = Path(td)/"stage.hpp"
        stage.write_text('if (g==3) equations.add({ring.variable(30,1158)});\n'
                         '#include "' + str(math/'69-incoming/stage.hpp') + '"\n')
        driver['run'](path, source('a28eta14.hpp',td), stems=primary.stems,
            grades=primary.grades, widths=widths, max_gap=len(widths),
            limit=27, extended=True, charts=True,
            stage_equations=stage)


if __name__=="__main__":
    early()
