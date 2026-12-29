"""Verify the simultaneous projections for h and the two restriction cokernels."""
import argparse
import csv
import io
from collections import defaultdict
from pathlib import Path

if not __debug__:
    raise RuntimeError("Use assertions")

here = Path(__file__).resolve().parent


def table():
    with (here / 'signatures.csv').open() as fp:
        for row in csv.DictReader(fp):
            r = int(row['r'])
            if r != 1:
                continue
            a,b = map(int, (row['a'], row['b']))
            w = row['state']
            s = w.count('S')
            h = w[2:].count('S')
            A,B,C,D = [int(row['A'+str(t)]) for t in [28,29,30,32]]
            length = 11+A+B+C+D
            rank = 2+A+D
            assert a+b == 41+s-r-length
            assert a+b == 25+h+w[:2].count('S')+(15-length)
            assert a+b >= 25+h+max(0,h-1)
            assert 0 <= b <= 5-h and a >= 22+2*h
            assert a+b <= min(30+h,34-b-int(h==0))
            if a+b == 25:
                assert w[3:] == 'II' and s==h==0 and r==1
                assert rank==4 and length==15
            yield (a,b), (w,r,h,length,rank)


def main(write):
    values = defaultdict(list)
    for pair, stats in table():
        values[pair].append(stats)
    assert len(values) == 40 and sum(map(len,values.values())) == 1125
    smallest = [(p,v[0]) for p,l in values.items() for v in l if sum(p)==25]
    assert len(smallest)==8 and {p for p,w in smallest}=={(25-b,b) for b in range(4)}
    fixed = [{p for p,l in values.items() if any(z[2]==h for z in l)} for h in range(4)]
    for h,P in enumerate(fixed):
        assert P == {(a,b) for b in range(6-h) for a in range(22+2*h,34)
                     if 25+h+max(0,h-1)<=a+b<=min(30+h,34-b-int(h==0))}
    assert [len(P) for P in fixed] == [30,26,18,11]
    assert len(set.union(*fixed[1:])) == 31
    byh = io.StringIO()
    rows = csv.writer(byh)
    rows.writerow(['a','b','h','length_D','rank_2D','r','state_count','refinements'])
    for (a,b), records in sorted(values.items()):
        for h in range(4):
            local = [z for z in records if z[2]==h]
            if local:
                def possible(i):
                    return '/'.join(map(str,sorted({z[i] for z in local})))
                rows.writerow([a,b,h,possible(3),possible(4),possible(1),
                               len({z[0] for z in local}),len(local)])
    path=here/'high.csv'
    if write:
        path.write_bytes(byh.getvalue().encode())
    assert path.read_bytes() == byh.getvalue().encode()
    print("PASS fixed h counts 30,26,18,11 and h positive count 31")
    print("PASS all 8 equality witnesses require both relative ranks and h=0")


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--generate', action='store_true')
    main(parser.parse_args().generate)
