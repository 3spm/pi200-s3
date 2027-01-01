"""A Moore extension in degree 194 and its conditional payoff."""
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

def possibilities_for_top(alpha):
    assert alpha in (0,1)
    return [m for m in range(8) if not m&1 and (bool(m&2)^bool(m&4)) and not (alpha and m&2)]

def counts():
    from w import possibilities
    assert possibilities_for_top(0)==[2,4]
    assert possibilities_for_top(1)==[4]
    rows=list(possibilities(details=True))
    pairs={r[0] for r in rows}
    if_forced=[r for r in rows if r[6][2]=='I']
    after={r[0] for r in if_forced}
    assert (len(rows),len(pairs),len(if_forced),len(after))==(105,20,27,12)
    assert pairs-after=={(27,3),(28,3),(29,2),(30,2),
                         (31,1),(32,0),(32,1),(33,0)}
    for t,nu_zero,nrows,npairs in [(0,0,105,20),(0,1,57,14),(1,0,27,12),(1,1,15,8)]:
        chosen=[u for u in rows if (not t or u[6][2]=='I') and (not nu_zero or u[6][4]=='I')]
        surviving={u[0] for u in chosen}
        assert (len(chosen),len(surviving))==(nrows,npairs)
        if t and nu_zero:
            assert surviving=={(26,2),(27,1),(27,2),(28,0),(28,1),(29,0),(29,1),(30,0)}
    print('PASS joint conditional counts 20, 14, 12, 8 for the eta and nu tests')
    print('PASS top 2 allowed gives no filter. Top 2 impossible implies 27 rows, 12 pairs.')
    print('Conditional removals', sorted(pairs-after),flush=True)

if __name__=='__main__':
    counts()
    if sys.argv[1:]!=['--count-only']:
        import h30sigma
        h30sigma.widths=h30sigma.widths[:7]
        h30sigma.main(Path(__file__).resolve().with_suffix('.hpp'))
