"""Two stable inputs for the second row at 19, independently of chart arrows."""
import gzip
import json
import sys
from collections import defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here=Path(__file__).resolve().parent
d=Path.cwd()/'math/75-h'
sys.path.insert(0,str(d))
from ninth_symmetry import estables as e,prepare
import g213
st=e.st
stems=(177,216)
grades=(16,32)
widths=(23,21,19,17,15,13,11,9,7,5)
changes=e.moore.changes+[(195,20,0,2)]

def load():
    S=g213.load()
    A=st.Algebra(25)
    rows=json.loads(gzip.decompress((here/'lin-bcols.json.gz').read_bytes()))
    assert len(rows)==1476 and sum(len(x[5]) for x in rows)==65940
    last=-1
    overlap=0
    for serial,k,n,s,i,v in rows:
        assert last<serial and 199<=n<=216 and 16<=s<=32
        last=serial
        key=(n,s,i)
        assert v==sorted(v) and (s>16 or not v)
        col={(n+1-r,s-1,j):a for r,j,a in v}
        assert len(col)==len(v)
        for r,j,a in v:
            assert 1<=r<=25 and 0<a<1<<len(A.base[r])
            assert n+1-r>=177 and (n+1-r,s-1,j) in S.d
        if key in S.d:
            assert S.rows[n,s][i]==key
            if S.d[key]:
                old={u:z for u,z in S.d[key].items() if u[0]>=177 and n+1-u[0]<=21}
                assert old=={u:z for u,z in col.items() if n+1-u[0]<=21}
                overlap+=1
        else:
            assert i==len(S.rows[n,s])
            S.rows[n,s].append(key)
        assert k==i+sum(len(S.rows[m,s]) for m in range(n))
        S.d[key]=col
    print('PASS 1476 stable cells,',overlap,'previous nonempty columns checked',flush=True)
    return S,A

def write(p):
    S,A=load()
    cells=sorted([(n,s,len(v)) for (n,s),v in S.rows.items()
                  if 177<=n<=216 and 16<=s<=32 and v],key=lambda q:(q[1],q[0]))
    assert len(cells)==679 and sum(q[2]for q in cells)==3085
    original={(n,s,i,m,j):v for (m,t,j),col in S.d.items()
              if 177<=m<=216 and 17<=t<=32 for (n,s,i),v in col.items()
              if 177<=n and m+1-n<=25}
    edges=e.moore.change(original,changes)
    assert len(edges)==85235 and e.moore.change(edges,reversed(changes))==original
    by=defaultdict(list)
    for (n,s,i,m,j),v in edges.items():by[m,s+1,j].append((n,s,i,v))
    for (m,t,j),col in by.items():
        row=defaultdict(int)
        for n,s,i,v in col:
            for r,b,k,w in by.get((n,s,i),()):
                if m+2-r<=25:
                    row[r,b,k]^=A.mulvec(v,w,m+1-n,n+1-r)
        assert not any(row.values())
    print('PASS primary square through degree 25 on 3085 cells after changing basis',flush=True)
    with p.open('w') as f:
        st.tables(f,A)
        print(len(cells),file=f)
        for q in cells:print(*q,file=f)
        print(len(edges),file=f)
        for k in sorted(edges,key=lambda q:(q[1],q[3],q[4],q[0],q[2])):
            print(*k,edges[k],file=f)
        print(-1,-1,file=f)

def run():
    with TemporaryDirectory()as td:
        t=Path(td)
        prepare(t)
        (t/'sigma_common.hpp').write_text((d.parent/'66-hidden19/sigma_common.hpp').read_text())
        code='#define GAUGE_STABLE\n#define STABLE_INPUT19\n'
        for name,f in [('gauge19','fourth'),('input19','change_of_placement')]:
            h=(d/(name+'.hpp')).read_text()
            if f!='fourth':h=h.replace('#include "sigma_common.hpp"','')
            assert h.count('void check(')==1
            code+=h.replace('void check(',f'void {f}(')+'\n'
        (t/'bcols.hpp').write_text(code+(here/'bcols.hpp').read_text())
        path=t/'input'
        write(path)
        st.run(path,t/'bcols.hpp',stems=stems,grades=grades,widths=widths,
               max_gap=len(widths),extended=True,limit=25)

if __name__=='__main__':run()
