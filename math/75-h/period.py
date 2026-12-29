"""Replay the two eta products at stable (195,34)."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / '41-incoming37'))
sys.path.insert(0, str(here.parent / '32-prime2-dec26-cut37-lemmas'))
import stable as st
from verify_cut37 import load_s0


def chart_test(S):
    p = st.Product.__new__(st.Product)
    p.S = p.M = S
    p.A = st.Algebra(21)
    assert len(S.rows[20,4]) == 1
    chart = load_s0()
    chain = (2530,4518,7079,10368,14825)
    matrices = ([1,0],[1,0,2,0],[2,4,8,16],[1,2,8,16,0])
    for k, i in enumerate(chain):
        n,s = 115+20*k, 17+4*k
        b = chart['bullets'][i]
        assert (round(b['x']),round(b['y'])) == (n,s)
        if k == 4:
            break
        assert {'l':0,'p':[chain[k+1]]} in chart['prods'][str(i)]
        assert [p.multiply(n,s,1<<j,20,4)
                for j in range(len(S.rows[n,s]))] == matrices[k]
    assert {'i':14825,'j':[15234],'r':3} in chart['diffs']
    b = chart['bullets'][15234]
    assert (round(b['x']),round(b['y']),b['l']) == (194,36,3)
    print('PASS staircase label 14825 in the g^4 image has nonzero d3',flush=True)


def main():
    S = st.Resolution(st.res/'lin38.res')
    chart_test(S)
    st.stems = (151,198)
    st.grades = (23,37)
    widths = (16,15,13,11,9,7,5)
    with TemporaryDirectory() as td:
        path = Path(td)/'inputs'
        with path.open('w') as f:
            st.tables(f,st.Algebra(22))
            st.primary(f,S)
        st.run(path,here/'period.hpp',stems=st.stems,grades=st.grades,
               widths=widths,max_gap=len(widths),extended=True)


if __name__ == '__main__':
    main()
