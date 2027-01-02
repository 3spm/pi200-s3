"""Project the three pinch ranks and finite double constraints, through the vanishing of xi."""
import csv
from pathlib import Path


def incoming_witnesses():
    """The 16-pair checkpoint with i18 = 1."""
    for r in possibilities(details=True):
        if r[6][0]=='I':
            yield r


def current_witnesses():
    """The vanishing of xi forces A32 = rank(xi restricted to ker D) = 0."""
    for r in incoming_witnesses():
        if r[5]==0:
            yield r


if not __debug__:
    raise RuntimeError('Run with assertions enabled')


def possibilities(*, historical=False, before28=False, before21=False, before_in21=False,
                  before_theta=False, before_b30=False, details=False):
    """Yield the pre-i18 witnesses, or the 40, 36, 30, 27, 26 and 22 pair checkpoints."""
    assert sum((historical,before28,before21,before_in21,before_theta,before_b30))<=1
    path = Path(__file__).resolve().parents[1] / '74-global' / 'late_signatures.csv'
    with path.open() as f:
        for row in csv.DictReader(f):
            a,b,r,A28,A29,A30,A32 = (
                int(row[k]) for k in ('a','b','r','A28','A29','A30','A32'))
            if not historical and (A29 or (A28 and not before28)):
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
                        if not (historical or before28 or before21):
                            # At d=0 the projection of 2A27 through 23 has rank 1.
                            # It contains every actual double there. See early21.md.
                            if state[0]!='I' and (state[1]=='C' or u!=int(state[0]=='S')):
                                continue
                            if not before_in21 and state[1]=='I':
                                continue
                            assert b+h<=4 and a>=24+2*h
                            if not (before_in21 or before_theta):
                                # The rank through 23 is c18+c21+u = 1-i18+theta.
                                if state[:2].count('C')+u != 1-int(state[0]=='I'):
                                    continue
                                assert state[1]=='S' and u==int(state[0]=='S')
                                assert a>=25+2*h and 27+tau<=a+b<=28+tau
                                if not before_b30:
                                    # A double starting at 30 requires i18 = 1.
                                    # Apply to each state before projecting. See b30.md.
                                    if state[2]=='C' and state[0]!='I':
                                        continue
                                    assert a>=26+2*h-S30 and b+h<=3+S30
                        result=(a,b),(t27,t31,t35,tau),h,S30
                        if details:
                            yield (*result,A30,A32,state,u,v,w)
                        else:
                            yield result


if __name__=='__main__':
    rows = list(possibilities(before_theta=True))
    old = list(possibilities(historical=True))
    assert len(old)==1366 and len({r[0] for r in old})==40
    past = list(possibilities(before28=True))
    assert len(past)==1086 and len({r[0] for r in past})==36
    prior = list(possibilities(before21=True))
    assert len(prior)==411 and len({r[0] for r in prior})==30
    step=list(possibilities(before_in21=True))
    assert len(step)==312 and len({r[0] for r in step})==27
    assert len(rows)==192 and len({r[0] for r in rows})==26
    assert {r[0] for r in step}-{r[0] for r in rows}=={(27,0)}
    assert {r[0] for r in prior}-{r[0] for r in rows}=={(23,4),(23,5),(26,4),(27,0)}
    assert all(t[0] == 1 for _,t,_,_ in rows)
    assert all(sum(p)>=26+t[3] for p,t,_,_ in rows)
    def ranks(pool, expected):
        for i, sizes in expected:
            counts = [len({p for p,t,h,s in pool if t[i]==k}) for k in range(len(sizes))]
            assert counts==sizes
            print('PASS exact rank counts',('t31' if i==1 else 'tau'),counts)
    print('Checkpoint before theta = 0, 192 rows and 26 pairs')
    ranks(rows, [(1,[10,17,17]), (3,[0,7,13,12,9,5])])
    current = list(possibilities(before_b30=True))
    pairs = {r[0] for r in current}
    assert (len(current),len(pairs))==(120,22)
    assert {r[0] for r in rows}-pairs=={(24,3),(24,4),(25,2),(26,1)}
    print('Checkpoint after theta = 0, 120 rows and 22 pairs')
    ranks(current, [(1,[7,12,13]), (3,[0,4,8,8,6,4])])
    latest = list(possibilities())
    kept = {r[0] for r in latest}
    assert (len(latest),len(kept))==(105,20)
    assert pairs-kept=={(25,3),(25,4)}
    print('Checkpoint c30 <= i18, 105 rows and 20 pairs')
    ranks(latest, [(1,[5,9,13]), (3,[0,3,7,8,6,4])])
    print('PASS pairs before i18', sorted(kept))
    final=list(incoming_witnesses())
    current_pairs={r[0] for r in final}
    assert len(final)==48 and len(current_pairs)==16
    assert kept-current_pairs=={(27,3),(28,3),(30,2),(32,1)}
    print('PASS i18 = 1, 48 rows and 16 pairs',sorted(current_pairs))

    after=list(current_witnesses())
    xi_pairs={r[0] for r in after}
    assert len(after)==36 and len(xi_pairs)==13
    assert current_pairs-xi_pairs=={(26,2),(27,1),(28,0)}
    print('PASS xi = 0, A32 = 0, 36 rows and 13 pairs',sorted(xi_pairs))
