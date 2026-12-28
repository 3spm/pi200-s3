"""Compare the third ranks and check the small second-page inputs."""
from functools import cache
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse
import gzip
import json
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / '41-incoming37'))
import verify as primary
from high_driver import tables, run
from primary214 import bits, count, read, words

SPHERES = (3, 5, 6, 7, 8, 11, 18)
WINDOWS = {
    'small': ((42, 62), (2, 13), (17, 16, 14)),
    'low': ((55, 88), (6, 17), (16, 15, 13, 11, 9)),
    'middle': ((84, 140), (12, 26), (16, 15, 13, 11, 9)),
    'high': ((125, 204), (18, 37), (16, 15, 13, 11, 9)),
}


def cut(columns, window):
    (lo, hi), (first, last), _ = WINDOWS[window]
    return [[n, s, i, sorted([d, j, v] for d, j, v in r if s > first and n+1-d >= lo)]
            for n, s, i, r in columns if lo <= n <= hi and first <= s <= last]


def ordinary(archive):
    cells = []
    result = []
    with (archive / 'bockstein_20261214/left/full21.res').open() as f:
        assert tuple(map(int, next(f).split())) == (0, 46, 3, 204, 13670)
        for line in f:
            n, s, i, length, *r = map(int, line.split())
            assert len(r) == 2*length
            terms = []
            for k, v in zip(r[::2], r[1::2]):
                m, h, j = cells[k]
                assert h == s-1 and 1 <= n+1-m <= 21
                terms.append([n+1-m, j, v])
            cells.append((n, s, i))
            result.append([n, s, i, terms])
    assert len(cells) == 13670
    return result


def small(directory, algebra):
    """As in section 33, with the stem cut at 42 and earlier input grades."""
    (lo, hi), (first, last), _ = WINDOWS['small']

    @cache
    def milnor(d, mask):
        v = 0
        for k in bits(mask):
            v ^= algebra.sq(words(d)[-1-k])
        assert v
        return v

    columns = []
    old = []
    for s in range(first, last+1):
        new = list(read(directory, s))

        @cache
        def blocks(n):
            p = 0
            result = []
            for m, j, _ in old:
                d = n-m+1
                if d <= 0:
                    break
                size = count(d, (n+s)//2)
                if m >= lo and d <= 21:
                    assert size == len(words(d))
                    result.append((d, j, p, (1 << size)-1))
                p += size
            return result

        for n, i, row in new:
            if lo <= n <= hi:
                terms = []
                for d, j, p, mask in blocks(n):
                    if piece := (row >> p) & mask:
                        terms.append([d, j, milnor(d, piece)])
                columns.append([n, s, i, sorted(terms)])
        old = new
    return columns


def reconstruct(archive):
    rows = ordinary(archive)
    data = {k: cut(rows, k) for k in WINDOWS if k != 'small'}
    source = (archive / 'work/src/compact.cpp').read_text()
    old = 'assert(argc==5);n=3;'
    assert source.count(old) == 1
    source = source.replace(old, 'assert(argc==6);n=atoi(argv[5]);')
    alg = primary.Algebra(22)
    with TemporaryDirectory() as td:
        work = Path(td)
        (work/'compact.cpp').write_text(source)
        exe = work/'compact'
        subprocess.run(['c++', '-O3', '-std=c++20', work/'compact.cpp', '-o', exe], check=True)
        for n in SPHERES:
            path = work / str(n)
            path.mkdir()
            with (path/'log').open('w') as log:
                subprocess.run([exe, '75', '15', '2', '0', str(n)], cwd=path,
                               stdout=log, stderr=log, check=True)
            data[str(n)] = small(path, alg)
    assert data['3'] == cut(rows, 'small')
    return data


def window(name, data):
    key = 'small' if name.isdigit() else name
    stems, grades, widths = WINDOWS[key]
    primary.stems, primary.grades = stems, grades
    with TemporaryDirectory() as td:
        path = Path(td)/'input'
        alg = primary.Algebra(22)
        with path.open('w') as f:
            tables(f, alg)
            primary.primary(f, data[name], alg)
        header = here/'ranks.hpp'
        if key == 'small':
            header = Path(td)/'check.hpp'
            header.write_text(f'#define SMALL_SPHERE {int(name)}\n#include "{here}/ranks.hpp"\n')
        run(path, header, stems=stems, grades=grades, widths=widths,
            max_gap=len(widths), extended=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', type=Path)
    parser.add_argument('--window', choices=[*WINDOWS, *map(str, SPHERES)])
    args = parser.parse_args()
    data = json.loads(gzip.decompress((here/'primary.json.gz').read_bytes()))
    if args.archive:
        assert data == reconstruct(args.archive.resolve())
        print('PASS all primary inputs regenerated', flush=True)
    for name in [*map(str, SPHERES), 'low', 'middle', 'high']:
        if not args.window or args.window == name or (args.window == 'small' and name.isdigit()):
            window(name, data)
