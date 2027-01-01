"""Verify the six-test formula and the conditional payoff of W18[2]."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

def payoff():
    from w import possibilities
    rows=list(possibilities(details=True))
    pairs={r[0] for r in rows}
    kept=[r for r in rows if r[6][4]=='I']
    after={r[0] for r in kept}
    assert (len(rows),len(pairs),len(kept),len(after))==(105,20,57,14)
    assert pairs-after=={(26,3),(27,3),(28,3),(30,2),(32,1),(33,0)}
    assert all(r[2]<=2 for r in kept)
    print('PASS conditional only. A hit leaves 57 rows and 14 pairs, removing',
          sorted(pairs-after), flush=True)

def third_and_ranks():
    # The two geometric scalar evaluations are cited in w18line.md.
    # Check the columns, including earlier images, and the rank alternatives.
    d=Path(__file__).resolve().parents[1]
    chart=(d/'45-no15/ordinary.txt').read_text().split('-1\n')
    assert len(chart)==3 and not chart[2]
    second,third=[{tuple(t[:3]):t[3:] for line in x.splitlines()
                   if (t:=list(map(int,line.split())))} for x in chart[:2]]
    assert second[203,15,1]==second[203,15,3]==[0]
    assert third[203,15,2]==[2,1011,24,1012,24,0]
    assert third[203,15,8]==[1,1251,16,0]
    assert all(v==[0] for (n,s,i),v in second.items() if (n,s)==(203,16))
    for coeff in range(8):
        dual=2*(coeff&1)+4*((coeff>>1)&1)+32*(coeff>>2)
        linear=lambda x:(x&dual).bit_count()%2
        kernel={x for x in range(0,64,2) if not linear(x)}
        assert 8 in kernel and 16 in kernel
        assert len(kernel)==(16 if coeff else 32)
        image={u^(2*linear(x)) for u in (0,1,16,17) for x in range(0,64,2)}
        assert (2 in image)==bool(coeff)
    print('PASS two third columns, three remaining functional entries and both ranks',flush=True)

def evaluate(k,v,w,a,b):
    """Use *actual*, commonly placed scalar columns. No such values are assumed."""
    def P(t):
        t1,t2,t3,t4,t5,t6=t
        return t6^t5^t4^t3^(v&t1)^(w&t2)
    if any(x not in (0,1) for x in (k,v,w,*a,*b)):
        raise ValueError('Expected binary entries')
    return P(a)^(k&P(b))

def column(bits):
    return sum(x<<j for j,x in enumerate(bits))

def determinant(k,v,w,d,a,b):
    # Six correction columns and the input. Row zero reads Z25[32].
    columns=[column([k,*a]),column([1,*b]),
             column([0,1,0,0,v,0,0]),column([0,0,1,0,0,w,0]),
             column([0,0,0,1,1,0,0]),column([0,d,1,0,1^(d&v),w,1]),
             column([0,0,0,0,0,1,1])]
    pivots={}
    for x in columns[1:]+columns[:1]:
        while x:
            j=(x&-x).bit_length()-1
            if j not in pivots:
                pivots[j]=x
                break
            x^=pivots[j]
    assert set(range(6))<=pivots.keys()
    return int(len(pivots)==7)

def algebra():
    # Exhausting this matrix pattern proves an identity, not realization.
    from itertools import product
    for k,v,w,d,*bits in product((0,1), repeat=16):
        a,b=bits[:6],bits[6:]
        assert evaluate(k,v,w,a,b)==determinant(k,v,w,d,a,b)
    print('PASS all 65536 binary assignments in the determinant identity',flush=True)

def verify():
    import h30sigma
    here=Path(__file__).resolve().parent
    arithmetic=(here/'a28value13.hpp').read_text().split('// The scalar and Sq^1')[0]
    assert arithmetic.count('assert(max_gap==9)')==1
    arithmetic=arithmetic.replace('assert(max_gap==9)','assert(max_gap==16)')+'}\n'
    base=(here/'l20.hpp').read_text()
    main='void check(const Computation& c){l20::run(c);}'
    assert base.count(main)==1
    with TemporaryDirectory() as name:
        path=Path(name)/'joint.hpp'
        path.write_text(f'#include "{here.parent}/66-hidden19/sigma_common.hpp"\n'
                        +arithmetic+base.replace(main,'')+f'#include "{here}/w18line.hpp"\n')
        h30sigma.main(path)

if __name__=='__main__':
    payoff()
    third_and_ranks()
    if sys.argv[1:]!=['--count-only']:
        algebra()
        verify()
