"""Refine the three pinch ranks by the involutive lift at 30."""
from pathlib import Path
import csv

if not __debug__:
    raise RuntimeError('Run with assertions enabled')


def possibilities(*, historical=False):
    path = Path(__file__).resolve().parents[1] / '74-global' / 'late_signatures.csv'
    with path.open() as f:
        for row in csv.DictReader(f):
            a,b,r,A28,A29,A30,A32 = (
                int(row[k]) for k in ('a','b','r','A28','A29','A30','A32'))
            if A29 and not historical:
                continue
            state = row['state']
            S30 = int(state[2]=='S')
            assert r==1 and A29<=(state[4]=='I') and S30+A30>=1
            h = state[2:].count('S')
            low = state[:2].count('S')
            for u in range(int(state[0]=='S'),low+1):
                for v in range(u+1):
                    t27 = 1-A28+u-v
                    if t27>1:
                        continue
                    for w in range(v+1):
                        t31 = 1-A32+S30+w
                        if not 2-A30-A32 <= t31 <= 1+S30:
                            continue
                        if v-w>A29+A30*S30:
                            continue
                        t35 = h-S30
                        tau = t27+t31+t35
                        assert a+b-25==tau+(1-A29)+(1-A30)+(low-u)+(v-w)
                        assert 25+tau <= a+b <= 27+tau+S30
                        assert S30 or t31<=1
                        if not t31:
                            assert A32 and not S30 and h<=1 and a+b<=29
                        yield (a,b),(t27,t31,t35,tau),h,S30


if __name__=='__main__':
    rows = list(possibilities())
    old = list(possibilities(historical=True))
    assert len(old)==1366 and len({r[0] for r in old})==40
    assert len(rows)==1086 and len({r[0] for r in rows})==36
    assert all(sum(p)>=26+t[3] for p,t,_,_ in rows)
    for i, expected in [(1,[17,24,24]), (3,[9,14,15,14,11,8])]:
        counts = [len({p for p,t,h,s in rows if t[i]==k}) for k in range(len(expected))]
        assert counts==expected
        print('PASS exact rank counts',('t31' if i==1 else 'tau'),counts)
    print('PASS 1086 refined rows, projection to 36 pairs with A29 = 0')
