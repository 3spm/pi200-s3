"""Stable sphere tests for a partial five-sphere source at 20."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(Path.cwd()/'math'/'41-incoming37'))
import stable as st


def main():
    st.stems=(175,198)
    st.grades=(13,27)
    widths=(13,12,10,8,6,4,2)
    with TemporaryDirectory() as td:
        path=Path(td)/'input'
        with path.open('w')as f:
            st.tables(f,st.Algebra(22))
            st.primary(f,st.Resolution(st.res/'lin38.res'))
        st.run(path,here/'c20stable.hpp',stems=st.stems,grades=st.grades,
               widths=widths,max_gap=len(widths),extended=True)


if __name__=='__main__':
    main()
