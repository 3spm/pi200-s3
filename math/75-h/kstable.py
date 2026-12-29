"""Signed stable tests for the kappa product, in Lin resolution coordinates."""
from collections import defaultdict
from pathlib import Path
import gzip
import json
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'41-incoming37'))
import stable as st

stems = (193,216)
grades = (27,40)
widths = (16,15,13,11,9,7)


def load():
    rows = json.loads(gzip.decompress((here/'lin-high.json.gz').read_bytes()))
    A = st.Algebra(22)
    L = st.Resolution(st.res/'lin38.res')
    T = st.Resolution(st.res/'lin45.res')
    S = st.Resolution.__new__(st.Resolution)
    S.d, S.rows = {}, defaultdict(list)
    previous = -1
    for serial,idx,n,s,i,column in rows:
        assert previous < serial and stems[0]<=n<=stems[1] and grades[0]<=s<=grades[1]
        previous = serial
        g = (n,s,i)
        assert len(S.rows[n,s])==i and idx>=i
        S.rows[n,s].append(g)
        v = S.d[g] = {}
        for d,j,m in column:
            f = (n+1-d,s-1,j)
            assert 1<=d<=21 and f not in v and stems[0]<=f[0]
            assert 0<m<1<<len(A.base[d])
            v[f] = m
        if s==grades[0]:
            assert not v
        elif g in L.d or g in T.d:
            col = L.d[g] if g in L.d else T.d[g]
            assert v=={f:a for f,a in col.items() if stems[0]<=f[0] and n+1-f[0]<=21}
    assert len(S.d)==1715
    for g,col in S.d.items():
        v = defaultdict(int)
        for z,a in col.items():
            for h,b in S.d[z].items():
                if g[0]+2-h[0]<=22:
                    v[h] ^= A.mulvec(a,b,g[0]+1-z[0],z[0]+1-h[0])
        assert not any(v.values())
    p = st.Product.__new__(st.Product)
    p.S, p.M, p.A = L,S,st.Algebra(21)
    def products(n,s,w,r):
        return [p.multiply(n,s,1<<i,w,r) for i,_ in enumerate(S.rows[n,s])]
    assert products(195,33,14,4)==[0,0,32,8,16]
    assert products(210,34,0,1)==[32,256,128,0]
    assert products(209,34,0,1)==[2,0,8,0,0]
    assert products(209,34,1,1)==[288,0,1,0,0]
    assert products(195,34,20,4)==[1,4]
    assert products(196,32,20,4)==[64,1,2,16,4]
    print('PASS high stable primary complex, overlaps and products',flush=True)
    return A,S


def main():
    A,S=load()
    st.stems,st.grades=stems,grades
    with TemporaryDirectory() as work:
        path=Path(work)/'input'
        with path.open('w') as f:
            st.tables(f,A)
            st.primary(f,S)
        st.run(path,here/'kstable.hpp',stems=stems,grades=grades,widths=widths,
               max_gap=len(widths),extended=True)


if __name__=='__main__':
    main()
