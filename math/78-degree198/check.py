"""Quick replay. Run from the pi200-s3 repository root."""
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib
import gzip
import runpy
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Keep assertions enabled.")
here = Path(__file__).resolve().parent
root = Path.cwd()
if not (root / "math/75-h/w.py").exists():
    raise RuntimeError("Run this from the root directory of the pi200-s3 checkout.")
runpy.run_path(str(here / "primary.py"), run_name="__main__")
data = gzip.decompress((here / "checked.txt.gz").read_bytes())
assert hashlib.sha256(data).hexdigest() == "3f339bfbff69bb3e2a9e7bce41a6d4949b06fcd54cae9927ac16ccd346f758aa"
with TemporaryDirectory() as temp:
    source = Path(temp) / "checked.txt"
    source.write_bytes(data)
    exe = Path(temp) / "verify"
    subprocess.run(["c++", "-std=c++20", "-O1", "-I", root / "math/66-hidden19",
                    here / "fixture.cc", "-o", exe], check=True)
    subprocess.run([exe, source], check=True)

sys.path.insert(0, str(root / "math/75-h"))
from w import possibilities

def epsilon(row):
    _,(_,t31,_,_),_,s,_,a32,_,_,_,w = row
    assert a32-w == 1+s-t31 and a32-w in (0,1)
    return a32-w

def needs_source(row):
    return row[3]==0 and epsilon(row)==1

def replay(rows, counts, target):
    all_pairs = {row[0] for row in rows}
    low = [row for row in rows if sum(row[0])==28]
    need = [row for row in rows if needs_source(row)]
    other = [row for row in rows if not needs_source(row)]
    assert all(needs_source(row) for row in low)
    assert {r[0] for r in low} == target == all_pairs-{r[0] for r in other}
    actual = (len(rows), len(all_pairs), len(low), sum(map(epsilon,rows)),
              len(need), len({r[0] for r in need}), len(other), len({r[0] for r in other}))
    assert actual == counts
    print("PASS",len(rows),"witnesses for", len(all_pairs),"pairs.")
    print("All",len(low),"witnesses with a+b=28 need the marked source.")
    print("Excluding this source at every grade would leave",len(other),
          "witnesses for",actual[-1],"pairs and remove",sorted(target))

target = {(26,2),(27,1),(28,0)}
print("Checkpoint after the calculation at 21")
replay(list(possibilities(before_b30=True,details=True)),
       (120,22,8,27,12,7,108,18),target|{(25,3)})
print("Current projection after the calculation at 30")
replay(list(possibilities(details=True)),(105,20,6,24,9,5,96,17),target)
