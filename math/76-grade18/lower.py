"""Check the lower differential relevant to the grade-18 incoming test."""
import argparse
from collections import Counter, defaultdict
from functools import reduce
import importlib.util
from operator import xor
import os
from pathlib import Path
import subprocess
import sys
import tempfile

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
root = here.parents[1]
sys.path.insert(0, str(here.parent / "41-incoming37"))
import verify as primary
from high_driver import run, tables
from primary214 import bits, count, read


def generate(source, work, threads, jobs, word_limit):
    """Build compact resolutions with the dimension parameter of §31."""
    flags = ["-O2", "-std=c++20", "-pthread", "-I", source]
    cxx = os.getenv("CXX", "c++")
    code = (source / "compact.cpp").read_text()
    assert "assert(argc==5);n=3;" in code and "MAXWORD=204" in code
    code = code.replace("assert(argc==5);n=3;", "assert(argc==6);n=atoi(argv[5]);")
    gen = work / "sphere.cpp"
    gen.write_text(code.replace("MAXWORD=204", f"MAXWORD={word_limit}"))
    subprocess.run([cxx, *flags, gen, "-o", work / "sphere"], check=True)
    for m, n, f in jobs:
        path = work / f"s{m}"
        path.mkdir()
        with (path / "log").open("w") as log:
            subprocess.run([work / "sphere", *map(str, (n, f, threads, 0, m))],
                           cwd=path, check=True, stdout=log, stderr=log)
        print("Resolved", m, n, f, flush=True)


def build(source, work, threads, prepared=None):
    flags = ["-O2", "-std=c++20", "-pthread", "-I", source]
    lift = here.parent / "31-prime2-degree73/lift.cpp"
    subprocess.run([os.getenv("CXX", "c++"), *flags, lift, "-o", work / "lift"], check=True)
    if prepared:
        for m in (4, 9, 11, 70):
            (work / f"s{m}").symlink_to(prepared / f"s{m}")
        return
    generate(source, work, threads, ((4,124,10), (9,131,10), (11,128,8), (70,124,7)), 132)


def signed(work, m, lo, hi, first, last, width):
    alg = primary.Algebra(22)
    primary.stems, primary.grades = (lo, hi), (first, last)
    cols = [[n,s,k,sorted(r) if s > first else []] for n,s,k,r in
            primary.recover(work / f"s{m}", alg, first=first-1, last=last, bottom=lo)
            if n <= hi]
    with (work / "input").open("w") as out:
        tables(out, alg)
        primary.primary(out, cols, alg)
    run(work / "input", here / "lower.hpp", stems=primary.stems, grades=primary.grades,
        widths=(width, width-1, width-3), max_gap=3, extended=True)


def apply(mat, mask):
    return reduce(xor, (mat[i] for i in bits(mask)), 0)


def dimensions(path, s):
    return Counter(n for n, _, _ in read(path, s))


def lift(work, m, r, n, s, shift, filtration, seed):
    text = subprocess.check_output([work / "lift", *map(str, (m,r,n,s,shift,filtration,seed))],
                                   cwd=work, text=True)
    columns = defaultdict(int)
    for line in text.splitlines():
        a, f, i, j = map(int, line.split())
        columns[a,f,i] |= 1 << j

    def matrix(a, f):
        assert a <= n and f <= s
        return [columns[a,f,i] for i in range(dimensions(work / f"s{m}", f)[a])]
    return matrix


def square(work, m, a, f, d):
    """Coefficient of the single admissible word Sq^d in dg(f+1)."""
    assert not (d & (d-1)) and d <= a+f
    path = work / f"s{m}"
    old = dimensions(path, f)
    n = a+d-1
    cap = (n+f+1)//2
    start = sum(k*count(n+1-b, cap) for b,k in old.items() if b < a)
    width = count(d, cap)
    result = [0]*old[a]
    for b, j, row in read(path, f+1):
        if b == n:
            for i in range(len(result)):
                result[i] |= ((row >> (start+i*width)) & 1) << j
    return result


def compare(work):
    # Only the low-degree lifts are needed. The square-64 comparisons
    # above them use the indecomposable part of the chain equation.
    E = lift(work, 3, 4, 60, 9, 1, 0, 1)
    P = lift(work, 9, 4, 63, 7, 0, 2, 3)
    E2 = lift(work, 9, 11, 63, 7, 2, 0, 1)
    stable = lift(work, 9, 70, 63, 7, 61, 0, 1)
    assert E(60,7) == P(63,5) == [2]
    assert E(59,9) == [4]
    assert P(62,7) == [0,2,12,8]
    assert E2(63,5) == [1] and E2(62,7) == [3,0,6,4]
    assert stable(63,5) == [0] and stable(62,7) == [1,0,0,0]
    assert square(work, 11, 65, 5, 1) == [0]
    B = {}
    for m,n,s,expected in [
        (3,60,7,[2]), (3,59,9,[2]), (4,61,7,[0,4,2]), (4,60,9,[10,0,128,0]),
        (9,63,5,[2]), (9,62,7,[6,0,8,0]), (11,65,5,[2]), (11,64,7,[4,24,0])
    ]:
        B[m,n] = square(work,m,n,s,64)
        assert B[m,n] == expected
    assert {v for v in range(16) if apply(P(62,7),v) == 4
            and not apply(stable(62,7),v)} == {12}
    K = {0,6,8,14}
    assert set(apply(B[9,62], i) for i in range(16)) == K
    projected = {}
    for i in range(16):
        v = apply(B[9,62],i)
        pair = (apply(B[11,64],apply(E2(62,7),i)), apply(B[4,60],apply(P(62,7),i)))
        assert projected.setdefault(v, pair) == pair
    assert len({e for e,p in projected.values()}) == len(K)
    assert apply(B[9,62],12) == 8 and projected[8] == (24,128)
    print("PASS E, P, stabilization, double suspension and the Sq^64 equations", flush=True)


def right_product(directory, m, queries, stem=41, filtration=3):
    # Use the first new generator in §60's admissible-basis resolution.
    assert (stem,filtration) in ((41,3),(40,4))
    spec = importlib.util.spec_from_file_location("right", here.parent / "60-products15/verify.py")
    v = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(v)
    if m == 3:
        v.load_ordinary(directory)
    else:
        for s in range(1, max(f for _,f,_ in queries)+filtration+1):
            for n,i,row in read(directory,s):
                assert i == len(v.groups[n,s])
                v.groups[n,s].append((n,s,i))
                v.raw[n,s,i] = row
    v.limit = 44
    counts = Counter()
    for line in (root / "data/resolutions/lin45.ids").read_text().splitlines():
        n,s,*_ = map(int,line.split())
        counts[n+s,s] += 1
    assert counts[44,3] == 1
    births, solvers = defaultdict(list), {}
    for t in range(45):
        size = len(v.basis[t])
        v.offsets[0,t] = [(0,0,(1 << size)-1)]
        ker = [1 << i for i in range(size)] if t else []
        for r in range(1, min(t,filtration)+1):
            solve, ker, first = v.extend(t,r,births[r],ker)
            assert len(v.matrices[r,t])-first == counts[t,r]
            solvers[r,t] = solve, first
    image = []
    for n,s,mask in queries:
        assert 101 <= n and 0 < mask < 1 << len(v.groups[n,s])
        entries = {v.groups[n,s][i]:1 for i in bits(mask)}
        for r in range(1,filtration+1):
            for w in range(stem+1) if r < filtration else [stem]:
                solve, first = solvers[r,w+r]
                for y in v.groups[n+w,s+r]:
                    rhs = 0
                    for p,d,op in v.column(y):
                        if p in entries:
                            rhs ^= v.multiply(r-1,w+r-d,d,op,entries[p])
                    residue, value = solve(rhs)
                    assert not residue
                    if value:
                        entries[y] = value
        assert v.groups[n+stem,s+filtration]
        image.append(sum(1 << y[2] for y in v.groups[n+stem,s+filtration]
                         if (entries.get(y,0) >> first) & 1))
    return image


def product(work):
    image = right_product(work / "s3", 3, [(123,8,1),(123,8,2)])
    assert image == [2,4]
    print("PASS c_2 columns U3(123,8) to U3(164,11) =", image, flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--threads", type=int, default=2)
    parser.add_argument("--from-dg", type=Path, help="directory containing s4, s9, s11, s70")
    args = parser.parse_args()
    archive = args.archive.resolve() / "work"
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        (work / "s3").symlink_to(archive / "wide")
        build(archive / "src", work, args.threads, args.from_dg and args.from_dg.resolve())
        compare(work)
        signed(work, 3, 45, 70, 2, 13, 15)
        signed(work, 9, 109, 131, 3, 10, 14)
        product(work)


if __name__ == "__main__":
    main()
