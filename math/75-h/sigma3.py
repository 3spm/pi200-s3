"""Check the third differential of the sigma preimage of S(196,25)[2]."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent/'41-incoming37'),
                str(here.parent/'32-prime2-dec26-cut37-lemmas')]
import stable as st
from verify_cut37 import load_s0

def main():
    data = load_s0()
    cells = data['bullets']
    loc = {i:tuple(round(c[a]) for a in ('x','y')) for i,c in enumerate(cells)}
    assert loc[5565] == (148,19) and loc[8370] == (168,23)
    assert loc[12349] == (188,27) and loc[12762] == (187,30)
    for i,j in [(5565,8370),(8370,12349)]:
        assert any(u['p']==[j] for u in data['prods'][str(i)])
    assert dict(i=12349,r=3,j=[12762]) in data['diffs']
    S = st.Resolution(st.res/'lin38.res')
    p = st.Product.__new__(st.Product)
    p.S = p.M = S
    p.A = st.Algebra(21)
    def cols(n,s,w,r):
        return [p.multiply(n,s,1<<i,w,r) for i in range(len(S.rows[n,s]))]
    assert cols(148,19,20,4) == [1,0,0,0]
    assert cols(168,23,20,4) == [4,16]
    assert cols(189,24,7,1) == [10,0,0,8,0,0]
    print("PASS primary sigma columns and g-square test for a=1",flush=True)
    st.stems = (158,198)
    st.grades = (17,32)
    widths = (18,17,15,13)
    with TemporaryDirectory() as td:
        path = Path(td)/'input'
        with path.open('w') as f:
            st.tables(f,st.Algebra(22))
            st.primary(f,S)
        st.run(path,here/'sigma3.hpp',stems=st.stems,grades=st.grades,
               widths=widths,max_gap=len(widths),extended=True)

if __name__=='__main__':
    main()
