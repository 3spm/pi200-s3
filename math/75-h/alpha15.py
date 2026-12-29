"""A second Moore extension of the pinched alpha input."""
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
if not __debug__:
    raise RuntimeError('Use assertions')
here=Path(__file__).resolve().parent
math=here.parent
sys.path.insert(0,str(math/'41-incoming37'))
import stable as st
def primary():
    from v23 import upper, data
    def rows(name):
        for line in (data/name).read_text().splitlines():
            yield tuple(map(int,line.split()))
    lin={(n,s,k):1<<i for n,s,i,t,k in rows('lin38.ids')}
    labels={(n,s,1<<i):(t,lin[n-t,s,k]) for n,s,i,t,k in rows('q198.ids')
            if n in (180,181) and s<=17}
    assert [labels[180,17,i] for i in (16,32,64,128)]==[(1,1),(1,2),(1,4),(1,8)]
    assert [labels[181,12,i] for i in (1,2,4,8)]==[(0,1),(0,4),(1,1),(1,4)]
    assert [labels[181,14,i] for i in (4,8,16)]==[(1,1),(1,2),(1,8)]
    B=upper.comparison.read(data/'cmp44w14.txt')
    inputs={i for n,s,j,i in B if (n,s)==(184,18)}
    assert inputs==set(range(6))
    assert all(B[184,18,j,i]==(i==0 and j in (5,6))
               for i in inputs for j in range(8))
    print('PASS primary Moore labels and B(U184.18) columns',flush=True)

def run(res,stems,grades,widths):
    with TemporaryDirectory() as folder:
        path=Path(folder)/'primary'
        st.stems,st.grades=stems,grades
        with path.open('w') as f:
            st.tables(f,st.Algebra(22))
            st.primary(f,st.Resolution(st.res/res))
        hdr=here/'alpha15.hpp'
        st.run(path,hdr,stems=stems,grades=grades,widths=widths,max_gap=len(widths),extended=True)
if __name__=='__main__':
    primary()
    run('lin38.res',(169,198),(7,20),(16,15,13,11,9))
