"""Replay the three ordinary layers used for the lift from 32."""
import gzip
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

here = Path(__file__).resolve().parent
root = here.parent
sys.path[:0] = [str(root / '60-targets15'), str(root / '41-incoming37')]
import upper
import verify as primary
from high_driver import tables, run


def left():
    source = (root / '73-doubles/left.cc').read_text()
    assert source.count('grade=34;') == 1
    source = source.replace('grade=34;', 'grade=36;')
    head, _ = source.split('    expect(198,28,1,4,8);')
    with TemporaryDirectory() as tmp:
        src, alg, exe, cc = (Path(tmp) / n for n in ('res', 'tables', 'left', 'left.cc'))
        cc.write_text(head + """
    assert(loc[36][198].size()==8 && loc[37][199].size()==8);
    for(I b: {1,2,16,32,64,128}) expect(198,36,b,b==16?4:b==32?32:b==128?128:0);
    expect(198,36,8,0,20);
    cout<<"PASS J on T36 outside bit 4, retaining two free entries on 8"<<endl;
}
""")
        upper.resolution(src)
        upper.comparison.powers(alg, upper.Algebra(12))
        subprocess.run(['c++', '-std=c++17', '-O2', '-I', upper.comparison.data / 'baer',
                        cc, '-o', exe], check=True)
        subprocess.run([exe, alg, src], check=True)


def high():
    primary.stems, primary.grades = (187, 214), (29, 41)
    columns = json.loads(gzip.decompress((root / '41-incoming37/primary.json.gz').read_bytes()))
    with TemporaryDirectory() as td:
        path, header = Path(td) / 'input', Path(td) / 'check.hpp'
        alg = primary.Algebra(22)
        with path.open('w') as f:
            tables(f, alg)
            primary.primary(f, columns, alg)
        header.write_text(f'#include "{root}/66-hidden19/sigma_common.hpp"\n'
                          f'#include "{here}/eta36.hpp"\n')
        run(path, header, stems=primary.stems, grades=primary.grades,
            widths=(16, 14, 12, 10), max_gap=4, extended=True)



def chart():
    lo, hi = primary.stems = (182, 211)
    first, last = primary.grades = (28, 36)
    cols = [(n, s, i, [r for r in v if s > first and n+1-r[0] >= lo])
            for name in ('70-grade21/primary', '73-doubles/extra')
            for n, s, i, v in json.loads(gzip.decompress((root / (name+'.json.gz')).read_bytes()))
            if lo <= n <= hi and first <= s <= last]
    data = (root / '70-grade21/ordinary.txt').read_text().splitlines()
    rows = ''.join(line+'\n' for line in data
                   if line == '-1' or lo < int(line.split()[0]) <= hi and first <= int(line.split()[1]))
    with TemporaryDirectory() as td:
        path, header = Path(td) / 'input', Path(td) / 'check.hpp'
        alg = primary.Algebra(27)
        with path.open('w') as f:
            tables(f, alg)
            primary.primary(f, cols, alg, charts=rows, limit=27)
        header.write_text(f'#include "{root}/66-hidden19/sigma_common.hpp"\n'
                          f'#include "{here}/eta36.hpp"\n')
        run(path, header, stems=primary.stems, grades=primary.grades, charts=True,
            widths=(22, 20, 18, 16), max_gap=4, limit=27, extended=True,
            stage_equations=root / '73-doubles/last-stage.hpp')


if __name__ == '__main__':
    left()
    high()
    chart()
