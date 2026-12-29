"""Primary stable products used to recover the Hopf image in degree 180."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent/'41-incoming37'),
                str(here.parent/'32-prime2-dec26-cut37-lemmas')]
import stable as st
from verify_cut37 import load_s0


def rows(file):
    for line in (st.res/file).read_text().splitlines():
        yield list(map(int,line.split()))


def main():
    def ids(file):
        return {i:k for n,s,i,j,k in rows(file) if (n,s)==(175,27)}
    assert ids('lin38.ids') == ids('lin45.ids') == {0:226,1:227}
    top = {i:k for n,s,i,j,k in rows('q198.ids') if (n,s)==(176,27) and j}
    assert top == {3:226}
    pinch = [(k,i,j,tail) for k,n,s,i,j,*tail in rows('cmp44w14.txt')
             if (n,s)==(180,28) and i in top]
    assert pinch == [(30155+j,3,j,[30155+j]) for j in range(4)]
    print("PASS zero primary stable Hopf image from U(180,28)")

    data = load_s0()
    cells = data['bullets']
    def pos(i):
        return tuple(round(cells[i][k]) for k in ('x','y'))
    assert pos(14821)==pos(14823)==pos(14825)==(195,33)
    assert pos(15234)==(194,36)
    for i,j in [(10366,14821),(10367,14823),(10368,14825)]:
        assert pos(i)==(175,29)
        assert any(p['p']==[j] for p in data['prods'][str(i)])
    assert cells[14821]['l']==2 and cells[14823]['l']==9000
    assert not any(p['p'] and pos(p['p'][0])==(178,30)
                   for p in data['prods']['10368'])
    assert dict(i=14825,j=[15234],r=3) in data['diffs']
    assert cells[15234]['l']==3
    p=st.Product.__new__(st.Product)
    p.S=p.M=st.Resolution(st.res/'lin38.res')
    p.A=st.Algebra(21)
    assert len(p.S.rows[175,30])==1
    assert len(p.S.rows[195,34])==2
    assert p.multiply(175,30,1,20,4)==1
    print("PASS stable g test on grades 29 and 30")


if __name__ == '__main__':
    main()
