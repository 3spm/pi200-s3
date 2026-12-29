"""Check two short exact obstruction tests for the class 10366."""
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
    def prod(i,n,s,*js):
        p = [u['p'] for u in data['prods'].get(str(i),[])
             if u['p'] and loc[u['p'][0]]==(n,s)]
        assert p==([list(js)] if js else [])
    def diff(i,r,j):
        assert dict(i=i,r=r,j=[j]) in data['diffs']
    assert loc[11410]==(185,25) and loc[11785]==(184,28)
    assert cells[11785]['l']==3
    diff(11410,3,11785)
    assert [i for i in loc if loc[i]==(176,20)]==list(range(9057,9062))
    diff(9060,2,9188)
    diff(9061,2,9189)
    diff(8881,2,9057)
    assert loc[8482]==(173,19) and cells[8482]['l']==9995
    prod(8482,176,20,9058)
    prod(9057,177,21)
    prod(9058,177,21)
    prod(9059,177,21,9338)
    S = st.Resolution(st.res/'lin38.res')
    p = st.Product.__new__(st.Product)
    p.S = p.M = S
    p.A = st.Algebra(21)
    def cols(n,s,w,r):
        return [p.multiply(n,s,1<<i,w,r) for i in range(len(S.rows[n,s]))]
    assert cols(176,20,1,1)==[0,0,4,0,0]
    assert cols(173,19,20,4)==[1,0,0,0,0]
    print('PASS chart differential, products and kernel tests',flush=True)
    for stems,grades,widths in [((159,191),(17,31),(15,14,12,10,8,6)),
                               ((177,198),(18,31),(15,14,12,10))]:
        st.stems,st.grades = stems,grades
        with TemporaryDirectory() as td:
            path = Path(td)/'input'
            with path.open('w') as f:
                st.tables(f,st.Algebra(22))
                st.primary(f,S)
            st.run(path,here/'garrival.hpp',stems=stems,grades=grades,
                   widths=widths,max_gap=len(widths),extended=True)

if __name__=='__main__':
    main()
