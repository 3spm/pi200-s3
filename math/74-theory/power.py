"""Check the short corrections in the finite power comparison."""
from pathlib import Path
import gzip
import json
import runpy
from tempfile import TemporaryDirectory
import sys

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

here = Path(__file__).resolve().parent
source = runpy.run_path(str(here.parent / '52-middle/replay.py'))
primary = source['primary']
primary.stems = (185, 209)
primary.grades = (20, 36)
widths = (17, 16, 13, 11, 9, 7, 5)


def check_r():
    sys.path.insert(0,str(here.parent/'60-targets15'))
    import upper
    dim, entries = upper.compare()
    assert dim[198,32]==5 and dim[199,32]==4
    for j in range(3):
        assert entries[199,32,j,1] == entries[199,32,j,2]
    print('PASS R on Y32[6] lands in the plane on 8 and 16')


def main():
    check_r()
    base = here.parent / '70-grade21'
    end = here.parent / '73-doubles'
    raw = []
    for path in [base / 'primary.json.gz', end / 'extra.json.gz']:
        raw.extend(json.loads(gzip.decompress(path.read_bytes())))
    lo, hi = primary.stems
    columns = [[n,s,i,[p for p in t if p[0]<=21 and n+1-p[0]>=lo]]
               for n,s,i,t in raw if lo<=n<=hi]
    chart = [r for r in (base/'ordinary.txt').read_text().splitlines()
             if r=='-1' or lo<int(r.split()[0])<=hi]
    alg = primary.Algebra(22)
    with TemporaryDirectory() as tmp:
        path = Path(tmp)/'input'
        with path.open('w') as f:
            source['tables'](f, alg)
            primary.primary(f, columns, alg, charts='\n'.join(chart)+'\n')
        source['run'](path, here/'power.hpp', stems=primary.stems, grades=primary.grades,
                      widths=widths, max_gap=len(widths), extended=True,
                      charts=True, stage_equations=end/'last-stage.hpp')


if __name__ == '__main__':
    main()
