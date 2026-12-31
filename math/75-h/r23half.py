"""Primary R and one mixed third scalar. Run from the repository root."""
from collections import Counter
import gzip
import json
from pathlib import Path
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
math = Path('math').resolve()
sys.path.insert(0, str(math / '75-h'))
import mixed_low as m

if not __debug__:
    raise RuntimeError('Keep assertions enabled')


def run(dim, F):
    def column(n, s, unit, mask):
        assert 0 < unit < 1 << dim[n,s] and unit.bit_count() == 1
        assert mask < 1 << dim[n-1,s]
        i = unit.bit_length()-1
        for j in range(dim[n-1,s]):
            assert F[n,s,j,i] == (mask >> j & 1)

    for i, mask in enumerate([1, 0, 12, 0, 8, 16]):
        column(201, 23, 1 << i, mask)
    column(201, 28, 8, 0)
    column(200, 35, 32, 0)
    assert dim[199,36] == 8
    assert all(F[200,36,4,i] == 0 for i in range(dim[200,36]))
    print('PASS primary R on the three inputs and terminal corrections', flush=True)

    lo, hi = 194, 205
    first, last = 31, 38
    raw = json.loads(gzip.decompress((math / '49-targets/primary.json.gz').read_bytes()))

    def block(shift):
        return [(n,s+shift,i,[(d,j,v) for d,j,v in col
                            if s+shift>first and d<=21 and n+1-d>=lo])
                for n,s,i,col in raw if lo<=n<=hi and first<=s+shift<=last]

    A, B = block(0), block(2)
    a = Counter((n,s) for n,s,*_ in A)
    b = Counter((n,s) for n,s,*_ in B)
    cells = A + [(n,s,i+a[n,s],[(d,j+a[n+1-d,s-1],v) for d,j,v in col])
                 for n,s,i,col in B]
    cells.sort(key=lambda x: (x[1],x[0],x[2]))
    assert all(a[n,s] == dim[n,s] for n in range(lo,hi+1) for s in range(first,37))
    assert all(b[n,s] == dim[n,s-2] for n in range(lo,hi+1) for s in range(first,last+1))
    known = {}
    second = (math / '70-grade21/ordinary.txt').read_text().split('-1\n')[0]
    for line in second.splitlines():
        n,s,i,l,*r = map(int,line.split())
        assert len(r) == 2*l
        known[n,s,i] = dict(zip(r[::2],r[1::2]))
    free, chart = {}, []
    for n,s,i,_ in cells:
        if n == lo or s > last-2:
            continue
        mark = int(i >= a[n,s])
        base = known.get((n,s-2*mark,i-mark*a[n,s]))
        if base is None:
            if mark:
                continue
            base = {1000000+len(chart)*100+j:1<<j for j in range(a[n-1,s+2])}
        col = {k:v << (mark*a[n-1,s+2]) for k,v in base.items()}
        if not mark:
            for j in range(b[n-1,s+2]):
                v = F[n,s,j,i]
                while v:
                    bit = v & -v
                    k = 0 if bit == 1 else free.setdefault(bit,2000000+len(free))
                    col[k] = col.get(k,0) ^ (1 << (j+a[n-1,s+2]))
                    v ^= bit
        chart.append(' '.join(map(str,[n,s,i,len(col),*(t for kv in col.items() for t in kv)])))
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        m.ordinary.stems, m.ordinary.grades = (lo,hi), (first,last)
        with (tmp/'inputs').open('w') as f:
            alg = m.ordinary.Algebra(22)
            m.tables(f,alg)
            m.ordinary.primary(f,cells,alg,charts='\n'.join(chart)+'\n-1\n-1\n')
            for n,s,i,_ in cells:
                print(int(i>=a[n,s]),file=f)
        (tmp/'window.hpp').write_text(f"""
constexpr int left_stem={lo},right_stem={hi},first_grade={first},last_grade={last};
constexpr int max_gap=3, secondary_width=12, keep_width=11;
constexpr int band_width[max_gap+1]={{0,21,11,10}};
""")
        m.patch(tmp)
        tower = tmp/'tower.hpp'
        src = tower.read_text()
        assert src.count('n<=204 &&') == 1
        tower.write_text(src.replace('n<=204 &&','n<=right_stem &&'))
        inc = here/'r23half.hpp'
        subprocess.run(['c++','-std=c++20','-O2','-DPI200_WINDOW','-DPI200_EXTENDED',
                        f'-DPI200_CHECK="{inc}"','-I',tmp,tmp/'test.cpp','-o',tmp/'test'],
                       check=True)
        with (tmp/'inputs').open() as f:
            subprocess.run([tmp/'test'],stdin=f,cwd=tmp,check=True)


if __name__ == '__main__':
    run(*m.v23.upper.compare())
