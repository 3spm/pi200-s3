"""Replay signed support and cancellation tests in three windows."""
import argparse
import gzip
import json
from pathlib import Path
import sys
import tempfile

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
math = here.parent
sys.path.insert(0, str(math / '41-incoming37'))
import verify as primary
from high_driver import run, tables

windows = {
    'early': ((186,209), (18,25), (17,16,13,10,7)),
    'joint': ((185,209), (20,34), (19,18,16,14,12,10,8,6,4,2)),
    'high': ((186,209), (24,41), (17,16,14,12,10,8,6,4)),
}


def inputs():
    lo, hi = primary.stems
    first, last = primary.grades
    directory = math / '44-doubling'
    cols = {}
    for p in [directory / 'primary28.json.gz', math / '49-targets/primary.json.gz']:
        for n,s,i,row in json.loads(gzip.decompress(p.read_bytes())):
            if not (lo <= n <= hi and first <= s <= last):
                continue
            if s == 24 and p.parent != directory:
                continue
            v = sorted([d,j,b] for d,j,b in row if s > first and n+1-d >= lo)
            assert cols.setdefault((s,n,i),v) == v
    lines, gap = [], 2
    for line in (directory / 'ordinary28.txt').read_text().splitlines():
        if line == '-1':
            lines.append(line)
            gap += 1
        else:
            n,s = map(int, line.split()[:2])
            if lo < n <= hi and first <= s <= last-gap:
                lines.append(line)
    assert gap == 4
    return [[n,s,i,w] for (s,n,i),w in sorted(cols.items())], '\n'.join(lines)+'\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--window', choices=windows)
    args = parser.parse_args()
    algebra = primary.Algebra(22)
    for name in [args.window] if args.window else windows:
        primary.stems, primary.grades, widths = windows[name]
        columns, chart = inputs()
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / 'input'
            with path.open('w') as f:
                tables(f, algebra)
                primary.primary(f, columns, algebra, charts=chart)
            run(path, here / (name+'.hpp'), stems=primary.stems, grades=primary.grades,
                widths=widths, max_gap=len(widths), extended=True, charts=True)


if __name__ == '__main__':
    main()
