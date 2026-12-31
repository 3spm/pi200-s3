"""Check the remaining primary entries from the ordinary chart."""
from pathlib import Path
import gzip,json
if not __debug__: raise RuntimeError("Keep assertions enabled")
root=Path.cwd()/"math"
cells={}
for file in ('70-grade21/primary','73-doubles/extra'):
    for n,s,i,row in json.loads(gzip.decompress((root/(file+'.json.gz')).read_bytes())):
        assert (n,s,i) not in cells
        cells[n,s,i]=row

def count(n,s):
    indices=sorted(i for m,j,i in cells if m==n and s==j)
    assert indices and indices==list(range(len(indices)))
    return len(indices)

def cols(n,s,d,mask):
    out=[]
    for k in range(count(n,s)):
        value=0
        for j in range(count(n+d-1,s+1)):
            for m,i,w in cells[n+d-1,s+1,j]:
                if m==d and i==k and (w & mask).bit_count()%2:
                    value^=1<<j
        out.append(value)
    return out

assert cols(199,21,2,1)==[0]*5
assert cols(199,21,3,3)==[8,0,0,0,16]
print('PASS extension of eta on Y21[6] and Y21[12]')
assert cols(197,34,1,1)==[0]*count(197,34)
assert cols(198,33,2,1)==[0,0,32,0,0,0,64]
assert cols(198,33,3,3)==[1,0,0,0,4,8,0]
print('PASS double on Q34, both extension columns on T33')
# The early block of 70-grade21 omits the arrows entering 20.
for n,s,i,row in json.loads(gzip.decompress((root/'71-unit2/primary.json.gz').read_bytes())):
    if s<=20: cells[n,s,i]=row
def product(v,c):
    w=0
    for i,u in enumerate(c):
        if v>>i&1: w^=u
    return w
assert product(23,cols(199,19,2,1))==0
assert product(23,cols(199,19,3,3))==32
assert cols(201,19,1,1)==[0]*count(201,19)
print('PASS separate check on Y19[23], top Z20[32]')
