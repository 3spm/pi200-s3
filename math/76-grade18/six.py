"""Check the primary desuspension of the source on S7."""
import argparse
from pathlib import Path
import tempfile

from lower import apply, generate, primary
from high_driver import run, tables
from maps import Comparison, Resolution


def sources(dg):
    g3 = Resolution(dg[3], 3, 164, 11, axis=True)
    g5 = Resolution(dg[5], 5, 163, 9)
    g6 = Resolution(dg[6], 6, 164, 9, axis=True)
    g7 = Resolution(dg[7], 7, 165, 9, axis=True)
    g9 = Resolution(dg[9], 9, 167, 9)
    g11 = Resolution(dg[11], 11, 164, 8, axis=True)
    g13 = Resolution(dg[13], 13, 165, 8)
    assert len(g9.cells[167,9]) == 3 and len(g13.cells[165,8]) == 4
    assert Comparison(g5,g9,163,9,4,0,band=7).columns(163,9) == [0,0,0]
    assert Comparison(g7,g13,165,9,0,-1,band=14).columns(165,9) == [0,0,1,0,0]
    print("PASS fourth suspension from S5 is zero and H7 has rank one",flush=True)
    E = Comparison(g6,g7,164,9,1,0,band=8,axis=True).columns(164,9)
    H = Comparison(g6,g11,164,9,0,-1,band=8,axis=True).columns(164,9)
    assert E == [3,2,8,16,16] and H == [0,1,2,8,0]
    assert len(g11.cells[164,8]) == 4
    lifts = [(i,apply(H,i)) for i in range(1 << len(E)) if apply(E,i) == 8]
    assert lifts == [(4,2),(28,10)]
    print("PASS the two lifts and their Hopf images",lifts,flush=True)
    assert len(g3.cells[6,2]) == 1
    direct = Comparison(g6,g3,164,9,0,2,band=8,axis=True).columns(164,9)
    assert direct == [0,0,4,0,0]
    print("PASS the shifted comparison from S6 to S3",flush=True)


def obstruction(dg):
    g7 = Resolution(dg[7],7,165,10)
    g13 = Resolution(dg[13],13,165,9,axis=True)
    g11 = Resolution(dg[11],11,163,10,axis=True)
    assert Comparison(g7,g13,165,10,0,-1,band=12).columns(165,10) == [0,0,0]
    hp = Comparison(g13,g11,165,9,-2,1,band=8,axis=True).columns(165,9)
    assert hp == [1408,0,0,448,1024,768,256]
    assert [v for v in range(128) if not apply(hp,v)] == [0,2,4,6]
    print("PASS the two remaining obstruction directions",flush=True)


def second(dg):
    g = Resolution(dg[11],11,164,10)
    for n,s,d,cols in [
        (133,7,32,[9,4]), (132,9,32,[0]*5), (133,7,1,[64,0]),
        (133,8,16,[0,0,1,34,2,0,16]), (148,9,16,[832,0,0,0,1024,0]),
        (149,7,16,[1]), (149,7,1,[16]), (149,8,8,[0,0,320,0,0]),
        (163,7,2,[8]), (162,9,2,[0,0,0,256,512,0,0,0,0]),
    ]:
        assert g.square(n,s,d) == cols
    choices = [(a,b) for a in (0,832,1024,832^1024)
               for b in (0,256,512,768) if a^b == 1024]
    assert choices == [(1024,0)]
    print("PASS product equations for U11(164,8) on units 1, 4 and 8",flush=True)

    primary.stems, primary.grades = (137,164), (4,10)
    alg = primary.Algebra(22)
    cols = [[n,s,k,sorted(r) if s > 4 else []] for n,s,k,r in
            primary.recover(dg[11],alg,first=3,last=10,bottom=137,limit=21)
            if n <= 164]
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp)/"primary"
        with src.open("w") as out:
            tables(out,alg)
            primary.primary(out,cols,alg,limit=21)
        run(src,Path(__file__).with_suffix(".hpp"),stems=primary.stems,grades=primary.grades,
            widths=(14,13,11),max_gap=3,limit=21,extended=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive",type=Path)
    parser.add_argument("--threads",type=int,default=2)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--from-dg",type=Path)
    mode.add_argument("--build",type=Path)
    args = parser.parse_args()
    jobs = [(5,163,9),(6,164,9),(7,165,10),(9,167,9),(11,164,10),(13,165,9)]
    directory = (args.from_dg or args.build).resolve()
    if args.build:
        assert args.threads > 0
        directory.mkdir()
        generate(args.archive.resolve() / "work/src",directory,args.threads,jobs,170)
    dg = {m: directory/f"s{m}" for m,_,_ in jobs}
    dg[3] = args.archive / "work/wide"
    sources(dg)
    second(dg)
    obstruction(dg)


if __name__ == "__main__":
    main()
