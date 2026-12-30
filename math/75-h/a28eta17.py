"""Identify a right product through 22 in the ordinary signed window."""
import runpy
from pathlib import Path
from tempfile import TemporaryDirectory

here = Path(__file__).resolve().parent
math = Path.cwd()/'math'
if not __debug__:
    raise RuntimeError('Keep assertions enabled')


def run():
    driver = runpy.run_path(str(math/'54-grade23/replay.py'))
    change = runpy.run_path(str(math/'63-lift185/change.py'))['change']
    primary = driver['primary']
    primary.stems = (185,209)
    primary.grades = (26,28)
    late, _ = driver['combined']()
    cols = [0] * 4
    assert [i for n,s,i,_ in late if (n,s)==(201,27)] == list(range(4))
    assert [i for n,s,i,_ in late if (n,s)==(202,28)] == list(range(3))
    for n,s,i,terms in late:
        if (n,s) == (202,28):
            for d,k,v in terms:
                if d == 2:
                    assert v == 1
                    cols[k] ^= 1 << i
    assert cols == [0,0,0,4]
    primary.grades = (14,26)
    widths = (19,18,16,14,12,10,8,6,4)
    columns, chart = driver['combined']()
    assert len(columns) == 1434
    shifts = ((200,17,1,99), (200,17,32,34), (201,22,8,10),
              (201,19,2,6), (201,20,1,15), (200,21,16,18))
    columns, chart = change(columns, chart, *shifts)
    algebra = primary.Algebra(22)
    with TemporaryDirectory() as td:
        path = Path(td)/'input'
        hdr = Path(td)/'check.hpp'
        src = (here/'a28eta17.hpp').read_text()
        hdr.write_text(src.replace('../66-hidden19/', str(math/'66-hidden19')+'/'))
        with path.open('w') as f:
            driver['tables'](f, algebra)
            primary.primary(f, columns, algebra, charts=chart, limit=21)
        driver['run'](path, hdr, stems=primary.stems, grades=primary.grades,
                      widths=widths, max_gap=len(widths), limit=21,
                      extended=True, charts=True,
                      stage_equations=math/'67-chi/refine.hpp')


if __name__ == '__main__':
    run()
