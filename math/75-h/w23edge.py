"""Ordinary degree 202 at 23 and the marked R comparison at 31."""
from collections import Counter
import gzip
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import h30sigma
import h30B
import mixed_low as m

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
math = here.parent


def mixed(dim, cmp):
    lo, hi, first, last = 187, 204, 26, 36
    raw = {}
    for path in ('44-doubling/primary28','49-targets/primary','70-grade21/primary','73-doubles/extra'):
        for n,s,i,col in json.loads(gzip.decompress((math/(path+'.json.gz')).read_bytes())):
            if lo<=n<=hi and first-2<=s<=last:
                row = raw.setdefault((n,s,i),{})
                for d,k,v in col:
                    if d<=21:
                        assert row.setdefault((d,k),v)==v

    def block(shift):
        return [(n,s+shift,i,[(d,k,v) for (d,k),v in row.items() if s+shift>first and n+1-d>=lo])
                for (n,s,i),row in raw.items() if first<=s+shift<=last]

    A,B = block(0),block(2)
    a,b = (Counter((n,s) for n,s,i,col in L) for L in (A,B))
    cells = A+[(n,s,i+a[n,s],[(d,k+a[n+1-d,s-1],v) for d,k,v in col])
               for n,s,i,col in B]
    cells.sort(key=lambda x:(x[1],x[0],x[2]))
    assert len(cells)==2037
    assert all(a[n,s]==dim[n,s] and b[n,s]==dim[n,s-2]
               for n in range(lo,hi+1) for s in range(first,last+1))
    known = {}
    for path in ('44-doubling/ordinary28','70-grade21/ordinary'):
        for line in (math/(path+'.txt')).read_text().split('\n-1')[0].strip().splitlines():
            n,s,i,r,*v=map(int,line.split())
            assert len(v)==2*r
            if lo<n<=hi and first-2<=s<=last-2:
                col=dict(zip(v[::2],v[1::2]))
                assert known.setdefault((n,s,i),col)==col
    free,chart = {},[]

    def fresh(label):
        return 1000000+free.setdefault(label,len(free))

    for n,s,i,_ in cells:
        if n<=lo or s>last-2:
            continue
        mark=int(i>=a[n,s])
        base=known.get((n,s-2*mark,i-mark*a[n,s]))
        t=a[n-1,s+2]
        if base is None:
            if mark:
                continue
            base={fresh(('ordinary',n,s,i,j)):1<<j for j in range(t)}
        assert all(k==0 or k<1000000 or k-1000000<len(free) for k in base)
        col={k:v<<(t*mark) for k,v in base.items()}
        if not mark:
            for j in range(b[n-1,s+2]):
                if (n,s,j,i) not in cmp:
                    col[fresh(('mixed',n,s,i,j))]=1<<(j+t)
                    continue
                v=cmp[n,s,j,i]
                while v:
                    u=v&-v
                    k=0 if u==1 else fresh(('R',u))
                    col[k]=col.get(k,0)^(1<<(j+t))
                    v^=u
        chart.append(' '.join(map(str,[n,s,i,len(col),*(z for pair in col.items() for z in pair)])))
    with TemporaryDirectory() as td:
        d=Path(td)
        m.ordinary.stems,m.ordinary.grades=(lo,hi),(first,last)
        with (d/'inputs').open('w') as f:
            alg=m.ordinary.Algebra(22)
            m.tables(f,alg)
            m.ordinary.primary(f,cells,alg,charts='\n'.join(chart)+'\n-1\n-1\n')
            for n,s,i,_ in cells:
                print(int(i>=a[n,s]),file=f)
        (d/'window.hpp').write_text(f"""
constexpr int left_stem={lo},right_stem={hi},first_grade={first},last_grade={last};
constexpr int max_gap=6, secondary_width=15, keep_width=13;
constexpr int band_width[max_gap+1]={{0,21,13,11,9,7,5}};
""")
        m.patch(d)
        # Use the common placement after the primary cancellations.
        source=d/'test.cpp'
        text=source.read_text()
        for x,y in [('s.solve(true,l);',''),
                    ('for (int p=0; p<=max_gap-2; ++p) {','for (int p=0; p==0; ++p) {'),
                    ('if (h==1) p=0;','p=0;'),
                    ('for (int p=0; p<=max_gap-g; ++p) stage(g,p);','stage(g,0);')]:
            assert text.count(x)==1
            text=text.replace(x,y)
        source.write_text(text)
        inc=here/'w23edge.hpp'
        subprocess.run(['c++','-std=c++20','-O2','-DPI200_WINDOW','-DPI200_EXTENDED',
                        '-DEDGE_MIXED',f'-DPI200_CHECK="{inc}"','-I',d,source,'-o',d/'test'],check=True)
        with (d/'inputs').open() as f:
            subprocess.run([d/'test'],stdin=f,cwd=d,check=True)


if __name__=='__main__':
    args=sys.argv[1:] or ['mixed','sphere']
    for tag in args:
        if tag=='mixed':
            mixed(*h30B.comparison(36))
        else:
            assert tag=='sphere'
            h30sigma.main(here/'w23edge.hpp')
