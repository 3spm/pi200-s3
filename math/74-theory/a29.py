"""Check the three extra input columns for the delayed left product at 29."""
from pathlib import Path
import gzip
import json
import runpy
import subprocess
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent


def extend(src):
    # Retain extra degrees only for squares lying in the high §62 strip.
    rows = src.read_text().splitlines()
    index = {tuple(map(int,row.split()[:3])):j for j,row in enumerate(rows[1:])}
    high = json.loads(gzip.decompress((here.parent/'62-lambda/primary.json.gz').read_bytes()))['high']
    seen = set()
    for n,s,i,terms in high:
        if n>200 or s<19:
            continue
        seen.add((n,s,i))
        j = index[n,s,i]+1
        row = list(map(int, rows[j].split()))
        old = [(a,v) for a,v in zip(row[4::2],row[5::2]) if int(rows[a+1].split()[0])>=125]
        assert sorted(old)==sorted((index[n+1-d,s-1,h],v) for d,h,v in terms if d<=12)
        for d,h,v in terms:
            if 12<d<=15:
                row[3] += 1
                row.extend((index[n+1-d,s-1,h],v))
        rows[j] = ' '.join(map(str,row))
    assert seen=={(n,s,i) for n,s,i in index if 125<=n<=200 and 19<=s<=37}
    src.write_text('\n'.join(rows)+'\n')


def signed():
    # Same basis and equations as the fourth calculation in section 52.
    replay = runpy.run_path(str(here.parent/'52-middle/replay.py'))
    columns, chart = replay['inputs']()
    primary = replay['primary']
    widths = replay['widths']
    with TemporaryDirectory() as work:
        path = Path(work)/'input'
        algebra = primary.Algebra(22)
        with path.open('w') as f:
            replay['tables'](f, algebra)
            primary.primary(f, columns, algebra, charts=chart)
        replay['run'](path, here/'a29.hpp', stems=primary.stems, grades=primary.grades,
                      widths=widths, max_gap=len(widths), extended=True, charts=True)


def primary():
    import j34
    upper = j34.upper
    root = upper.comparison.data
    with TemporaryDirectory() as work:
        src, alg, cc, exe, out = (Path(work)/n for n in ('res','alg','main.cc','check','out'))
        dim = upper.resolution(src)
        upper.comparison.powers(alg, upper.Algebra(12))

        def compile_run(text, target, *args):
            cc.write_text(text)
            subprocess.run(['c++','-std=c++17','-O2','-I',root/'baer',cc,'-o',exe], check=True)
            subprocess.run([exe,alg,src,root/target,*[out if a is None else a for a in args]],
                           check=True)
            return upper.comparison.read(out)

        # The two-loop comparison only needs operations through excess n-3
        # and squares through n-4. Do not prescribe any seed or gauge.
        text = (root/'baer/compare.cc').read_text()
        for a,b in [('n+x.s-3','n-4'),('p.n+p.s-2','p.n-3'),('z.n+z.s-2','z.n-3'),
                    ('B.feed(V{x.ptr[0]},true);','')]:
            assert text.count(a)==(2 if a=='p.n+p.s-2' else 1)
            text = text.replace(a,b)
        cells = compile_run(text,'q198.res','201','28','8','6','0','50',None)
        assert dim[201,28]==4
        assert {j:v for (n,s,j,i),v in cells.items() if (n,s,i)==(201,28,3)} == dict.fromkeys(range(8),0)
        print('PASS the stable Moore lift vanishes on Z28[8]', flush=True)
        extend(src)
        old = upper.comparison.width
        try:
            upper.comparison.width = 15
            upper.comparison.powers(alg, upper.Algebra(15))
        finally:
            upper.comparison.width = old
        text = j34.comparison().replace('M==12','M==15').replace('ceilingS=34','ceilingS=29')
        assert text.count('n<3||x.s<1')==1
        text = text.replace('n<3||x.s<1','n<3||x.s<1||(d>12 && (n<125||x.s<19))')
        cells = compile_run(text,'lin38.res',None,'0')
        assert dim[199,29]==4
        assert [cells[199,29,4,i] for i in range(4)]==[0,0,1,0]
        print('PASS stabilization from Y29 to S(196,29) reads bit 4 on bit 16')


if __name__=='__main__':
    signed()
    primary()
