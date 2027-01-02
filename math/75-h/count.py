"""Verify historical projections and the sharp inequalities through the vanishing of xi."""
import csv
from pathlib import Path
from w import possibilities

if not __debug__:
    raise RuntimeError('Keep assertions enabled')


def check():
    folder = Path(__file__).resolve().parents[1] / '74-global'
    with (folder / 'late_signatures.csv').open() as f:
        old = list(csv.DictReader(f))
    assert len(old) == 981
    rows = [(int(r['a']), int(r['b']), r['state']) for r in old if not (int(r['A29']) or int(r['A28']))]
    assert len(rows) == 405

    def pairs(keep):
        return {(a,b) for a,b,state in rows if keep(state)}

    base = pairs(lambda s: True)
    lifts = list(possibilities(before21=True))
    assert len(lifts) == 411
    assert {(a,b) for (a,b),_,_,_ in lifts} == base
    assert len(base) == 30
    cases = [
        ('h zero before refinement', lambda s: 'S' not in s[2:], 20),
        ('h positive', lambda s: 'S' in s[2:], 23),
        ('u or v nonzero under pinch', lambda s: 'S' in s[3:], 22),
        ('u nonzero under pinch', lambda s: s[4]=='S', 18),
        ('S30 one', lambda s: s[2]=='S', 23),
        ('i34 one', lambda s: s[4]=='I', 23),
        ('i34 zero', lambda s: s[4]!='I', 24),
    ]
    for label, keep, size in cases:
        pool = pairs(keep)
        assert len(pool) == size, (label, len(pool), size)
        print(label, len(pool))
        if label == 'h positive':
            assert base-pool == {(23,4),(23,5),(24,3),(24,4),
                                 (25,2),(26,1),(27,0)}
        if label == 'i34 one':
            assert base-pool == {(23,5),(25,4),(26,4),(28,3),
                                 (30,2),(32,1),(33,0)}
    projected = {(a,b,h,s) for (a,b),_,h,s in lifts}
    formula = {(a,b,h,s) for s in range(2) for h in range(s,s+3)
               for a in range(23+2*h,34) for b in range(6-h)
               if max(27+h,26+2*h-s) <= a+b <= 29+h+s and a+2*b <= 33+s}
    assert projected == formula and len(projected) == 76
    classes = [{(a,b) for a,b,h,s in projected if h == i} for i in range(4)]
    assert list(map(len,classes)) == [16,18,14,8]
    zero = classes[0]
    positive = set.union(*classes[1:])
    assert len(positive) == 23 and len(zero & positive) == 9
    assert pairs(lambda state: 'S' not in state[2:])-zero == {
        (27,3),(28,2),(29,1),(30,0)}
    print('refined counts for h = 0,1,2,3', list(map(len,classes)))
    print('refined h positive', len(positive))
    print('PASS 30 pairs at the checkpoint before the finite restriction at 21')
    # Independently apply the finite rank as c18+c21+u, before projection.
    prior = list(possibilities(before21=True,details=True))
    assert [r[:4] for r in prior]==lifts
    def finite(row):
        state,u = row[6:8]
        early = state[:2].count('C') + u
        return state[0]=='I' or early==1
    step = [r for r in prior if finite(r)]
    assert step==list(possibilities(before_in21=True,details=True)) and len(step)==312
    prior_theta = [r for r in step if r[6][1]!='I']
    assert {r[0] for r in step}-{r[0] for r in prior_theta}=={(27,0)}
    assert prior_theta==list(possibilities(before_theta=True,details=True))
    assert [r[:4] for r in prior_theta]==list(possibilities(before_theta=True))
    assert len(prior_theta)==192
    projected = {(*p,h,s) for p,_,h,s,*_ in prior_theta}
    formula = {(a,b,h,s) for s in range(2) for h in range(s,s+3)
               for a in range(24+2*h,34) for b in range(5-h)
               if max(27+h,26+2*h-s) <= a+b <= 29+h+s and max(28+h,27+2*h-s) <= a+2*b <= 33+s}
    assert projected==formula and len(projected)==57
    classes = [{(a,b) for a,b,h,s in projected if h==i} for i in range(4)]
    assert list(map(len,classes))==[13,14,10,5]
    zero,positive = classes[0],set.union(*classes[1:])
    assert len(positive)==19 and len(zero & positive)==6
    left=zero|positive
    assert base-left=={(23,4),(23,5),(26,4),(27,0)} and len(left)==26
    assert len({r[0] for r in prior_theta if r[6][4]=='S'})==15
    assert len({r[0] for r in prior_theta if 'S' in r[6][3:]})==18
    print('Checkpoint before theta = 0, 192 rows and 26 pairs')
    for test,expected in [((0,0),(27,12)),((0,1),(15,8)),((1,0),(99,19)),((1,1),(51,13))]:
        pool=[r[0] for r in prior_theta if r[4:6]==test]
        assert (len(pool),len(set(pool)))==expected
        print('A30,A32',test,'witnesses and pairs',expected)
    assert left-{r[0] for r in prior_theta if sum(r[4:6])<=1}=={(24,3),(25,2),(26,1),(28,0)}
    print('PASS finite constraint removes',sorted(base-left))
    print('PASS h counts',list(map(len,classes)),'and',len(left),'remaining pairs')


    # With i21 = theta = 0 the second state is S and u is fixed by the first.
    current = [r for r in prior_theta if r[6][1]=='S' and r[7]==int(r[6][0]=='S')]
    assert current==list(possibilities(before_b30=True,details=True))
    assert [r[:4] for r in current]==list(possibilities(before_b30=True))
    assert len(current)==120
    projected = {(*p,h,s) for p,_,h,s,*_ in current}
    formula = {(a,b,h,s) for s in range(2) for h in range(s,s+3)
               for a in range(25+2*h,34) for b in range(5-h)
               if max(28+h,27+2*h-s) <= a+b <= 29+h+s and a+2*b <= 33+s}
    assert projected==formula and len(projected)==42
    classes = [{(a,b) for a,b,h,s in projected if h==i} for i in range(4)]
    assert list(map(len,classes))==[9,11,8,4]
    zero,positive = classes[0],set.union(*classes[1:])
    assert len(positive)==16 and len(zero & positive)==3
    remaining = zero | positive
    assert left-remaining=={(24,3),(24,4),(25,2),(26,1)}
    assert remaining=={(a,b) for a in range(25,34) for b in range(5)
                       if 28<=a+b<=33 and a+2*b<=34 and a+3*b<=37}
    assert {(a,b) for b,(lo,hi) in enumerate([(28,33),(27,32),(26,30),(25,28),(25,25)])
            for a in range(lo,hi+1)}==remaining
    assert len(remaining)==22
    assert len({r[0] for r in current if r[6][4]=='S'})==12
    assert len({r[0] for r in current if 'S' in r[6][3:]})==15
    print('Checkpoint after theta = 0, 120 rows and 22 pairs')
    for test,expected in [((0,0),(18,9)),((0,1),(9,6)),((1,0),(63,15)),((1,1),(30,10))]:
        pool=[r[0] for r in current if r[4:6]==test]
        assert (len(pool),len(set(pool)))==expected
        print('A30,A32',test,'witnesses and pairs',expected)
    assert remaining-{r[0] for r in current if sum(r[4:6])<=1}=={(25,3),(26,2),(27,1),(28,0)}
    print('PASS theta = 0 removes', sorted(left-remaining))
    print('PASS h counts',list(map(len,classes)),'and 42 quadruples (a,b,h,S30)')
    print('PASS a>=25, b>=0, 28<=a+b<=33, a+2b<=34, a+3b<=37')

    # Independent filter of every detailed witness before projection.
    latest = [r for r in current if int(r[6][2]=='C') <= int(r[6][0]=='I')]
    assert latest == list(possibilities(details=True))
    assert [r[:4] for r in latest] == list(possibilities())
    assert len(latest) == 105
    assert len({(r[0],r[4],r[5],r[6]) for r in latest}) == 102
    assert len({(r[0],r[6]) for r in latest}) == 93
    projected = {(*p,h,s) for p,_,h,s,*_ in latest}
    formula = {(a,b,h,s) for s in range(2) for h in range(s,s+3)
               for a in range(26+2*h-s,34) for b in range(4-h+s)
               if max(28+h,27+2*h-s) <= a+b <= 29+h+s and a+2*b <= 32+2*s}
    assert projected == formula and len(projected) == 37
    assert len({(a,b,h) for a,b,h,s in projected}) == 30
    classes = [{(a,b) for a,b,h,s in projected if h==i} for i in range(4)]
    assert list(map(len,classes)) == [7,11,8,4]
    zero,positive = classes[0],set.union(*classes[1:])
    assert len(positive)==16 and len(zero & positive)==3
    kept = zero | positive
    assert remaining-kept == {(25,3),(25,4)}
    assert kept == {(a,b) for b in range(4)
                    for a in range(max(26,28-b),min(33-b,34-2*b,37-3*b)+1)}
    assert len(kept)==20
    assert len({r[0] for r in latest if r[6][4]=='S'})==11
    assert len({r[0] for r in latest if 'S' in r[6][3:]})==13
    print('Checkpoint c30 <= i18, 105 rows and 20 pairs')
    for test,expected in [((0,0),(18,9)),((0,1),(9,6)),((1,0),(54,14)),((1,1),(24,9))]:
        pool=[r[0] for r in latest if r[4:6]==test]
        assert (len(pool),len(set(pool)))==expected
        print('A30,A32',test,'witnesses and pairs',expected)
    assert kept-{r[0] for r in latest if sum(r[4:6])<=1}=={(26,2),(27,1),(28,0)}
    print('PASS c30 <= i18 removes', sorted(remaining-kept))
    print('PASS h counts',list(map(len,classes)),'and 37 quadruples (a,b,h,S30)')
    print('PASS pairs before i18', sorted(kept))
    from i18count import check as check_incoming
    check_incoming()
    from czerocount import check as check_second_row
    check_second_row()


if __name__ == '__main__':
    check()
