"""The two new secondary identities and the stable Moore target column.

The argument is the archive/pre-simplify tree. Only 63 mixed equations
are needed, split between the two tests. We use the two auxiliary
vanishings of the filtration-17 comparison in fiber/v17.md.
"""
from collections import defaultdict
from functools import cache
import json
from pathlib import Path
import sys
from zipfile import ZipFile

if not __debug__:
    raise RuntimeError("Run with assertions enabled")
fiber = Path(sys.argv[1]).resolve() / 'batch_20261215/fiber'
sys.path.insert(0, str(fiber))
from v17 import read_rows, no_path, no_mixed, U, M
import mixed17 as m
from binary import apply, bits, dot

z = ZipFile(fiber / 'v17_data.zip')
m.init(z)
tests = json.loads(Path(__file__).with_name('rows.json').read_text())
assert {i: len(t) for i, t in tests.items()} == {'5': 8, '10': 55}


def q(n, s, x):
    """Primary comparison in the shifted coordinates of mixed17."""
    v = 0
    for j, dest in enumerate(m.Q[n, s]):
        t = m.xor(m.c(dest, (n, s, i)) for i in bits(x)) - {1983}
        assert t <= {0}, t
        if t:
            v |= 1 << j
    return v


assert q(199, 14, 1) == 16
assert [q(198, 17, 1 << i) for i in range(6)] == [0, 0, 0, 0, 1024, 0]
assert len(m.P[198, 17]) == 6
assert apply(U(199, 14, 2), 1) == 128
assert apply(U(200, 15, 2), 128) == 16
assert U(198, 17, 2) == [0, 0, 0, 0, 64, 0]
assert U(199, 18, 2) == [0, 12, 4, 8, 0, 0, 4]
assert not any(U(199, 17, 2))
assert no_path(m.PD, 199, 17, 3, (200, 19, 2))

# solution_joint uses the stable *target* coordinates. Take only the
# coefficient on 1024 of d3 at (195,13), keeping the variables symbolic.
stable = json.loads(z.read('work/sub60/moore_d3/solution_joint.json'))['rows']['195,13']
assert stable['source_D2_fixed'] and stable['target_B2_is_exact']
assert stable['target_B2_upper'] == [12]
col = stable['columns_hex'][stable['source_cycles'].index(16)]
assert int(col[stable['quotient_tests'].index(1024)], 16) == 1 << 5518

forms = []
for i in (5, 10):
    assert not q(198, 16, 1 << i)
    assert apply(U(198, 16, 2), 1 << i) == (8 if i == 10 else 0)
    no_mixed((198, 17, 10), (198, 16, i))
    assert all(no_path(m.PD, 198, 16, i, (199, 18, j)) for j in bits(70))

    # H on the stable comparison and the two successive eta actions.
    expr = {m.H((198, 17, 10), (198, 16, i))}
    expr.update((0, m.raw('u', 198, 16, 2, i, j)) for j in bits(70))
    if i == 10:
        expr.add((0, m.raw('u', 199, 17, 2, 3, 2)))
    for dest, src, index in tests[str(i)]:
        expr ^= m.mixed(tuple(dest), tuple(src))[index]
    a = defaultdict(set)
    for term in expr:
        if isinstance(term, int):
            a[term].add(())
        else:
            c, b = term
            assert isinstance(c, int)
            if isinstance(b, int):
                a[c, b].add(())
            else:
                a[c].add(b)
    forms.append(a)

wanted = set().union(*(terms for a in forms for terms in a.values()))
rows = read_rows(z, 'm', wanted) | read_rows(z, 'u', wanted)


@cache
def expand(k):
    if k not in rows:
        return frozenset([k])
    return frozenset(m.xor(expand(t) for t in rows[k]))


for i, a in zip((5, 10), forms, strict=True):
    remainder = {}
    for c, terms in a.items():
        if c == 1983 or (isinstance(c, tuple) and 1983 in c):
            continue
        r = m.xor(expand(t) for t in terms)
        r.discard(m.raw('m', 174, 10, 0, 2, 0))
        if r:
            remainder[c] = r
    assert not remainder, (i, remainder)
    print('U(198,16) input', 1 << i, 'comparison difference zero')
print('Signed triangular rows used', len(rows))
