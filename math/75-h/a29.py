"""Verify the two source bases and enumerate the rank-one ledger with A29 zero."""
from itertools import product
from pathlib import Path
import csv

if not __debug__:
    raise RuntimeError('Use assertions')

here = Path(__file__).resolve().parent


def span(basis):
    result = {0}
    for mask in basis:
        assert mask not in result
        result |= {x ^ mask for x in result}
    return result


def signatures():
    # The five target symbols are in order 18, 21, 30, 32, 34.
    for letters in product('ICS', repeat=5):
        state = ''.join(letters)
        b, B, S = (state.count(t) for t in 'CIS')
        for left, middle, right in product(range(2), repeat=3):
            if middle < (state[2] != 'S') or right > (state[4] == 'I'):
                continue
            U = left + middle + right
            if U < (state[0] == 'S'):
                continue
            a = 29 + S - U - b
            assert U <= 2 + (state[4] == 'I')
            assert a+b >= 26+S and a+2*b == 34-B-U
            yield a,b,state,1,left,0,middle,right,U,B,S


def check():
    assert span([1,32,38,20,4]) == {x for x in range(64) if not x & 8}
    assert span([8,32,115,124,68]) == {
        x for x in range(128) if all((x&y).bit_count()%2 == 0 for y in (69,70))}
    print('PASS source bases in layers 13 and 14')

    table = here.parent/'74-global/late_signatures.csv'
    with table.open() as f:
        columns = csv.reader(f)
        assert next(columns) == 'a b state r A28 A29 A30 A32 U B S'.split()
        old = [(int(a),int(b),state,*map(int,rest)) for a,b,state,*rest in columns]
    assert len(old) == len(set(old)) == 981
    rows = list(signatures())
    assert len(rows) == len(set(rows)) == 837
    assert set(rows) == {r for r in old if r[5] == 0}
    assert len({r[:3] for r in rows}) == 621
    previous = {r[:2] for r in old}
    current = {r[:2] for r in rows}
    assert len(previous) == 40 and len(current) == 36
    assert previous-current == {(22,3),(23,2),(24,1),(25,0)}
    assert all(r[4:8] == (1,1,1,1) for r in old if r[:2] in previous-current)
    assert current == {(a,b) for b in range(6)
                       for a in range(max(26-b,22), min(33-b,34-2*b,38-3*b)+1)}
    # At the current endpoint the first two letters are fixed by i18.md and erjoint.md.
    latest = {r[:2] for r in rows if not r[4] and r[2][:2]=='IS'}
    assert len(latest)==16
    with (here.parents[1]/'data/allowed.csv').open() as f:
        actual = [tuple(map(int,line)) for line in list(csv.reader(f))[1:]]
    assert actual == [(a,b,a+b,a+2*b,a+3*b) for a,b in sorted(latest,key=lambda p:p[::-1])]
    print('PASS 837 signatures, 621 pair/state choices, 36 pairs')
    print('Removed', sorted(previous-current))


if __name__ == '__main__':
    check()
