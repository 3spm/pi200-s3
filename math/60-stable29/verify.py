"""Determine the stable d6 and d7 from two nonzero d3 ranks."""
import argparse
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here=Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / '41-incoming37'))
import stable
from high_driver import run, tables

RES=stable.res

def rows(name):
    with (RES/name).open() as f:
        for line in f:
            yield tuple(map(int,line.split()))

def pinch():
    positions={(195,28),(194,35)}
    ids=lambda name:{(n,s,i):x for n,s,i,k,x in rows(name) if (n,s) in positions}
    sphere=ids('lin38.ids')
    assert sphere==ids('lin45.ids')
    moore={(n,s,i):x for n,s,i,k,x in rows('q198.ids') if (n-1,s) in positions and k}
    assert moore=={(196,28,4):sphere[195,28,0],(196,28,5):sphere[195,28,2],
                   (195,35,4):sphere[194,35,0],(195,35,5):sphere[194,35,1]}
    columns={(n,s,i,j):tail[:-1] for v,n,s,i,j,*tail in rows('cmp44w14.txt')
             if (n-5,s-1) in positions and tail and tail[-1]==v}
    assert columns[200,29,4,2]==[] and columns[200,29,5,2]==[0]
    for i in (4,5):
        assert [columns[199,36,i,j] for j in range(8)]==[[0] if j==i-1 else [] for j in range(8)]
    print('PASS pinch sends X29[4] to S(195,28)[4] and reads bits 8,16 at Y36')

def chart():
    sys.path.insert(0, str(here.parent / '32-prime2-dec26-cut37-lemmas'))
    from verify_cut37 import load_s0

    sphere = load_s0()
    bullets = sphere['bullets']
    arrows = {d['i']: d for d in sphere['diffs']}

    def position(i):
        b = bullets[i]
        return round(b['x']), round(b['y'])

    for n, s, i, j in [(38, 4, 181, 204), (93, 8, 1249, 1320),
                       (87, 13, 1229, 1286), (122, 15, 2904, 3080)]:
        assert position(i) == (n, s) and position(j) == (n-1, s+3)
        assert arrows[i]['r'] == 3 and arrows[i]['j'] == [j]
        assert (bullets[i]['l'], bullets[j]['l']) == (9997, 3)
        print(f'PASS sphere chart records nonzero d3 at ({n},{s}), {i} -> {j}')


def window(stems, grades, widths, check):
    stable.stems, stable.grades = stems, grades
    with TemporaryDirectory() as work:
        path=Path(work)/'input'
        with path.open('w') as f:
            tables(f,stable.Algebra(22))
            stable.primary(f,stable.Resolution(RES/'lin38.res'))
        run(path, here/check, stems=stems, grades=grades, widths=widths,
            max_gap=len(widths), extended=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--window', choices=['lower', 'upper', 'both'], default='both')
    args = parser.parse_args()
    chart()
    pinch()
    if args.window in ('lower', 'both'):
        window((1, 134), (1, 21), (18, 17, 15, 13), 'lower.hpp')
    if args.window in ('upper', 'both'):
        window((80, 198), (13, 37), (16, 15, 13, 11, 9, 7, 5), 'check.hpp')
