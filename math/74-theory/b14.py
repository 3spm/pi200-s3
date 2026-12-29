"""The eta restriction on the actual stable Moore image, through grade 15."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
from functools import reduce
from operator import xor

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / '57-moore'))
from replay import ordinary as ordinary_base
import stable as st


def compare():
    def rows(file):
        with (st.res / file).open() as src:
            for line in src:
                yield tuple(map(int, line.split()))
    values, free, B = {0: 1}, 0, {}
    for v,n,s,j,i,*terms in rows('cmp44w14.txt'):
        if terms:
            assert terms.pop() == v
            b = reduce(xor,(values[h] for h in terms),0)
        else:
            free += 1
            b = 1 << free
        values[v] = b
        B[n,s,j,i] = b
    ids = {(n,s,k):1<<i for n,s,i,t,k in rows('lin38.ids')}
    labels = {(n,s,1<<i):(t,ids.get((n-t,s,k))) for n,s,i,t,k in rows('q198.ids')}
    assert labels[195,11,4] == (0,4)
    assert labels[195,11,8] == (1,1)
    assert labels[197,12,1] == (0,4)
    assert labels[196,14,16] == (0,64)
    assert labels[195,13,4] == (0,4)
    assert [j for (n,s,j),(t,k) in labels.items() if (n,s,t)==(196,15,0)] == [1,2]

    def image(n,s,m):
        return sum(j for a,b,j in labels if (a,b)==(n-4,s-1)
                   and reduce(xor,(B[n,s,j.bit_length()-1,i]
                                   for i in range(m.bit_length()) if m>>i&1),0))
    assert image(199,12,1) == 12
    assert image(198,16,1152) == image(200,13,32) == 0
    for i in range(9):
        if i!=7:
            assert image(200,15,1<<i)==0
    for i in range(4):
        assert image(200,16,1<<i)==0
    assert image(199,17,8)==0
    print('PASS stable Moore comparison on the ordinary inputs',flush=True)


def stable(file, grades, widths):
    st.stems, st.grades = (157,198), grades
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / 'input'
        with path.open('w') as f:
            st.tables(f,st.Algebra(22))
            st.primary(f,st.Resolution(st.res / file))
        st.run(path,here/'b14.hpp',stems=st.stems,grades=grades,
               widths=widths,max_gap=len(widths),extended=True)


def ordinary():
    # The ordinary chart uses the proved parameter relations in section 67.
    driver = ordinary_base.__globals__
    old = driver['run']
    def run(*args, **kwargs):
        return old(*args, **kwargs, stage_equations=here.parent / '67-chi/refine.hpp')
    driver['run'] = run
    try:
        ordinary_base(here/'b14.hpp', widths=(22,21,19,17,15))
    finally:
        driver['run'] = old


if __name__ == '__main__':
    compare()
    stable('lin38.res',(8,18),(16,15,13,11,9))
    stable('q198.res',(10,21),(16,15,13,11))
    ordinary()
