"""Check the stable Hopf image of the terminal class through page eight."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent/'41-incoming37'),
                str(here.parent/'32-prime2-dec26-cut37-lemmas')]
import stable as st
from verify_cut37 import load_s0


def primary():
    def data(name):
        with (st.res/name).open() as f:
            for line in f:
                yield tuple(map(int,line.split()))
    lin = [x for n,s,i,k,x in data('lin38.ids') if (n,s)==(195,34)]
    assert len(lin) == 2
    top = {i:x for n,s,i,k,x in data('q198.ids') if (n,s)==(196,34) and k}
    assert top == dict(enumerate(lin,4))
    cols = {(i,j):set(terms[:-1]) for v,n,s,i,j,*terms in data('cmp44w14.txt')
            if (n,s)==(200,35) and terms and terms[-1]==v}
    for i in top:
        assert cols[i,0]^cols[i,2]^cols[i,4] == {0}
    print("PASS pinch of v has stable symbol 3",flush=True)


def chart():
    data = load_s0()
    cells = data['bullets']

    def loc(i):
        return tuple(round(cells[i][a]) for a in ('x','y'))

    def ids(n,s):
        return [i for i in range(len(cells)) if loc(i)==(n,s)]

    assert loc(13849)==(196,27) and loc(14219)==(195,30)
    for i,r,j in [(14024,2,14217),(14025,2,14218),(13849,3,14219),
                  (15043,2,15233)]:
        assert dict(i=i,r=r,j=[j]) in data['diffs']
    assert ids(195,34)==[15042,15043] and cells[15042]['l']==9980
    assert ids(195,30)==list(range(14217,14223))
    assert [cells[i]['b'] for i in ids(195,30)] == [[2],[3,4],[1],[0],[4],[5]]
    assert [i for i in ids(195,30) if cells[i]['l']==2]==[14217,14218]
    for i,j in [(14028,14218),(14030,14221),(14031,14222)]:
        assert loc(i)==(195,29)
        assert any(p['p']==[j] for p in data['prods'][str(i)])
    print("PASS third image independent of the second images and the h0 image",flush=True)


def main():
    primary()
    chart()
    st.stems=(151,198)
    st.grades=(16,37)
    widths=(16,15,13,11,9,7,5)
    with TemporaryDirectory() as td:
        path=Path(td)/'input'
        with path.open('w')as f:
            st.tables(f,st.Algebra(22))
            st.primary(f,st.Resolution(st.res/'lin38.res'))
        st.run(path,here/'v.hpp',stems=st.stems,grades=st.grades,
               widths=widths,max_gap=len(widths),extended=True)


if __name__=='__main__':
    main()
