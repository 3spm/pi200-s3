"""Run with Python 3 and the path to a pi200-s3 checkout. No writes to the checkout."""
import csv
from itertools import product
from pathlib import Path
import sys
sys.dont_write_bytecode = True
if not __debug__:
    raise SystemExit("Please keep assertions enabled.")
root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
sys.path.insert(0, str(root / "math/75-h"))
from w import possibilities
rows = list(possibilities(before_b30=True,details=True))
current = {r[0] for r in possibilities()}
pairs = {r[0] for r in rows}
with (root / "data/allowed.csv").open() as f:
    assert current == {(int(r["a"]), int(r["b"])) for r in csv.DictReader(f)}
assert pairs-current == {(25,3),(25,4)} and len(current) == 20
assert len(rows) == 120 and len(pairs) == 22
only = [r for r in rows if r[0] == (25, 4)]
assert len(only) == 1
assert {p for p in pairs if p[1] == 4} == {(25,4)}
pair, tau, h, s, A, B, state, *rest = only[0]
assert (state, h, s, A, B) == ("CSCCC", 0, 0, 1, 0)
assert {r[0] for r in rows if r[6] != "CSCCC"} == pairs - {(25,4)}
print("Unique historical candidate for (25,4)", only[0])

def span(columns):
    result = {0}
    for c in columns:
        result |= {x ^ c for x in result}
    return result

# Basis in degree 200 through 35. The last three lie on the terminal layer.
d18, d30, r, u, k, v, f = (1 << i for i in range(7))
D = (d18, d30, r, u)
def both(e, j):
    return e | (j << 7)
count = 0
# Even allow arbitrary terminal J for the grade 32 and 33 preimages.
# X35[1] can be omitted since J image in the terminal layer lies in <f,k,v>.
for a,b,c,d,correction,upper32,upper33 in product(range(2),range(2),
        range(2),range(2),range(2),span([f,k,v]),span([f,k,v])):
    cols = [both(t,t) for t in D]
    cols += [
        both(r ^ (a*u) ^ (b*k), u ^ (c*k)),
        both(v, r ^ v ^ u ^ (correction*k)),
        both(u ^ (d*k), upper32),
        both(k, upper33),
        both(0, f), both(0, k)
    ]
    # Through 34 all terminal components disappear.
    low = span([x & both(15,15) for x in cols])
    assert len(low) == 2**6
    img = span(cols)
    assert len(img) == 2**10
    assert {x & 127 for x in img} == span([*D,k,v])
    ker_e_image = {x>>7 for x in img if not (x&127)}
    assert len(ker_e_image) == 2**4
    assert {x & 15 for x in ker_e_image} == span([r,u])
    if not (upper32 & v or upper33 & v):
        assert ker_e_image == span([r,u,k,f])
        late = span(cols[4:])
        z_r, z_u = both(r,u), both(u,0)
        assert z_r in late and z_u in late
        t_u = both(u,u) ^ z_u
        t_r = both(r,r) ^ z_r ^ t_u
        assert (t_u, t_r) == (both(0,u), both(0,r))
        assert len(late) == 2**6
    count += 1
print("Checked", count, "possible choices of the undetermined table entries.")
print("The ten specified vectors have joint rank 10, with rank 6 through 34.")
print("Their right image has rank 6. The left image on the right kernel has rank 4.")
print("This checks implications only. No upper bound on the actual joint rank was imposed.")
print("Current candidate count", len(current), "after excluding", sorted(pairs-current))
