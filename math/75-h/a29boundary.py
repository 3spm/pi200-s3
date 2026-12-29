"""Verify the connecting image in stem 195 via the stable Moore target."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'74-global'))
import parity

def tags():
    def rows(file):
        for line in (parity.st.res/file).read_text().splitlines():
            yield tuple(map(int,line.split()))
    ids={(n,s,k):1<<i for n,s,i,_,k in rows('lin38.ids')}
    cells={(n,s,1<<i):(c,ids[n-c,s,k]) for n,s,i,c,k in rows('q198.ids')
           if (n,s) in ((197,12),(196,16))}
    assert cells[197,12,4]==(1,8)
    assert [cells[196,16,1<<i] for i in range(9)]==[
        (0,1),(0,2),(0,4),(1,2),(1,4),(1,8),(1,16),(1,64),(1,128)]
    print("PASS top cells labelled 4 and 64 in the Lin basis",flush=True)

def main():
    tags()
    st=parity.st
    with TemporaryDirectory() as td:
        path=Path(td)/'primary'
        path.write_text(next(parity.inputs()))
        st.run(path,here/'a29boundary.hpp',stems=st.stems,grades=st.grades,
               widths=parity.widths,max_gap=len(parity.widths),extended=True)

if __name__=='__main__':
    main()
