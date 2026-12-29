"""Check the two lifts against five signed comparison equations.

Pass the root of the archive/pre-simplify checkout, as in section 15.
"""
from collections import defaultdict
from functools import cache
from pathlib import Path
import sys
from zipfile import ZipFile

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
if len(sys.argv) != 2:
    raise SystemExit("Usage: python3 -B math/74-global/bridge.py ARCHIVE")
fiber = Path(sys.argv[1]).resolve() / 'batch_20261215/fiber'
sys.path.insert(0, str(fiber))
from v17 import read_rows, no_mixed, no_path, U, Inputs
import mixed17 as m
from binary import apply, bits

archive = Inputs(ZipFile(fiber / 'v17_data.zip'))
m.init(archive)

# The mixed solver uses shifted target coordinates and zero-based indices.
tests = {
    7: [((196,17,1), (193,15,1), 0),
        ((196,17,2), (193,15,1), 0),
        ((198,17,10), (193,15,1), 2)],
    10: [((198,17,10), (197,15,3), 0),
         ((201,17,6), (197,15,3), 0)]
}

assert len(m.P[198,17]) == 6
assert all(m.c((198,17,10), (198,17,j)) == ({0} if j == 4 else set())
           for j in range(6))
assert U(198,17,2) == [0,0,0,0,64,0]
assert U(199,18,2) == [0,12,4,8,0,0,4]
assert not any(U(199,17,2))
assert no_path(m.PD,199,17,3,(200,19,2))

forms = {}
for i, equations in tests.items():
    src = (198,16,i)
    assert all(not m.c(q,src) for q in m.Q[198,16])
    assert apply(U(198,16,2),1<<i) == (8 if i==10 else 0)
    no_mixed((198,17,10),src)
    assert all(no_path(m.PD,*src,(199,18,j)) for j in bits(70))
    expr = {m.H((198,17,10),src)}
    expr.update((0,m.raw('u',198,16,2,i,j)) for j in bits(70))
    if i==10:
        expr.add((0,m.raw('u',199,17,2,3,2)))
    for target, source, index in equations:
        expr ^= m.mixed(target,source)[index]
    # Collect the remaining secondary variables by their primary monomial.
    terms = defaultdict(set)
    for v in expr:
        if isinstance(v,int):
            terms[v].add(())
        else:
            a,b = v
            assert isinstance(a,int)  # all H variables have cancelled
            if isinstance(b,int):
                terms[a,b].add(())
            else:
                terms[a].add(b)
    forms[i] = terms

wanted = set().union(*(r for form in forms.values() for r in form.values()))
rows = read_rows(archive,'m',wanted) | read_rows(archive,'u',wanted)

@cache
def expand(term):
    if term not in rows:
        return frozenset([term])
    return frozenset(m.xor(expand(k) for k in rows[term]))

for i, form in forms.items():
    for factor, terms in form.items():
        assert not m.xor(expand(t) for t in terms), (i,factor)
    print('PASS signed comparison with two eta products on',1<<i,
          'using',len(tests[i]),'mixed equations')
print('PASS',len(rows),'triangular secondary equations, all primary monomials retained')
