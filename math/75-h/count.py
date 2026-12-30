"""Project the conditional h tests without assuming any of their outcomes."""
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
    lifts = list(possibilities())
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
    print('PASS 30 pairs remain in the unconditional projection')


if __name__ == '__main__':
    check()
