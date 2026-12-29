"""Check the scalar identifications for the five-sphere source at 24."""
from pathlib import Path
import runpy
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

def main():
    here = Path(__file__).resolve().parent
    m = runpy.run_path(str(here.parent/'60-incoming32'/'replay.py'))
    primary = m['primary']
    primary.stems = (183,209)
    primary.grades = (18,28)
    cols, chart = m['inputs']('44-doubling','28',1234)
    widths = (17,16,14,12)
    with TemporaryDirectory() as tmp:
        path = Path(tmp)/'input'
        alg = primary.Algebra(22)
        with path.open('w') as f:
            m['tables'](f,alg)
            primary.primary(f,cols,alg,charts=chart)
        m['run'](path,here/'c24.hpp',stems=primary.stems,grades=primary.grades,
                 widths=widths,max_gap=len(widths),extended=True,charts=True)

if __name__=='__main__':
    main()
