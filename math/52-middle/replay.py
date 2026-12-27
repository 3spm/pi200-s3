"""Retain the portion of the signed grade-28 inputs needed for grades 29..34."""
from pathlib import Path
import gzip
import json
import sys
import tempfile

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / '41-incoming37'))
from high_driver import run, tables
import verify as primary

primary.stems = (184, 210)
primary.grades = (24, 34)
widths = (18, 17, 15, 13, 11, 9)


def add(rows, model):
    extra, ends, acc = (model[k] for k in ('extra', 'ends', 'acc'))
    extra(rows, 'double from 29 or loss', -1, (-1, ['m29.32', 'z29', 'i32']))
    extra(rows, 'doubles or incoming at 29', 1, ends(29) + ['i29'], (-1, ['i32']))
    extra(rows, 'eta on the remaining target at 29', 23, acc('z', 13, 35), (-1, ['i32']))
    extra(rows, 'zero double from 30 to 34', 0, ['m30.34'])


def inputs():
    source = here.parent / '44-doubling'
    raw = json.loads(gzip.decompress((source / 'primary28.json.gz').read_bytes()))
    lo, hi = primary.stems
    first, last = primary.grades
    columns = [[n,s,i,[[d,j,v] for d,j,v in row if s>first and n+1-d>=lo]]
               for n,s,i,row in raw if lo<=n<=hi and first<=s<=last]
    columns.sort(key=lambda r:(r[1],r[0],r[2]))
    assert len(columns)==1487
    gap = 2
    lines = []
    for line in (source / 'ordinary28.txt').read_text().splitlines():
        if line=='-1':
            gap += 1
            lines.append(line)
        else:
            n,s = map(int, line.split()[:2])
            if lo<n<=hi and first<=s<=last-gap:
                lines.append(line)
    assert gap==4
    return columns, '\n'.join(lines)+'\n'


def main():
    columns, chart = inputs()
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory)/'input'
        algebra = primary.Algebra(22)
        with path.open('w') as f:
            tables(f, algebra)
            primary.primary(f, columns, algebra, charts=chart)
        run(path, here/'check.hpp', stems=primary.stems, grades=primary.grades,
            widths=widths, max_gap=len(widths), extended=True, charts=True)


if __name__ == '__main__':
    main()
