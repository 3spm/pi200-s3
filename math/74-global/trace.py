"""Sphere columns in the conditional double-Moore trace test."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent / '41-incoming37'))
import stable as st

def replay():
    st.stems, st.grades = (166,198), (8,21)
    with TemporaryDirectory() as work:
        src = Path(work) / 'sphere'
        with src.open('w') as out:
            st.tables(out,st.Algebra(22))
            st.primary(out,st.Resolution(st.res/'lin38.res'))
        widths = (16,15,13,11,9)
        st.run(src,here/'trace.hpp',stems=st.stems,grades=st.grades,
               widths=widths,max_gap=len(widths),extended=True)

if __name__ == '__main__':
    replay()
