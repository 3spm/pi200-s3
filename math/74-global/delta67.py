"""Finite removal of a Moore class by the product of Delta^2 c_1 and h_7."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent / '41-incoming37'),
                str(here.parent / '32-prime2-dec26-cut37-lemmas')]
from verify_cut37 import load_s0
import stable as st


def chart():
    s0 = load_s0()
    cells = s0['bullets']

    def loc(i):
        b = cells[i]
        return round(b['x']), round(b['y'])

    def group(n,s):
        return [i for i in range(len(cells)) if loc(i) == (n,s)]

    def mon(i):
        b = cells[i]
        assert len(b['b']) == 1
        return s0['basis'][b['i0']+b['b'][0]]

    def h0(i):
        n,s = loc(i)
        return [r['p'] for r in s0['prods'].get(str(i),[])
                if loc(r['p'][0]) == (n,s+1)]

    assert group(127,1) == [2259] and mon(2259) == [324,1]
    assert group(126,2) == [2260] and mon(2260) == [69,2]
    assert cells[2260]['l'] == 9993
    assert group(126,3) == [2317] and h0(2260) == [[2317]]
    assert group(126,4) == [2385,2386] and cells[2385]['l'] == 2
    assert group(126,5) == [2442] and cells[2442]['l'] == 2
    assert loc(2384) == (127,3)
    assert cells[2503]['l'] == 3 and loc(2503) == (125,7)
    for i,r,j in [(2259,2,2317),(2316,2,2385),(2386,3,2503),(2384,2,2442)]:
        assert dict(i=i,r=r,j=[j]) in s0['diffs']
    assert group(67,11) == [673,674] and group(67,12) == [697]
    assert h0(673) == [[697]] and not h0(674) and mon(674) == [114,1]
    assert loc(10628) == (194,12)
    assert mon(10628) == mon(674)+mon(2259)
    assert group(194,11) == list(range(10481,10485))
    assert [h0(i) for i in group(194,11)] == [
        [[10625]], [[10626,10627]], [[10626]], [[10627]]]
    labels = {}
    with (st.res/'lin38.ids').open() as f:
        for line in f:
            n,s,i,t,k = map(int,line.split())
            labels[n,s,k] = 1<<i
    top = {}
    with (st.res/'q198.ids').open() as f:
        for line in f:
            n,s,i,t,k = map(int,line.split())
            if (n,s,t)==(195,12,1):
                top[1<<i] = labels[n-1,s,k]
    assert top == {8:1,16:2,32:4}
    print('PASS finite h_7 lift through 5 and product outside the h_0 image',flush=True)


def sphere(stems,grades,widths):
    st.stems,st.grades=stems,grades
    with TemporaryDirectory() as work:
        src = Path(work) / 'sphere'
        with src.open('w') as out:
            st.tables(out,st.Algebra(22))
            st.primary(out,st.Resolution(st.res/'lin38.res'))
        st.run(src,here/'delta67.hpp',stems=stems,grades=grades,
               widths=widths,max_gap=len(widths),extended=True)


if __name__ == '__main__':
    chart()
    sphere((47,71),(6,21),(14,13,11,9,7,5))
    sphere((166,198),(8,21),(16,15,13,11,9))
