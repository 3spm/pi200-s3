"""New n=204 Moore-to-Cnu comparison. Supply the extracted archive root.
The signed [16] hidden-nu test on X14[68] is supplied separately.
"""
import sys,os,gzip,json,subprocess,tempfile
from pathlib import Path
from zipfile import ZipFile
from functools import reduce
from operator import xor
if not __debug__:raise RuntimeError('Enable assertions')
base=Path(sys.argv[1]).resolve()/'bounds_20261220'
src=base/'source'
B=src/'bockstein_20261214'
folder=src/'batch_20261215/transfer'
proof=base/'proofs'
res=B/'left/full21.res'
sys.path[:0]=[str(B),str(B/'right_agent')]
import secondary as sec
from binary import apply,dot,units
# Compute the shifted R comparison explicitly on the coefficients needed here.
def comparison():
 with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'L'
    out=Path(tmp)/'L.txt'
    subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-I'+str(proof/'degrees'),proof/'powerlift/compare.cc','-o',exe],check=True)
    subprocess.run([exe,proof/'projective/power21.alg',res,res,'202','16','12','4','1','50',out],check=True,stderr=subprocess.DEVNULL)
    data={};vals=[1];var=0
    for line in out.read_text().splitlines():
        index,n,s,j,i,*row=map(int,line.split())
        assert index==len(vals)
        if row:
            assert row.pop()==index
            z=reduce(xor,(vals[v]for v in row),0)
        else:
            var+=1
            z=1<<var
        vals.append(z)
        data[n,s,j,i]=z
    return data
# Read only the two finite-source d2 blocks and their primary basis.
with ZipFile(folder/'seven-inputs.zip')as a, ZipFile(folder/'cells.zip')as b, tempfile.TemporaryDirectory()as tmp:
    class Join:
        def read(self,key):return b.read(key)
        def open(self,key):return (a if key in a.namelist()else b).open(key)
    sec.HERE=Path(tmp)
    P=sec.Primary(Join())
D={(k,n,s):cols for k,n,s,cols in json.loads(gzip.decompress((folder/'cones-b.json.gz').read_bytes()))
    if (k,n,s) in [(4,204,14),(1,199,12),(0,199,12),(0,199,13)]}
def raw(k,n,s):return P.raw(k,n,s)[0]
def act(key,n,s,x):
    k,l,w,f,_=key
    i=P.project(k,n,s,x)
    assert apply(raw(k,n,s),i)==x
    return apply(raw(l,n+w,s+f),apply(P.map(key,n,s),i))
T=dict(sec.mixedops())['M_to_Cnu']
assert T==(1,4,5,1,((0,0,4),(0,1,1),(1,0,8),(1,1,2)))
assert raw(1,199,12)==[1,2,4] and P.dim[199,12]==2
assert not any(map(any,D[1,199,12])) and not any(map(any,D[0,199,12]))
assert [act(T,199,12,x)for x in [1,2,4]]==[512,4,0]
assert P.Q(201,12,4)==[0,2]
assert P.Q(198,12,3,2)==[0] and P.Q(198,12,7,8)==[2]
assert P.dim[198,15]==8 and P.dim[197,15]==7
assert P.Q(200,15,4)==[2,0,0,0,8,0,0,0,0]
def pull(V,h):return sum(dot(y,h)<<i for i,y in enumerate(V))
assert pull(P.Q(198,15,6,4),16)==64 and pull(P.Q(197,15,7,8),16)==96
for x in raw(1,198,15):
 assert dot(act(T,198,15,x),16)==dot(x,64+(96<<8))
assert raw(4,204,14)==[1,2,4,32,128,256,512,2048,4096]
assert raw(4,203,16)==[1,4,16,128,256,512,2048,4096,8192]
assert [col[2]for col in D[4,204,14]]==[0,0,0,0,0,1<<415,0,0,0]
assert not any(map(any,D[0,199,13]))
print('T kills the pure bottom. Test 16 pulls to top 64 and bottom 96. Its only possible d2 ambiguity is coefficient 415.')
# A direct ordinary chart lookup, with two archived linear consequences.
row=json.loads((B/'inputs/work/sub60/operations/d3_joint_solution.json').read_bytes())['rows']['199,12']
assert row['target_B2_is_exact'] and row['target_B2_upper']==[]
assert row['source_cycles']==[1,2] and row['quotient_tests']==units(8)
assert int(row['columns_hex'][0][1],16)==1<<2172
assert int(row['columns_hex'][0][6],16)==1<<2177
assert int(row['columns_hex'][1][6],16)==1<<2185
eq=json.loads((B/'swarm/r_join.json').read_bytes())['xor']
assert int(eq[569],16)==(1<<2172)^(1<<2075)
assert int(eq[599],16)==1<<2185
print('The [2],[64] coordinates are p2075 and p2177. The second input misses [64].')
L=comparison()
u=L[5,2,1000,0]
assert L[199,12,0,0]==1
assert L[199,12,1000,0]==1^u
w=L[199,12,1001,0]
for i in range(8):
    assert L[198,15,5,i]^L[198,15,6,i]==dot(7,1<<i)
    assert L[198,15,1006,i]==dot(5,1<<i)^(u if i==6 else 0)
# u and w arbitrary. Pull test 16 through TL and Tj on the common third differential.
for U in (0,1):
 for W in (0,1):
    assert act(T,199,12,4^(1^U)^(W<<1))==act(T,199,12,(1^U)^(W<<1))
    assert (5^(64*U))^7^((1^U)*64)==66
print('With coefficient 415 zero, naturality gives [66]d3(Y12[1])=0, or p2075=p2177.')
