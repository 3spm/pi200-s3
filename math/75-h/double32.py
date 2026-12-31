"""A Moore test for the stable ninth source before multiplication."""
import stable209 as st
from g212 import load_s0

if not __debug__:
    raise RuntimeError('Run with assertions enabled.')


def main():
    d=load_s0()
    def loc(i):
        b=d['bullets'][i]
        return round(b['x']),round(b['y'])
    assert loc(14819)==(196,32) and loc(15442)==(195,36)
    assert {'i':14819,'j':[15442],'r':4} in d['diffs']
    assert [20,4] in d['degs_factors']
    for i,j,n,s in [(7075,10361,156,24),(10361,14819,176,28)]:
        assert loc(i)==(n,s) and loc(j)==(n+20,s+4)
        assert [q['p'] for q in d['prods'][str(i)]
                if q['p'] and loc(q['p'][0])==loc(j)]==[[j]]
    r=st.e.st
    p=r.Product.__new__(r.Product)
    p.A=r.Algebra(21)
    p.M=r.Resolution(r.res/'lin38.res',hi=196)
    p.S=r.Resolution(r.res/'lin38.res',hi=20)
    for n,s,col in [(156,24,[2,4,8,0,32]),(176,28,[17,2,4,16,0,0])]:
        assert [p.multiply(n,s,1<<i,20,4)
                for i in range(len(p.M.rows[n,s]))]==col
    print('PASS nonzero fourth arrow on g squared image',flush=True)
    import gzip,json,g212
    from collections import defaultdict
    S=g212.load()
    A=r.Algebra(22)
    extra=json.loads(gzip.decompress((st.here/'lin-216-19.gz').read_bytes()))
    assert len(extra)==191
    previous=-1
    for serial,k,n,s,j,col in extra:
        assert previous<serial and 210<=n<=216 and 19<=s<=23
        previous=serial
        x=n,s,j
        if s<23:
            assert len(S.rows[n,s])==j and x not in S.d
            S.rows[n,s].append(x)
        else:
            assert S.rows[n,s][j]==x and S.d[x]=={}
        assert sum(len(S.rows[m,s]) for m in range(n))+j==k
        assert col==sorted(col) and (s>19 or not col)
        S.d[x]={(n+1-d,s-1,i):a for d,i,a in col}
        assert len(S.d[x])==len(col)
        for d,i,a in col:
            assert 1<=d<=21 and 0<a<1<<len(A.base[d])
            assert (n+1-d,s-1,i) in S.d
    for x,c in S.d.items():
        n,s,j=x
        if not (210<=n<=216 and 21<=s<=24):continue
        v=defaultdict(int)
        for z,a in c.items():
            for h,b in S.d[z].items():
                if n+2-h[0]<=22:
                    v[h]^=A.mulvec(a,b,n+1-z[0],z[0]+1-h[0])
        assert not any(v.values())
    print('PASS 191 primary columns, indices and primary square',flush=True)
    from tempfile import TemporaryDirectory
    from pathlib import Path
    import eta25
    eta25.base=lambda:S
    st.e.load=eta25.lower
    st.e.stems=(160,216)
    st.e.grades=(11,36)
    st.e.moore.changes.append((195,20,0,2))
    st.e.widths=(19,18,16,14,12,10,9,8,7,6,5)
    with TemporaryDirectory() as td:
        tmp=Path(td)
        st.source(tmp)
        p=tmp/'tower.hpp'
        token='group[m][s+g]) visit(x,y);'
        s=p.read_text()
        assert s.count(token)==1
        p.write_text(s.replace(token,'''group[m][s+g])
                     if(m+(g-1)/2<=(s>=19?216:s>=16?205:198)) visit(x,y);'''))
        st.e.st.run.__globals__['source']=tmp
        st.e.run(st.here/'double32.hpp')


if __name__=='__main__':
    main()
