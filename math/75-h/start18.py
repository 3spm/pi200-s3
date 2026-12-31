"""Early signed stable input for the reduction at grade 18."""
from pathlib import Path
from tempfile import TemporaryDirectory
import stable209
st=stable209.e.st
here=Path(__file__).resolve().parent
def main():
    st.stems=(175,198)
    st.grades=(13,29)
    widths=(14,13,11,9,7,6,5,4,3,2)
    with TemporaryDirectory() as td:
        t=Path(td)
        src=t/'input'
        stable209.source(t)
        st.run.__globals__['source']=t
        with src.open('w') as f:
            st.tables(f,st.Algebra(22))
            st.primary(f,st.Resolution(st.res/'lin38.res'))
        st.run(src,here/'start18.hpp',stems=st.stems,grades=st.grades,
               widths=widths,max_gap=len(widths),extended=True)

if __name__=='__main__':
    main()
