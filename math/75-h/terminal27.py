"""Check the terminal correction on the lift of X24[16]."""
from pathlib import Path
from tempfile import TemporaryDirectory
import runpy

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here=Path(__file__).resolve().parent
math=Path.cwd()/'math'
driver=runpy.run_path(str(math/'60-targets15/replay.py'))
primary=driver['primary']
primary.stems, primary.grades=(185,209),(22,30)
columns, chart=driver['inputs']()
widths=(19,18,16,14,12)
alg=primary.Algebra(22)
with TemporaryDirectory() as td:
    path=Path(td)/'input'
    with path.open('w') as f:
        driver['tables'](f,alg)
        primary.primary(f,columns,alg,charts=chart)
    h=(here/'terminal27.hpp').read_text()
    header=Path(td)/'report.hpp'
    header.write_text(h.replace('../66-hidden19/',str(math/'66-hidden19')+'/'))
    driver['run'](path,header,stems=primary.stems,grades=primary.grades,
                  widths=widths,max_gap=len(widths),extended=True,charts=True)
