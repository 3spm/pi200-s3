"""The sphere intersection used to exclude A29 sources from 15 onward."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'74-theory'))
import b14

def main():
    b14.compare()
    st=b14.st
    st.stems=(170,198)
    st.grades=(8,24)
    widths=(16,15,13,11,9)
    with TemporaryDirectory() as td:
        path=Path(td)/'stable'
        with path.open('w') as f:
            st.tables(f,st.Algebra(22))
            st.primary(f,st.Resolution(st.res/'lin38.res'))
        st.run(path,here/'a29source.hpp',stems=st.stems,grades=st.grades,
               widths=widths,max_gap=len(widths),extended=True)

if __name__=='__main__':
    main()
