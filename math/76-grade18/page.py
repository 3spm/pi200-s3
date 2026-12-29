"""Verify the page-four lift and a matching page-four target."""
import argparse
from pathlib import Path
import tempfile

from lower import apply, generate, primary, right_product
from high_driver import run, tables
from maps import Comparison, Resolution


def rebase(cols):
    """Replace basis vector 2 by 2+32+1024 in (159,12)."""
    target = {}
    for n,s,i,terms in cols:
        if (n,s) == (159,12):
            target[i] = terms
        if s == 13 and n >= 159:
            d = n-158
            row = {(a,j):v for a,j,v in terms}
            row[d,1] = row.get((d,1),0) ^ row.get((d,5),0) ^ row.get((d,10),0)
            terms[:] = [[a,j,v] for (a,j),v in sorted(row.items()) if v]
    for i in (5,10):
        row = {(d,j):v for d,j,v in target[i]}
        for d,j,v in target[1]:
            row[d,j] = row.get((d,j),0) ^ v
        target[i][:] = [[d,j,v] for (d,j),v in sorted(row.items()) if v]


def signed(path, m):
    if m == 4:
        lo, hi, first, last, limit, widths = 118,165,4,13,27,(22,21,19)
    else:
        assert m == 9
        lo, hi, first, last, limit, widths = 143,167,7,16,21,(14,13,11)
    alg = primary.Algebra(max(22,limit))
    primary.stems, primary.grades = (lo,hi), (first,last)
    cols = [[n,s,k,sorted(r) if s > first else []] for n,s,k,r in
            primary.recover(path, alg, first=first-1, last=last, bottom=lo, limit=limit)
            if n <= hi]
    if m == 9:
        rebase(cols)
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "primary"
        with src.open("w") as out:
            tables(out,alg)
            primary.primary(out,cols,alg,limit=limit)
        run(src,Path(__file__).with_suffix(".hpp"),stems=primary.stems,grades=primary.grades,
            widths=widths,max_gap=3,extended=True,limit=limit)


def comparisons(dg):
    g3 = Resolution(dg[3],3,165,15)
    g4 = Resolution(dg[4],4,165,15)
    g9 = Resolution(dg[9],9,167,16)
    assert not g3.cells[165,8] and not g3.cells[165,9]
    E = Comparison(g3,g4,164,15,1,0,band=6)
    assert E.scalar(163,15,2) == 64
    del E
    P = Comparison(g9,g4,167,13,-2,2,3,band=6)
    assert P.scalar(166,13,3712) == 64
    assert P.scalar(166,13,128) == 960
    del P
    assert apply(g9.square(159,12,8),1058) == 3712
    assert g9.square(158,15,8) == [0,64,0,0]
    assert apply(g4.square(157,13,8),2) == 9216
    print("PASS target comparison and both sigma products",flush=True)

    g7 = Resolution(dg[7],7,140,11)
    g13 = Resolution(dg[13],13,139,9)
    H4 = Comparison(g4,g7,140,12,0,-1)
    assert H4.scalar(124,7,1) == 1
    assert H4.scalar(123,9,8) == 2
    assert H4.scalar(123,11,2) == 2
    assert H4.scalar(124,10,4) == 4
    del H4
    H7 = Comparison(g7,g13,139,10,0,-1)
    assert H7.scalar(124,6,1) == 1
    assert H7.scalar(123,8,2) == 2
    assert H7.scalar(124,9,4) == 0
    del H7
    E2 = Comparison(g7,g9,140,11,2,0)
    assert E2.scalar(124,6,1) == 2
    assert E2.scalar(123,8,2) == 8
    assert E2.scalar(123,10,2) == 1802
    print("PASS Hopf and suspension comparisons on the factors",flush=True)


def products(dg):
    for m, cases in [
        (3, [(123,8,2,4)]),
        (4, [(124,7,1,8), (123,9,8,0), (123,11,2,9216)]),
        (7, [(124,6,1,8), (123,10,2,128)]),
        (9, [(126,6,2,2), (125,10,1802,3712)]),
        (13, [(124,5,1,0)]),
    ]:
        assert right_product(dg[m],m,[c[:3] for c in cases]) == [c[3] for c in cases]
        print("PASS c_2 on sphere",m,flush=True)
    assert right_product(dg[4],4,[(124,10,4)],40,4) == [9216]
    assert right_product(dg[7],7,[(124,9,4)],40,4) == [128]
    print("PASS second factorization of the targets on S4 and S7",flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive",type=Path)
    parser.add_argument("--threads",type=int,default=2)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--from-dg",type=Path,
                       help="directory with s4, s7, s9 and s13 compact resolutions")
    group.add_argument("--build",type=Path,help="new directory for the large resolutions")
    args = parser.parse_args()
    directory = (args.from_dg or args.build).resolve()
    if args.build:
        assert args.threads > 0
        directory.mkdir()
        generate(args.archive.resolve() / "work/src",directory,args.threads,
                 ((4,165,15), (7,165,13), (9,167,16), (13,165,9)),170)
    dg = {m: directory / f"s{m}" for m in (4,7,9,13)}
    dg[3] = args.archive / "work/wide"
    comparisons(dg)
    products(dg)
    signed(dg[4],4)
    signed(dg[9],9)


if __name__ == "__main__":
    main()
