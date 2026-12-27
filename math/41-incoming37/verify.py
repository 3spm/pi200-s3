"""Check filtration 37 from a strip of the minimal primary resolution.

No comparison or ordinary differential chart is used in this calculation.
By default read the bundled primary columns. With --from-dg DIR reconstruct
the strip from dg28.bin through dg41.bin of the extended resolution.
--recompute ARCHIVE builds that resolution afresh, which takes much longer.
"""
import argparse
from collections import defaultdict
import gzip
import json
from pathlib import Path
import sys
import tempfile

from high_driver import tables, run
from primary214 import bits, recover, regenerate

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parents[1] / 'data/resolutions/secondary'))
from milnor import Algebra

file = here / 'primary.json.gz'
stems, grades = (187, 214), (29, 41)


def extract(directory, algebra, *, limit=21):
    """Restrict the extended compact resolution to the stated rectangle."""
    lo, hi = stems
    first, last = grades
    return [[n,s,i, [[d,j,v] for d,j,v in terms if s > first and n+1-d >= lo]]
            for n,s,i,terms in recover(directory, algebra, first=first-1, last=last, limit=limit)
            if lo <= n <= hi]


def primary(f, columns, algebra, *, charts="-1 -1\n", limit=21):
    """Check every two-step primary composite through the input degree limit."""
    assert 1 <= limit <= algebra.M
    dims = defaultdict(int)
    edges = {}
    incoming = defaultdict(list)
    for n,s,i,terms in columns:
        assert stems[0] <= n <= stems[1] and grades[0] <= s <= grades[1]
        assert dims[n,s] == i
        dims[n,s] += 1
        composite = defaultdict(int)
        for d,j,v in terms:
            m = n+1-d
            assert 1 <= d <= limit and 0 <= j < dims[m,s-1]
            assert 0 < v < 1 << len(algebra.base[d])
            key = m,s-1,j,n,i
            assert key not in edges
            edges[key] = v
            for k in bits(v):
                a = algebra.base[d][k]
                incoming[n,s,i].append((d,j,a))
                for e,h,b in incoming[m,s-1,j]:
                    if d+e <= limit:
                        composite[d+e,h] ^= algebra.mul(a,b)
        assert not any(composite.values()), (n,s,i)
    vertices = sorted((s,n,count) for (n,s),count in dims.items() if count)
    print(len(vertices), file=f)
    for s,n,count in vertices:
        print(n,s,count, file=f)
    print(len(edges), file=f)
    for key,v in sorted(edges.items()):
        print(*key,v, file=f)
    f.write(charts)
    print(f'Checked {len(columns)} primary columns and {len(edges)} arrows', flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    group = p.add_mutually_exclusive_group()
    group.add_argument('--from-dg', type=Path)
    group.add_argument('--recompute', type=Path, metavar='ARCHIVE')
    p.add_argument('--threads', type=int, default=2)
    args = p.parse_args()
    assert args.threads > 0
    algebra = Algebra(22)
    columns = json.loads(gzip.decompress(file.read_bytes()))
    with tempfile.TemporaryDirectory() as td:
        work = Path(td)
        if args.recompute:
            regenerate(work, args.recompute.resolve(), args.threads, last=grades[1])
        if args.recompute or args.from_dg:
            assert extract(args.from_dg or work, algebra) == columns
            print('Reconstructed all primary columns from compact resolution', flush=True)
        path = work / 'input'
        with path.open('w') as f:
            tables(f, algebra)
            primary(f, columns, algebra)
        run(path, here/'check.hpp', stems=stems, grades=grades)


if __name__ == '__main__':
    main()
