"""Read the Moore and stem-207 tests in the same window as the incoming test at 34."""
from pathlib import Path
from tempfile import TemporaryDirectory

import u

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
with TemporaryDirectory() as td:
    path = Path(td)/'input'
    u.make_input(path)
    u.source['run'](path, here/'adj201r-read.hpp', stems=u.primary.stems,
                    grades=u.primary.grades, widths=u.widths,
                    max_gap=len(u.widths), limit=27, extended=True,
                    charts=True, stage_equations=here.parent/'70-grade21/stage.hpp')
