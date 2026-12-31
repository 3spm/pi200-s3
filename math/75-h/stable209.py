"""Checked extension of the signed sphere calculation to stem 209."""
from collections import defaultdict
import gzip
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
if not __debug__:
    raise RuntimeError('Keep assertions enabled.')
here = Path(__file__).resolve().parent
math = Path.cwd()/'math'
sys.path.insert(0, str(math/'75-h'))
import estables as e

base_load = e.load
stems = (170,209)
grades = (19,38)
widths = (19,18,16,14,12,10,8,7,6,5,4,3)

def load():
    S = base_load()
    A = e.st.Algebra(22)
    indices = {}
    for line in (e.st.res / 'lin38.ids').read_text().splitlines():
        n,s,i,_,k = map(int,line.split())
        indices[n,s,i] = k
    for _,k,n,s,i,_ in e.rows('lin-e.json.gz'):
        assert indices.setdefault((n,s,i),k)==k
    high = {(n,s,i):(serial,k,col)
            for serial,k,n,s,i,col in e.rows('lin-high.json.gz')
            if 199<=n<=209 and 27<=s<=38 and (n>205 or s>36)}
    extra = json.loads(gzip.decompress((here/'lin-209.json.gz').read_bytes()))
    assert len(extra)==490
    previous = -1
    for serial,k,n,s,i,col in extra:
        assert serial>previous and 199<=n<=209 and 19<=s<=38
        assert n>205 or s>36
        previous = serial
        g=n,s,i
        assert col==sorted(col) and (s>19 or not col)
        assert len(S.rows[n,s])==i and g not in S.d
        v={}
        for d,j,m in col:
            f=n+1-d,s-1,j
            assert 1<=d<=21 and f not in v and 0<m<1<<len(A.base[d])
            v[f]=m
        if s>=27:
            shared=[q for q in col if s>27 and n+1-q[0]>=193]
            assert high.pop(g)==(serial,k,shared)
        S.rows[n,s].append(g)
        S.d[g]=v
        indices[g]=k
    assert not high
    for s in range(19,39):
        keys=[indices[g] for n in range(210) for g in S.rows[n,s]]
        assert keys==list(range(len(keys)))
    assert [len(S.rows[n,19]) for n in range(206,210)]==[6,5,4,6]
    for _,_,n,s,i,_ in extra:
        if s<21:continue
        v=defaultdict(int)
        for z,a in S.d[n,s,i].items():
            for h,b in S.d[z].items():
                if n+2-h[0]<=22:
                    v[h]^=A.mulvec(a,b,n+1-z[0],z[0]+1-h[0])
        assert not any(v.values())
    print('PASS 490 additional sphere rows with indices, overlap and primary square',flush=True)
    return S

def source(tmp):
    # Common placement as in a28translate19.py, without the ordinary chart.
    for name in ('test.cpp','linear.hpp','tower.hpp','secondary.hpp'):
        s=(math/'33-secondary'/name).read_text()
        if name=='test.cpp':
            for u,v in [
                ('s.solve(true,l);',''),
                ('for (int p=0; p<=max_gap-2; ++p) {','for (int p=0; p==0; ++p) {'),
                ('if (h==1) p=0;','p=0;'),
                ('for (int p=0; p<=max_gap-g; ++p) stage(g,p);','stage(g,0);')]:
                assert s.count(u)==1
                s=s.replace(u,v)
        (tmp/name).write_text(s)

def run(header):
    old=e.st.run.__globals__['source']
    old_window=e.stems,e.grades,e.widths
    with TemporaryDirectory() as td:
        path=Path(td)
        source(path)
        e.st.run.__globals__['source']=path
        e.load=load
        e.stems,e.grades,e.widths=stems,grades,widths
        try:
            e.run(header)
        finally:
            e.st.run.__globals__['source']=old
            e.load=base_load
            e.stems,e.grades,e.widths=old_window

if __name__=='__main__':
    load()
