"""Replay the finite inputs and exact arithmetic for the grade-37 split test.

Run from the repository root. --generate needs SciPy;
normal replay does not. The geometric proof and inherited inputs are in README.md.
"""
from pathlib import Path
import csv, io, json, sys, runpy, hashlib
from functools import cache, reduce
from operator import xor
from zipfile import ZipFile

here = Path(__file__).resolve().parent
assert __debug__
root = Path.cwd()
res = root/'bockstein_20261214/tail_inputs/lower'
tp = root/'bockstein_20261214/inputs/work'
for x in [root/'bockstein_20261214',tp/'thirdpage',tp/'secondary']:
    sys.path.insert(0,str(x))
from kappa import Resolution, Product, Algebra

def split_chart(bts):
    return json.loads(bts.decode().split('=',1)[1].strip().rstrip(';'))

def check_chart(s):
    B=s['bullets']
    def deg(i): return (round(B[i]['x']),round(B[i]['y']))
    def row(n,f): return [(i,b['l']) for i,b in enumerate(B) if deg(i)==(n,f)]
    assert row(194,35)==[(15044,9983),(15045,9998)]
    assert any(q['i']==15045 and q['r']==2 and q['j']==[15238] for q in s['diffs'])
    assert any(q['p']==[15443] for q in s['prods']['15044'])
    assert row(195,36)==[(15441,2),(15442,4),(15443,9000),(15444,9996),(15445,9998)]
    assert not any(15443 in q['j'] for q in s['diffs'] if q['j'] is not None)

za=root/'work/sources/PI200_section217_certificate.zip'
assert hashlib.sha256(za.read_bytes()).hexdigest()=='8ac629d40adc87a9c5b838ef6429101a1ea7125def43338801fc0d843ab1de51'
with ZipFile(za) as z, ZipFile(io.BytesIO(z.read('section202_input.zip'))) as zz:
    for f in ['central/S0.js','central/oldS0.js']:
        check_chart(split_chart(zz.read(f)))
if '--author' in sys.argv:
    check_chart(split_chart(Path(sys.argv[sys.argv.index('--author')+1]).read_bytes()))

D,R={},{}
for L in (res.parent/'exponent/cmp44w14.txt').open():
    a,n,s,i,j,*rest=map(int,L.split())
    assert not rest or rest[-1]==a
    D[a]=tuple(rest[:-1]) if rest else None
    R[n,s,i,j]=a
@cache
def nf(v):
    if v==0:return frozenset({0})
    if D[v] is None:return frozenset({v})
    return reduce(xor,map(nf,D[v]),frozenset())

sd={(n,f,x):i for n,f,i,c,x in (tuple(map(int,L.split())) for L in (res/'lin45.ids').open())}
mrow=[(i,c,x) for n,f,i,c,x in (tuple(map(int,L.split())) for L in (root/'work/baer/q198.ids').open()) if (n,f)==(196,36)]
v=[nf(R[200,37,i,5]) for i,c,x in mrow]
assert v==[frozenset()]*7+[frozenset({0})]
bitmask=sum(1<<sd[195,36,x] for (i,c,x),u in zip(mrow,v) if c==1 and u=={0})
assert bitmask==16

p=Product.__new__(Product)
p.A=Algebra(21)
p.S=p.M=Resolution(res/'lin45.res')
assert [p.multiply(194,35,1<<j,1,1) for j in (0,1)]==[16,0]
# Align the other resolution slice by actual generator IDs, not dimension.
other=root/'work/lower/lin38'
oid={(n,f,x):i for n,f,i,c,x in (tuple(map(int,L.split())) for L in other.with_suffix('.ids').open())}
assert {(n,f,x):i for (n,f,x),i in sd.items() if (n,f) in {(194,35),(195,36)}} == {
    (n,f,x):i for (n,f,x),i in oid.items() if (n,f) in {(194,35),(195,36)}}
p2=Product.__new__(Product)
p2.A=Algebra(21)
p2.S=p2.M=Resolution(other.with_suffix('.res'))
assert [p2.multiply(194,35,1<<j,1,1) for j in (0,1)]==[16,0]
print('PASS: U(200,37) mask 32 -> Moore mask 128 -> stable mask 16 = surviving chart class 15443')

g=runpy.run_path(str(root/'bounds_20261220/bounds.py'))
R=g['restrictions']()
g['extra'](R,'filtration 37 split rank at least one',-1,(-1,['a37']))
forms=[(-1,3),(1,1),(1,2),(1,3),(1,0),(0,1),(0,3)]
G={f'{u},{v}':g['objective'](u,v) for u,v in forms}
cert=here/'duals.json'
if '--generate' in sys.argv:
    C=g['solve'](R,G)
    g['verify'](R,G,C)
    cert.write_text(json.dumps(C,indent=1)+'\n')
vals=g['verify'](R,G,json.loads(cert.read_text()))
caps={(u,v):vals[f'{u},{v}']+u for u,v in forms}
assert caps=={(-1,3):54,(1,1):57,(1,2):59,(1,3):77,(1,0):57,(0,1):21,(0,3):65}

with (root/'bounds_20261220/Pi200-allowed.csv').open() as f:
    c=csv.reader(f); header=next(c); old=[tuple(map(int,r)) for r in c]
def ok(r):
    a,b=r[:2]
    return a>=4 and all(u*a+v*b<=c for (u,v),c in caps.items())
keep=[r for r in old if ok(r)]
dropped=[r for r in old if not ok(r)]
assert len(old)==787 and len(keep)==754 and len(dropped)==33
for name,rows in [('allowed.csv',keep),('excluded.csv',dropped)]:
    text=''.join(','.join(map(str,r))+'\n' for r in [header]+rows)
    if '--generate' in sys.argv:(here/name).write_text(text)
    assert (here/name).read_text()==text
print('PASS: seven exact dual bounds and two CSVs; 787 -> 754')
