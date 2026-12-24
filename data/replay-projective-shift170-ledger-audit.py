"""Audit the filtration-12 hypothesis, the Z15 fourth page, and an exact conditional cut."""
from contextlib import redirect_stdout
from io import StringIO
from itertools import product
from pathlib import Path
import csv
import json
import runpy
import struct
import sys

D=Path(__file__).resolve().parent
ROOT=Path('bounds_20261220').resolve()
sys.path.insert(0,str(ROOT/'proofs'))
import chartcalc as C
from protect_check import protect

with redirect_stdout(StringIO()):
    protect(C.t)
assert C.third(201,12)==([2],[{2384:40,2388:256}],[])
assert C.rank([40,256])==2
assert C.t.spaces(0,201,15)[1]==([8],[8])
assert C.third(201,15)==([2,4,8,16],[{2409:8},{},{},{}],[])
assert C.third(202,12)==([1,2],[{2487:20},{2384:2,2490:20,2388:16}],[8])
for p,q,r in product((0,1),repeat=3):
    # The geometric Moore-source comparison has assigned p2384=p2388=0.
    ker=[4,16]+([] if p else [2])
    im=[20*q,20*r]
    assert C.span(im)<=C.span(ker)
    dim=C.rank(ker)-C.rank(im)
    assert dim==3-p-int(bool(q or r))
    assert 4 in C.span(ker) and 4 not in C.span(im)
for f in range(1,12):
    fp=ROOT/'source/work/wide'/f'dg{f}.bin'
    with fp.open('rb') as h:
        while row:=h.read(16):
            s,t,k,v=struct.unpack('<IIII',row)
            assert s==f and t-s!=202
            h.seek(8*v,1)

assert [C.app(C.r(201,15),x)for x in (4,16,20)]==[256,256,0]
assert C.app(C.eta(199,14),128)==256
assert C.d2(199,14,128)==C.D(199,14,128)=={}
assert not any(C.eta(198,18))
assert C.t.spaces(0,199,19)[1]==([],[])
assert C.third(200,16)==([1,2,4,8],[{2330:8},{},{},{}],[])
assert C.r(200,19)==[8,8,0,0,23]
assert C.matrix(200,19,'ex2C1')==[0,0,0,2,256]
assert C.t.spaces(1,202,20)[1]==([],[])
assert all(not (v&256) for col in C.third(203,17,1)[1] for v in col.values())

F=runpy.run_path(str(ROOT/'bounds.py'))
R=F['restrictions']()
F['extra'](R,'filtration 37 split rank at least one',-1,(-1,['a37']))
assert len(R)==372
a_row,b_row=F['objective'](1,0),F['objective'](0,1)
neg=lambda r:{k:-x for k,x in r.items()}
rows=list(R.values())+[(-1,{'I12':-1})]
out=json.loads((D/'projective-Z12-conditional-duals.json').read_text())
assert len(out)==19
pts={tuple(map(int,r[:2]))for r in list(csv.reader(Path('bounds_20261223/allowed.csv').open()))[1:]}
length59={p for p in pts if p[0]+2*p[1]==59}
assert len(length59)==17
assert {(a,b)for a,b,w in out}==length59|{(6,20),(9,21)}
for a,b,w in out:
    nrows=rows+[(a-1,a_row),(1-a,neg(a_row)),(b,b_row),(-b,neg(b_row))]
    assert [j for j,v in w]==sorted({j for j,v in w})
    V={}; bound=0
    for j,v in w:
        assert isinstance(j,int) and 0<=j<len(nrows) and isinstance(v,int) and v>0
        h,r=nrows[j]; bound+=h*v
        for k,d in r.items():
            V[k]=V.get(k,0)+d*v
    assert bound<0 and all(v>=0 for v in V.values())
print('PASS: prior third vanishing, new Z15 fourth-page ranks, R test, and 19 conditional cut certificates.')
