"""Check the low stable Moore symbols in the Lin and Moore resolutions."""
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
if not __debug__:
    raise RuntimeError('Use assertions')
here=Path(__file__).resolve().parent
math=here.parent
sys.path.insert(0,str(math/'41-incoming37'))
import stable as st
def labels():
    lin={}
    for row in (st.res/'lin38.ids').read_text().splitlines():
        n,s,i,t,k=map(int,row.split())
        lin[n,s,k]=1<<i
    tags={(n,s,1<<i):(t,lin.get((n-t,s,k))) for n,s,i,t,k in
          (map(int,r.split()) for r in (st.res/'q198.ids').read_text().splitlines())}
    assert tags[195,11,4]==(0,4)
    assert [tags[195,12,b] for b in [8,16,32]]==[(1,1),(1,2),(1,4)]
    assert [j for (n,s,j),(t,k) in tags.items() if (n,s,t)==(195,12,1)]==[8,16,32]
    import v23
    B=v23.upper.comparison.read(st.res/'cmp44w14.txt')
    def support(n,s,i):
        return sum(j for a,b,j in tags if (a,b)==(n-4,s-1) and B[n,s,j.bit_length()-1,i])
    assert support(199,12,1)==4
    assert support(198,17,2)==0
    print("PASS Moore comparison on Y12[2] and T17[4], pinch labels",flush=True)

def run(res,stems,grades,widths):
    with TemporaryDirectory() as folder:
        path=Path(folder)/'primary'
        st.stems,st.grades=stems,grades
        with path.open('w') as f:
            st.tables(f,st.Algebra(22))
            st.primary(f,st.Resolution(st.res/res))
        hdr=here/'betay.hpp'
        st.run(path,hdr,stems=stems,grades=grades,widths=widths,max_gap=len(widths),extended=True)
if __name__=='__main__':
    labels()
    run('lin38.res',(157,198),(8,18),(16,15,13,11,9))
    run('q198.res',(157,198),(10,23),(16,15,13,11,9))
