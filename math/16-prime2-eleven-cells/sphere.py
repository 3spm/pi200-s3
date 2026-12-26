"""Check the sphere product used in sphere.md.
Run python3 -B sphere.py /path/to/unpacked/archive/pre-simplify
"""
from pathlib import Path
from zipfile import ZipFile
import json
import sqlite3
import sys

if not __debug__:
    raise ValueError("Run with assertions")
root = Path(sys.argv[1])
database = ZipFile(root / "lower_20261215/inputs/kervaire_database.zip")

def load(tag, bound):
    db = sqlite3.connect(":memory:")
    db.deserialize(database.read(f"kervaire/{tag}_AdamsSS_t{bound}.db"))
    return db

S, M = load("S0", 261), load("C2", 200)
def get(n, s, table="ss", fields="base,diff,level", moore=False):
    db, tag = (M, "C2") if moore else (S, "S0")
    order = " order by id" if table != "relations" else ""
    return db.execute(
        f"select {fields} from {tag}_AdamsE2_{table} where s=? and t=?{order}",
        (s, n+s),
    ).fetchall()

def basis(n, s, moore=False):
    return [(mon, [int(i)-(s<<19) for i in ids.split(",")])
            for mon, ids in get(n, s, "basis", "mon,repr", moore)]

# Sphere x, y and the differential of y.
assert basis(184, 12) == [
    ("1119,1", [338]), ("1118,1", [337]), ("1,1,72,1,324,1", [339])]
assert ("2","5",9998) in get(184, 12)
assert len(basis(183, 14)) == 6
assert basis(183, 14)[5] == ("0,3,72,1,324,1", [334])
assert ("5","2",2) in get(183, 14)

# The kernel of inclusion is the incoming h_0 line, by the bottom count.
labels = {}
for row in (root / "work/lower/m200.ids").read_text().splitlines():
    n,s,j,cell,k = map(int, row.split())
    col = labels.setdefault((n,s), [])
    assert j == len(col)
    col.append((cell,k))
assert [k for c,k in labels[183,14] if c == 0] == [329,330,331,332,333]
assert labels[184,12][0] == (0,337)
with ZipFile(root / "batch_20261215/fiber/v17_data.zip") as z:
    chart = json.loads(z.read("work/sub60/moore_d3/solution_joint.json"))["rows"]
r = chart["184,12"]
assert r["source_D2_fixed"] and r["source_dimension"] == 4
assert r["source_cycles"] == [1,2,4,8]

# At (183,15) the third page is a line supporting a third differential.
assert len(basis(183, 15)) == 4
assert set(get(183, 15)) == {
    ("1","0",2), ("0,3","1",9997), ("3","3",9998), ("2","2,4",9998)}
assert ("3","0",2) in get(182, 17)
assert ("2,4","2",2) in get(182, 17)
assert ("1","0,3",3) in get(182, 18)

# Multiply by the Moore image of h_4. The two choices agree in the quotient.
assert basis(15, 1) == [("7,1",[4])]
assert basis(15, 1, True) == [("7,1,0",[4])]
assert get(15, 1, moore=True) == [("0",None,9000)]
assert ("1,1,7,1,72,1;0,2,8,1,68,1",) in get(72, 12, "relations", "rel")
assert basis(199, 13)[2] == ("7,1,1118,1", [421])
assert basis(199, 13)[5] == ("0,2,8,1,68,1,324,1", [423])
assert labels[199,13][3] == (0,421)
assert (0,423) not in labels[199,13]

# The specific test on the stable Moore chart has no incoming d_2 ambiguity.
r = chart["199,13"]
assert r["target_B2_is_exact"] and r["target_B2_upper"] == []
assert r["source_D2_fixed"]
row = r["columns_hex"][r["source_cycles"].index(8)]
assert r["quotient_tests"] == [1,2,4,8,16,32]
assert [int(x,16) for x in row] == [0,1<<6065,0,0,1<<6066,1<<6067]
print("The product is M(199,13)[8]. Its third differential vanishes.")
