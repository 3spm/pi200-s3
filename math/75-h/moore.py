"""Lift the stable symbol S(196,24)[4] by an eta product."""
from collections import defaultdict
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError('Run this calculation with assertions enabled.')

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / '41-incoming37'))
import stable as st

stems = (145,198)
grades = (14,36)
widths = (18,17,15,13,11,9,7,5,3)
changes = [(195,23,0,4), (195,24,1,2), (195,25,2,3)]


def change(edges, basis):
    for n,s,i,j in basis:
        # Replace unit i by i+j, on the source and target of the
        # primary matrix. Each elementary change is involutory.
        out = defaultdict(int, edges)
        for (m,t,a,p,b), q in edges.items():
            if (m,t,a)==(n,s,j):
                out[m,t,i,p,b] ^= q
            if (p,t+1,b)==(n,s,i):
                out[m,t,a,p,j] ^= q
        edges = {k:v for k,v in out.items() if v}
    return edges


def write(path):
    S = st.Resolution(st.res/'lin38.res')
    def keep(n,s):
        return stems[0]<=n<=stems[1] and grades[0]<=s<=grades[1]
    cells = [(n,s,len(row)) for (n,s),row in S.rows.items() if keep(n,s) and row]
    original = {}
    for (m,t,j), col in S.d.items():
        if keep(m,t):
            for (n,s,i), q in col.items():
                if keep(n,s) and m+1-n<=21:
                    assert t==s+1 and m>=n
                    original[n,s,i,m,j] = q
    edges = change(original,changes)
    assert change(edges,reversed(changes)) == original
    with path.open('w') as f:
        st.tables(f,st.Algebra(22))
        print(len(cells),file=f)
        for row in cells:
            print(*row,file=f)
        print(len(edges),file=f)
        for k in sorted(edges,key=lambda k:(k[1],k[3],k[4],k[0],k[2])):
            print(*k,edges[k],file=f)
        print(-1,-1,file=f)


def main():
    with TemporaryDirectory() as td:
        path = Path(td)/'inputs'
        write(path)
        st.run(path,here/'moore.hpp',stems=stems,grades=grades,
               widths=widths,max_gap=len(widths),extended=True)


if __name__=='__main__':
    main()
