"""Check the ordinary high targets, the comparison fiber and the stable gap.

The earlier targets run in math/45-no15/replay.py (through 19) and
math/44-doubling/through28.py (20..31). Only the two high windows here
use the larger endpoint at grade 42 and the high comparison strip.
"""
import argparse
from collections import Counter
import gzip
import json
from pathlib import Path
import sys
import tempfile

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / '41-incoming37'))
sys.path.insert(0, str(here.parent / '32-prime2-dec26-cut37-lemmas'))
from high_driver import run, tables
import verify as primary
import stable
from verify_cut37 import load_s0

primary.stems, primary.grades = (181, 209), (24, 42)
stable.stems, stable.grades = (175, 204), (30, 39)


def sphere():
    # The archived staircase convention counts independent incoming
    # classes by page, including the two forced d4's in the cut proof.
    chart = load_s0()
    groups = {}
    for i, b in enumerate(chart['bullets']):
        groups.setdefault((round(b['x']), round(b['y'])), {})[i] = b['l']
    S = stable.Resolution(stable.res / 'lin45.res')
    for stem, start, expected in [
        (195, 35, [1, 3, 0, 1, 0, 0, 0, 0, 0, 0]),
        (194, 37, [2, 1, 1, 1, 0, 0, 0, 0]),
    ]:
        left = []
        for s in range(start, 45):
            line = groups[stem, s]
            assert len(line) == len(S.rows[stem, s])
            out = {r['i'] for r in chart['diffs'] if r['i'] in line}
            levels = Counter(line.values())
            assert all(line[i] in (9998, 9997, 9996) for i in out)
            outgoing = {i for i, l in line.items() if 9996 <= l <= 9998}
            assert outgoing-out == ({16120} if (stem, s) == (195, 39) else set())
            incoming = sum(levels[r] for r in (2, 3, 4) if s-r >= start)
            left.append(len(line)-len(outgoing)-incoming)
        assert left == expected and sum(left) == 5
    assert Counter(groups[194, 43].values()) == {2: 3, 4: 2, 9997: 1, 9998: 1}
    assert Counter(groups[195, 40].values()) == {2: 1, 9998: 2}
    assert Counter(groups[195, 39].values()) == {2: 2, 3: 1, 9998: 1, 9996: 2}
    assert [len(S.rows[195, s]) for s in (35, 36)] == [4, 5]
    assert not any(S.d[y].get(x, 0) for x in S.rows[195, 35] for y in S.rows[195, 36])
    print('PASS sphere rows through 44, gap ceiling (5+1)+(5+1)-9 = 3')


def ledger(archive):
    d2 = [0,1,1,0,0,1,0,0,1,1,0,1,0,0,1,1,1,1,1,4,3,1,3]
    later = {21:1,22:1,23:2,24:1,25:1,27:2,29:1,30:1,31:1,33:1,35:1}
    if archive:
        path = archive / 'bockstein_20261214/inputs/work/sub60/audit/current_budget.json'
        ranks = {r['filtration']: r['out'] for r in json.loads(path.read_text())['rows']}
        assert [ranks[s] for s in range(13, 36)] == d2
        import ast
        tree = ast.parse((archive / 'batch_20261215/transfer/jumpflow.py').read_text())
        original, = [ast.literal_eval(k.value) for k in tree.body if isinstance(k, ast.Assign)
                     and any(isinstance(t, ast.Name) and t.id == 'later' for t in k.targets)]
        assert {s:r for s,r in original.items() if 13 <= s <= 35} == later
    early = [0,1,2,2,1]
    middle = [2,3,1,1,3,3,3,4,4,2,2,4]
    high = [3,2,5,3,4,3]
    assert sum(d2) + sum(later.values()) == 35
    assert sum(early + middle + high) == 58
    print('PASS 58 finite targets + 2 in the tail - 35 already charged = 25')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--archive', type=Path)
    group = p.add_mutually_exclusive_group()
    group.add_argument('--from-dg', type=Path)
    group.add_argument('--recompute', type=Path, metavar='ARCHIVE')
    p.add_argument('--threads', type=int, default=2)
    args = p.parse_args()
    assert args.threads > 0
    sphere()
    ledger(args.archive or args.recompute)
    with tempfile.TemporaryDirectory() as td:
        work = Path(td)
        path = work / 'primary'
        with path.open('w') as f:
            tables(f, stable.Algebra(22))
            stable.primary(f, stable.Resolution(stable.res / 'stabletails/hv30.res'))
        run(path, here/'cone.hpp', stems=stable.stems, grades=stable.grades,
            widths=(19,18,14,11,8,5), max_gap=6, extended=True)

        algebra = primary.Algebra(22)
        columns = json.loads(gzip.decompress((here/'primary.json.gz').read_bytes()))
        if args.recompute:
            primary.regenerate(work, args.recompute.resolve(), args.threads, last=42)
        if args.recompute or args.from_dg:
            assert primary.extract(args.from_dg or work, algebra) == columns
            print('Reconstructed the ordinary primary strip', flush=True)
        with path.open('w') as f:
            tables(f, algebra)
            primary.primary(f, columns, algebra)
        run(path, here/'high.hpp', stems=primary.stems, grades=primary.grades,
            widths=(18,17,14,10,8,5), max_gap=6, extended=True)


if __name__ == '__main__':
    main()
