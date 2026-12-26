"""Read admissible words directly from the ordinary differential blocks."""
from collections import Counter, defaultdict
from functools import cache
import struct


@cache
def count(d, bound):
    if d == 0:
        return 1
    return sum(count(d-i, i//2) for i in range(min(d, bound), (d+1)//2-1, -1))


def generators(root, s):
    p = root / ('work/wide' if s <= 18 else 'bockstein_20261214/primary')
    index = 0
    dim = Counter()
    with (p / f'dg{s}.bin').open('rb') as f:
        while header := f.read(16):
            t0, t, j, h = struct.unpack('<4I', header)
            assert t0 == s and j == index
            index += 1
            n = t-s
            yield n, dim[n], int.from_bytes(f.read(8*h), 'little')
            dim[n] += 1


@cache
def window(root, lo=159, hi=204, width=36, first=10, last=22):
    dim = Counter()
    rows = defaultdict(list)
    previous = []
    for s in range(first, last+1):
        current = list(generators(root, s))

        @cache
        def slices(n):
            offset = 0
            blocks = []
            for m, j, _ in previous:
                d = n+1-m
                if d <= 0:
                    break
                length = count(d, (n+s)//2)
                if m >= lo and d <= width:
                    assert (n+s)//2 >= d
                    blocks.append((m, j, offset, (1 << length)-1))
                offset += length
            return blocks

        for n, i, y in current:
            if not lo <= n <= hi:
                continue
            assert dim[n, s] == i
            dim[n, s] += 1
            for m, j, a, v in slices(n):
                z = (y >> a) & v
                if z:
                    rows[n, s, i].append((m, j, z))
        previous = current
    return dim, rows
