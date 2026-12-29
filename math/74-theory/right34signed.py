"""Verify incoming representatives for five products with the 34 symbol."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import gzip
import json

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here = Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/'41-incoming37'))
import verify as w

with TemporaryDirectory() as td:
    p = Path(td)/'input'
    alg = w.Algebra(22)
    with p.open('w') as f:
        w.tables(f,alg)
        w.primary(f,json.loads(gzip.decompress(w.file.read_bytes())),alg)
    w.run(p,here/'right34.hpp',stems=w.stems,grades=w.grades,
          widths=(16,15,13,11,9),max_gap=5,extended=True)
