"""Stable eta after a relative test on the bottom of a Moore map."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys

if not __debug__:
    raise RuntimeError("Keep assertions enabled.")

here = Path(__file__).resolve().parent
math = Path.cwd()/'math'
sys.path.insert(0,str(math/'75-h'))
import a32eta20 as a
from ninth_symmetry import estables as e

def header():
    return (here/'residual23.hpp').read_text().replace('../66-hidden19/',str(math/'66-hidden19')+'/')

def low():
    m = e.moore
    with TemporaryDirectory() as td:
        t = Path(td)
        f = t/'inputs'
        h = t/'check.hpp'
        h.write_text('#define RESIDUAL_LOW\n'+header())
        m.stems = (181,198)
        m.grades = (12,23)
        m.changes = []
        m.write(f)
        widths = (13,12,10,8)
        m.st.run(f,h,stems=m.stems,grades=m.grades,widths=widths,max_gap=len(widths),extended=True)

def high():
    run = e.run
    def combined(path):
        with TemporaryDirectory() as td:
            h = Path(td)/'combined.hpp'
            h.write_text(header())
            run(h)
    e.run = combined
    e.stems = (165,205)
    e.grades = (17,36)
    e.widths = (19,18,16,14,12,10,8,7,6,5,4,3)
    e.moore.changes = [(195,23,0,4),(195,24,1,2),(195,25,2,3),(195,20,0,2)]
    a.run(2)

if __name__=='__main__':
    low()
    high()
