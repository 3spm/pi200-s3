"""Check the two short stable arrivals for the last doubling test."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / '41-incoming37'))
import stable as st


def pinch():
    def data(name):
        with (st.res / name).open() as f:
            for line in f:
                yield tuple(map(int, line.split()))
    lin = [x for n,s,i,k,x in data('lin38.ids') if (n,s)==(195,33)]
    assert len(lin) == 5
    q = {i:x for n,s,i,k,x in data('q198.ids') if (n,s)==(196,33) and k}
    assert q == dict(enumerate(lin,3))
    columns = {(i,j):terms[:-1] for v,n,s,i,j,*terms in data('cmp44w14.txt')
               if (n,s)==(200,34) and terms and terms[-1]==v}
    for i in range(3,7):
        for j in (1,2):
            assert columns[i,j] == ([0] if (i,j)==(5,1) else [])
    print('PASS pinch of X34[6] has S(195,33) symbol 4 modulo 16',flush=True)


def main():
    pinch()
    st.stems = (151,198)
    st.grades = (20,37)
    widths = (16,15,13,11,9,7,5)
    with TemporaryDirectory() as td:
        p = Path(td)/'inputs'
        with p.open('w') as f:
            st.tables(f,st.Algebra(22))
            st.primary(f,st.Resolution(st.res/'lin38.res'))
        st.run(p,here/'stable34.hpp',stems=st.stems,grades=st.grades,
               widths=widths,max_gap=len(widths),extended=True)


if __name__ == '__main__':
    main()
