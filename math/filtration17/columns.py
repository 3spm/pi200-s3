"""Additional data for the grade-17 and grade-20 tests. Read the archived primary and affine entries directly."""
import json,sys,tempfile
from pathlib import Path
from zipfile import ZipFile
if not __debug__:raise RuntimeError('Enable assertions')
root=Path(sys.argv[1]).resolve()
t=root/'batch_20261215'/'transfer'
sys.path.insert(0,str(t))
from jumpcones import chart,chart_value,promoted,old,bits,apply,coeffs,sec,c
Z=promoted()[0]
for name in ('core','fiber_wide','r_join','hidden_right','compatibility_joint','fiber_sigma','fiber_left','beta','mixed196','direct694','right_extension'):
 for v in json.loads((old/'swarm'/(name+'.json')).read_text())['xor']: Z.add(int(v,16))
for j in [923,2257,2381,2407,2251]:Z.add((1<<j)^1)
def third(n,s,x):
 r=chart[f'{n},{s}']
 return {h:list(bits(y))for h in r['quotient_tests']if(y:=Z.reduce(chart_value(r,x,h)))}
for n,s,L,B in [(202,16,[3,5,8],[]),(187,14,[2,4,8],[40,128,16]),(195,14,[2],[])]:
 r=chart[f'{n},{s}']
 assert r['target_B2_is_exact'] and r['target_B2_upper']==B
 for x in L:assert third(n,s,x)=={}
assert third(195,14,4)=={4:[1966],8:[1966]}
assert third(199,12,1)=={1:[2074],2:[2075],4:[2077],8:[2174],16:[2175],32:[2176],64:[2177],128:[2178]}
with ZipFile(t/'seven-inputs.zip')as a,ZipFile(t/'cells.zip') as b,tempfile.TemporaryDirectory()as name:
 class Join:
    def read(self,key):return b.read(key)
    def open(self,key):return (a if key in a.namelist()else b).open(key)
 sec.HERE=Path(name)
 P=c.Primary(Join())
M=coeffs()
def d2(k,n,s,x):
 a=P.raw(k,n,s)[0]
 i=P.project(k,n,s,x)
 assert apply(a,i)==x
 z=M[k,n,s]
 dst=P.raw(k,n-1,s+2)[0]
 f={}
 for j in bits(i):
    for q,p in zip(dst,z[j],strict=True):
       for r in bits(p):f[r]=f.get(r,0)^q
 return {r:v for r,v in f.items()if v}
def span(L):
 r={0}
 for v in L:r.update({a^v for a in r})
 return r
Q=P.Q
assert not any(apply(Q(200,14,4),x)for x in (4,64))
assert not any(v&16 for v in Q(200,15,4))
assert d2(4,204,14,68<<P.dim[204,14])=={414:4,415:16}
assert not any(apply(Q(200,17,2),x)for x in [4,10,34])
assert not any(v&4 for v in Q(200,18,2))
assert not any(d2(0,202,17,x)for x in P.raw(0,202,17)[0])
E=[r^(w<<P.dim[200,16])for w,r in zip(Q(198,15,2),Q(198,15,3,3))]
assert E==[0,4100,0,0,0,0,4,4096]
assert not any(d2(1,188,14,x)for x in [64,128,256])
assert P.dim[188,14]==5 and [apply(Q(187,14,16),x)for x in (2,4,8)]==[8,16,32]
assert not any(Q(187,15,1))
assert not any(apply(Q(194,18,8),x)for x in Q(187,17,8))
assert set(Q(186,18,16))=={0,2}
assert not any(d2(0,195,14,x)for x in (2,4))
assert [apply(Q(195,14,8),x)for x in (2,4)]==[2,20]
assert apply(Q(194,17,8),12)==16
assert Q(194,18,8)==[30,16,0,0,0]
assert {v for x in P.raw(0,202,16)[0]for v in d2(0,202,16,x).values()}=={64}
assert Q(202,15,2)==[8,0,0,0,0,0,16]
assert not any(Q(202,16,2))
assert not any(d2(2,203,15,x<<P.dim[203,15])for x in (4,8,16))
assert span(Q(201,16,2))==span([8,16,32])
assert Q(201,19,2)==[0,2,2,4,2]
assert Q(200,17,2)==[0,32,0,32,224,32,64]
print('Grade-17 extension, products, cofibers, and ordinary third columns.')

# Additional comparisons at grade 20.
key=dict(sec.mixedops())['h2C1']
for x in (64,128,256):
 v=P.project(1,188,14,x)
 assert not apply(P.raw(1,189,15)[0],apply(P.map(key,188,14),v))
assert not any(d2(2,189,14,x)for x in P.raw(2,189,14)[0])
assert not any(d2(0,189,14,x)for x in P.raw(0,189,14)[0])
assert not any(Q(187,15,2))
assert span([apply(Q(196,17,8),x)for x in Q(189,16,8)])=={0,8}
assert Q(188,17,16)==[0,0,8,4,8,0,4,0,0]
assert apply(Q(201,17,2),2)==32
assert apply(Q(202,18,2),32)==1
assert span(Q(200,21,2))=={0,16}
assert not any(Q(201,22,2))
assert not any(x&8 for x in Q(201,23,2))
print('Two short comparison lifts in grades 15 and 19.')
assert not d2(0,200,18,16) and not third(200,18,16)
assert chart['200,18']['target_B2_is_exact'] and not chart['200,18']['target_B2_upper']
assert not apply(Q(200,18,4),16)
assert P.dim[204,18]==1 and d2(4,204,18,32)=={0:3}
assert Q(200,19,4)==[4,0,0,0,24]
assert chart['199,22']['target_B2_is_exact'] and not chart['199,22']['target_B2_upper']
assert [third(199,22,x) for x in (1,2,4,8,16)]==[{1:[2245],2:[0],4:[2247],16:[2249]},{1:[0],4:[0]},{1:[2254],4:[2254],16:[0]},{},{}]
assert not any(apply(Q(199,22,4),x)for x in (8,16))
assert P.dim[203,22]==5 and not any(d2(4,203,22,x)for x in (256,512))
assert not any(Q(199,23,4))
print('Partial lift of 3 at 203,20 from a hidden nu-product.')
