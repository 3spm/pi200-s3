"""Check the stable pinch on the one-coordinate sphere test."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
math = here.parent
sys.path.insert(0,str(math/'41-incoming37'))
import stable as st
sys.path.insert(0,str(math/'32-prime2-dec26-cut37-lemmas'))
from verify_cut37 import load_s0


def rows(name):
    with (st.res/name).open() as f:
        for line in f:
            yield tuple(map(int,line.split()))


def pinch():
    def ids(name):
        return {i:x for n,s,i,j,x in rows(name) if (n,s)==(174,29)}
    assert ids('lin38.ids') == ids('lin45.ids') == {j:208+j for j in range(5)}
    top = {i:x for n,s,i,j,x in rows('q198.ids') if (n,s)==(175,29) and j}
    assert top == {4:208,5:209,6:210,7:211}
    values,result = {0:1},{}
    for k,n,s,i,j,*tail in rows('cmp44w14.txt'):
        if (n,s)==(179,30) and i in top:
            assert tail[-1]==k
            values[k] = 0
            for t in tail[:-1]:
                values[k] ^= values[t]
            result[i,j] = values[k]
    tests = (5,16,32,0)
    for i in top:
        for j in range(6):
            assert result[i,j] == ((tests[i-4]>>j)&1)
    print("PASS the four stable pinch coordinates")


def arrows():
    c = load_s0()
    b = c['bullets']
    def pos(i):
        return round(b[i]['x']),round(b[i]['y'])
    for s,w in [(30,[10369,10370,10371]),(31,[10569])]:
        assert [i for i in range(len(b)) if pos(i)==(174,s)] == w
    arrows = {d['i']:(d['j'],d['r']) for d in c['diffs']}
    for i,j,r in [(10181,10369,2),(10370,10900,4),
                  (10371,10570,2),(10180,10569,3)]:
        assert arrows[i]==([j],r)
        assert (b[i]['l'],b[j]['l'])==(10000-r,r)
        n,s = pos(i)
        assert pos(j)==(n-1,s+r)
    assert pos(10180)==pos(10181)==(175,28)
    assert [i for i in range(len(b)) if pos(i)==(171,35)] == [10753,10754,10755,10756]
    for i,j,r in [(10753,11271,4),(10754,10910,2),(10755,10911,2),(10756,10912,2)]:
        assert arrows[i]==([j],r)
        assert (b[i]['l'],b[j]['l'])==(10000-r,r)
        assert pos(j)==(170,35+r)
    print("PASS the stable rows in (174,30) and (174,31)")


def products():
    p = st.Product.__new__(st.Product)
    p.S = p.M = st.Resolution(st.res/'lin38.res')
    p.A = st.Algebra(21)
    for n,s,w,r,cols in [(195,31,1,1,[0,0,0,0]),(175,32,20,4,[1,2,4,8,0])]:
        assert len(p.S.rows[w,r]) == 1
        assert [p.multiply(n,s,1<<i,w,r) for i in range(len(p.S.rows[n,s]))] == cols
    print("PASS eta on S(195,31) and g on S(175,32)")


def signed():
    st.stems,st.grades = (166,198),(24,37)
    with TemporaryDirectory() as wd:
        path = Path(wd)/'input'
        with path.open('w') as f:
            st.tables(f,st.Algebra(22))
            st.primary(f,st.Resolution(st.res/'lin38.res'))
        st.run(path,here/'right_stable.hpp',stems=st.stems,grades=st.grades,
               widths=(14,12,10,8,6),max_gap=5,extended=True,limit=22)


if __name__ == '__main__':
    pinch()
    arrows()
    products()
    signed()
