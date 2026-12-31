"""Check a stable obstruction after multiplication by bar-kappa."""
from collections import defaultdict
from pathlib import Path
import gzip
import json
import sys
from tempfile import TemporaryDirectory
import stable209 as base

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'32-prime2-dec26-cut37-lemmas'))
from verify_cut37 import load_s0
st=base.e.st

def load():
    S=base.load()
    A=st.Algebra(22)
    rows=json.loads(gzip.decompress((here/'lin-216.gz').read_bytes()))
    assert len(rows)==624
    last=-1
    high={(n,s,j):(i,k,c) for i,k,n,s,j,c in base.e.rows('lin-high.json.gz')
          if n>=210 and s<=38}
    for i,k,n,s,j,c in rows:
        assert i>last and 210<=n<=216 and 23<=s<=38 and c==sorted(c)
        last=i
        g=n,s,j
        assert len(S.rows[n,s])==j and g not in S.d
        assert sum(len(S.rows[t,s]) for t in range(n+1))==k
        assert not c or s>23
        if s>=27:
            assert high.pop(g)==(i,k,[t for t in c if s>27 and n+1-t[0]>=193])
        S.rows[n,s].append(g)
        S.d[g]={(n+1-d,s-1,z):m for d,z,m in c}
        assert len(c)==len(S.d[g])
        for d,z,m in c:
            assert 1<=d<=21 and 0<m<1<<len(A.base[d])
            assert (n+1-d,s-1,z) in S.d
    assert not high
    for i,k,n,s,j,c in rows:
        if s<=24:continue
        v=defaultdict(int)
        for z,a in S.d[n,s,j].items():
            for h,b in S.d[z].items():
                if n+2-h[0]<=22:
                    v[h]^=A.mulvec(a,b,n+1-z[0],z[0]-h[0]+1)
        assert not any(v.values())
    p=st.Product.__new__(st.Product)
    p.A=st.Algebra(21)
    p.M=S
    p.S=st.Resolution(st.res/'lin38.res',hi=20)
    def cols(n,s):
        return [p.multiply(n,s,1<<i,20,4) for i in range(len(S.rows[n,s]))]
    assert cols(193,23)==[2,0]
    assert cols(192,29)==[1,2,32,32,8,16]
    print('PASS 624 additional sphere rows, overlap, primary square and two products',flush=True)
    return S

def chart():
    d=load_s0()
    def loc(i):
        b=d['bullets'][i]
        return round(b['x']),round(b['y'])
    assert loc(12536)==(193,23) and loc(17463)==(213,27) and loc(16976)==(214,24)
    assert [20,4] in d['degs_factors']
    assert [q['p'] for q in d['prods']['12536'] if q['p'] and loc(q['p'][0])==(213,27)]==[[17463]]
    assert {'i':16976,'r':3,'j':[17463]} in d['diffs']
    print('PASS chart third image and product',flush=True)

def run():
    chart()
    e=base.e
    e.load=load
    e.stems=(174,216)
    e.grades=(23,38)
    e.widths=tuple(range(19,7,-1))
    with TemporaryDirectory() as td:
        tmp=Path(td)
        base.source(tmp)
        e.st.run.__globals__['source']=tmp
        e.run(here/'g212.hpp')
if __name__=='__main__':run()
