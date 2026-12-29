"""Check and install the extension of full21.res through stem 214.

The quick check tests all new two-step composites in the stored width.
--from-dg DIR also reconstructs the added columns from compact.cpp output.
--recompute reruns the archived resolution algorithm in a temporary directory.
"""
from collections import Counter, defaultdict
from functools import cache
import argparse
import gzip
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile

if not __debug__:
    raise RuntimeError("Use assertions")

here = Path(__file__).resolve().parent
saved = here / "primary214.json.gz"
width, top, depth = 21, 214, 37


def bits(v):
    while v:
        yield (v & -v).bit_length() - 1
        v &= v - 1


@cache
def count(d, a):
    """Number of admissible words of degree d with first square at most a."""
    if d == 0:
        return 1
    return sum(count(d-i, i//2) for i in range((d+1)//2, min(d, a)+1))


@cache
def words(d):
    if not d:
        return ((),)
    return tuple((i,)+w for i in range((d+1)//2, d+1)
                 for w in words(d-i) if not w or 2*w[0] <= i)


def read(directory, grade):
    multiplicity = Counter()
    with (directory / f"dg{grade}.bin").open("rb") as f:
        k = 0
        while head := f.read(16):
            s,t,j,length = struct.unpack("<4I", head)
            assert s == grade and j == k
            raw = f.read(8*length)
            assert len(raw) == 8*length
            n = t-s
            yield n, multiplicity[n], int.from_bytes(raw, "little")
            multiplicity[n] += 1
            k += 1


def recover(directory, algebra, *, first=8, last=depth, limit=width, bottom=160):
    """Read grades first+1 through last, retaining stems at least bottom."""
    assert 0 <= first < last and 3 <= bottom <= top
    @cache
    def milnor(d, mask):
        v = 0
        for k in bits(mask):
            v ^= algebra.sq(words(d)[-1-k])
        assert v
        return v

    columns = []
    for s in range(first, last+1):
        new = list(read(directory, s))
        if s == first:
            if first == 8 and bottom == 160:
                assert all(n < 160 for n,i,row in new)
            old = new
            continue

        @cache
        def blocks(n):
            p = 0
            result = []
            for m,j,_ in old:
                d = n-m+1
                if d <= 0:
                    break
                size = count(d, (n+s)//2)
                if m >= bottom and d <= limit:
                    assert size == len(words(d))
                    result.append((d,j,p,(1<<size)-1))
                p += size
            return result

        for n,i,row in new:
            if n < bottom:
                continue
            assert first < s and n <= top
            terms = []
            for d,j,p,mask in blocks(n):
                if piece := (row >> p) & mask:
                    terms.append([d,j,milnor(d, piece)])
            columns.append([n,s,i,terms])
        old = new
    return columns


def overlap(columns, coords, dim):
    """Check against every column in the common band, including zeroes."""
    common = {(n,s,i): {} for (n,s),v in dim.items()
              if 160 <= n <= 204 and 8 <= s <= depth for i in range(v)}
    for (n,s,d,i,k),v in coords.items():
        if n < 160 or n+d-1 > 204 or s >= depth or d > width:
            continue
        for j in bits(v):
            row = common[n+d-1,s+1,j]
            row[d,i] = row.get((d,i), 0) | (1<<k)
    extra = []
    for n,s,i,terms in columns:
        if n <= 204:
            assert common.pop((n,s,i)) == {(d,j):v for d,j,v in terms}, (n,s,i)
        else:
            extra.append([n,s,i,terms])
    assert not common
    return extra


def install(coords, dim, algebra):
    """Extend the dictionaries returned by chartcalc.primary() in place."""
    assert all(n <= 204 for n,s in dim)
    added = json.loads(gzip.decompress(saved.read_bytes()))
    incoming = defaultdict(list)
    for (n,s,d,i,k),v in coords.items():
        if n < 185 or d > width or s >= depth:
            continue
        for j in bits(v):
            incoming[n+d-1,s+1,j].append((d,i,algebra.base[d][k]))
    for n,s,i,terms in added:
        assert 205 <= n <= top and 11 <= s <= depth
        assert dim.get((n,s), 0) == i
        dim[n,s] = i+1
        assert len({(d,j) for d,j,v in terms}) == len(terms)
        check = defaultdict(int)
        for d,j,v in terms:
            m = n+1-d
            assert 1 <= d <= width and 0 <= j < dim[m,s-1]
            assert 0 < v < 1<<len(algebra.base[d])
            for k in bits(v):
                a = algebra.base[d][k]
                key = m,s-1,d,j,k
                coords[key] = coords.get(key, 0) | (1<<i)
                incoming[n,s,i].append((d,j,a))
                for e,h,b in incoming[m,s-1,j]:
                    if d+e <= width:
                        check[d+e,h] ^= algebra.mul(a,b)
        assert not any(check.values()), (n,s,i)
    print(f"Checked {len(added)} extra primary columns through degree {width}")
    return added


def regenerate(directory, archive, threads, *, last=depth):
    source = (archive / "work/src/compact.cpp").read_text()
    # Raise the degree limit and reuse the two stage files in alternation.
    for before,after in [
        ("MAXWORD=204", "MAXWORD=214"),
        ("offset<205", "offset<=214"),
        ('"stage"+to_string(j)', '"stage"+to_string(j%2)'),
    ]:
        assert source.count(before) == 1
        source = source.replace(before, after)
    (directory / "extend.cpp").write_text(source)
    subprocess.run(["c++", "-std=c++20", "-O3", "-pthread",
                    "extend.cpp", "-o", "extend"], cwd=directory, check=True)
    subprocess.run(["./extend", str(top), str(last), str(threads), "0"],
                   cwd=directory, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--from-dg", type=Path)
    options.add_argument("--recompute", action="store_true")
    parser.add_argument("--threads", type=int, default=4)
    args = parser.parse_args()
    assert args.threads > 0
    root = args.archive.resolve()
    sys.argv[1:] = [str(root)]
    sys.path.insert(0, str(root / "bounds_20261220/proofs"))
    import chartcalc
    sys.path.insert(0, str(root / "work/secondary"))
    from milnor import Algebra
    algebra = Algebra(22)
    coords,dim = chartcalc.primary()
    if args.from_dg or args.recompute:
        with tempfile.TemporaryDirectory() as tmp:
            directory = args.from_dg or Path(tmp)
            if args.recompute:
                regenerate(directory, root, args.threads)
            new = overlap(recover(directory, algebra), coords, dim)
            assert new == json.loads(gzip.decompress(saved.read_bytes()))
            print("Reconstructed every column and checked all overlapping entries")
    install(coords, dim, algebra)


if __name__ == "__main__":
    main()
