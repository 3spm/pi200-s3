"""Check the extension of lock17.md to all second cycles at filtration 15.
Run python3 -B check18.py PATH, where PATH contains batch_20261215.
"""
from pathlib import Path
import sys
if not __debug__:raise RuntimeError('Enable assertions')
src=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/'source'
sys.path.insert(0,str(src/'batch_20261215'/'transfer'))
from jumpcones import *
from verify import R,fixed
M=coeffs()
with ZipFile(here/'seven-inputs.zip')as a,ZipFile(here/'cells.zip')as b,tempfile.TemporaryDirectory()as name:
    class Join:
        def read(self,key):return b.read(key)
        def open(self,key):return (a if key in a.namelist()else b).open(key)
    sec.HERE=Path(name)
    P=c.Primary(Join())
op=P.Q
def H(n,s,d,x):return apply(op(n,s,d),x)
def d2(n,s):return fixed(M[0,n,s])
def cone(k,n,s,x):
    assert not H(n,s,k,x) and not any(M[0,n,s][x.bit_length()-1])
    assert x.bit_count()==1 and not any(M[k,n+k,s][P.raw(k,n+k,s)[0].index(x<<P.dim[n+k,s])])
def third(n,s,x,support):
    a=chart[f'{n},{s}']
    assert a['source_cycles_exact'] and a['target_B2_is_exact']
    assert x in a['source_cycles']
    tests=[h for h in a['quotient_tests'] if chart_value(a,x,h)==0]
    assert rank(tests)+rank(support)==rank(tests)+len(support)
    assert rank(tests)==P.dim[n-1,s+3]-len(support)
    assert not any(dot(v,h) for v in support for h in tests)
# The new cone rows control hidden eta on R of every possible input.
for x in [4,8,16]:cone(2,201,15,x)
assert op(201,15,2)==[8,0,0,0,0]
assert op(201,16,2)==[8,0,16,32,0]
assert op(202,15,2)==[8,0,0,0,0,0,16]
assert not any(op(202,16,2))
assert not any(d2(202,15))
assert op(201,19,2)==[0,2,2,4,2]
for x,y in [(16,16),(32,24)]:
    cone(1,188,15,x)
    assert H(188,15,16,x)==y
    third(188,15,x,[32,72,128])
assert not any(op(188,16,1))
assert H(186,17,2,2)==128 and not any(op(187,18,16))
assert not any(op(188,18,8))
assert op(187,19,16)==[0,2,2,2,2]
assert not any(dot(x,4) for x in d2(203,18))
for x,y in [(8,6),(64,8),(256,16)]:
    cone(1,188,16,x)
    assert H(188,16,16,x)==y
assert H(196,16,8,2)==4
third(196,16,2,[])
r=R(m)
assert fixed(r.mat(203,17))==[35,0,0,0,0]
assert fixed(r.mat(202,15))==[0,0,20,8,0,0,0]
assert fixed(r.mat(188,15))==[54,10,0,8,0,0]
assert op(187,16,16)==[20,0,52,8,0,32]
assert compose(op(195,16,8),op(188,15,8))==[8,0,0,0,0,0]
assert not any(x&1 for x in d2(203,15))
assert not any(x&8 for x in d2(202,17))
assert op(200,18,2)==[0,8,16,0,0]
assert d2(200,18)==[0,0,1,0,0]
assert not any(op(200,13,3,2)+op(201,13,2))
assert not any(op(200,12,3,2)+op(201,12,2))
assert m.j(201,12)==[4,8]
print('PASS alpha on 16 and 32, the hidden eta test on R, and the filtration-18 coextension test')
