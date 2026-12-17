"""Verify a short hidden sigma argument for p2506=0. Pure Python 3.11+."""
from collections import defaultdict
from functools import cache
from pathlib import Path
import hashlib,gzip,json,sys

if not __debug__:raise RuntimeError("Run with assertions.")
HERE=Path(__file__).resolve().parent
B=HERE.parents[1]/'bockstein_20261214'
W=B/'inputs/work'
sys.path.insert(0,str(W/'secondary'))
from milnor import Algebra, add, bits

def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
source=W/'prime2/w27.res'
assert digest(source)=='88b668771761afd86fde141f4d7e73b5d84c1a28ff39f1e4e3741f585e2ca222'
DX={};up=defaultdict(dict);cells=defaultdict(list);gens=[]
with source.open() as f:
    assert tuple(map(int,next(f).split()))==(10,27,156,204,3113)
    for line in f:
        n,s,i,k,*edges=map(int,line.split())
        x=n,s,i
        assert i==len(cells[n,s]) and len(edges)==2*k
        DX[x]={gens[j]:val for j,val in zip(edges[::2],edges[1::2])}
        assert len(DX[x])==k
        for z,v in DX[x].items():
            assert n>=z[0] and s==z[1]+1
            up[z][x]=v
        cells[n,s].append(x);gens.append(x)
assert len(gens)==3113
A=Algebra(16)
def degree(x,z):return x[0]+1-z[0]
def term(x,z,h):
    assert x[1]==z[1]+2 and 0<=degree(x,z)<16
    assert 0<=h<len(A.base[degree(x,z)])
    return x,z,h

@cache
def pair(x,z):
    paths=[]
    for y,m in DX[x].items():
        if y not in up[z]:continue
        for a in A.vec(m,degree(x,y)):
            for b in A.vec(up[z][y],degree(y,z)):
                paths.append((a,b))
    return A.secprod(paths,degree(x,z)+1)

@cache
def equation(x,z,h):
    """One Milnor coefficient of the ordinary secondary compatibility equation."""
    d=degree(x,z)+1
    assert x[1]==z[1]+3 and 1<=d<=15 and 0<=h<len(A.base[d])
    assert x[0]<204 and z[0]>156
    row=set();rhs=0
    for y,v in DX[x].items():
        e=degree(y,z)
        if e<0:continue
        for a in A.vec(v,d-e):
            rhs^=A.obstruction(a,pair(y,z))
            for j,b in enumerate(A.base[e]):
                if A.mul(a,b)>>h&1:row.symmetric_difference_update([term(y,z,j)])
    for y,v in up[z].items():
        e=degree(x,y)
        if e<0:continue
        for a in A.vec(v,d-e):
            for j,b in enumerate(A.base[e]):
                if A.mul(b,a)>>h&1:row.symmetric_difference_update([term(x,y,j)])
    if rhs>>h&1:row.add(None)
    return row

def check_witnesses():
    goals={}
    for j,b in [(0,1),(2,0),(3,1),(5,0)]:
        goals['sig_'+str(j)]=(b,{term((201,18,i),(194,16,j),0)for i in [1,7]})
    for i in range(len(cells[194,16])):
        goals['d_195_14_'+str(i)]=(45>>i&1,{term((194,16,i),(195,14,0),0)})
    for j in range(len(cells[202,16])):
        for i in [1,7]:
            goals[f'd202_{j}_{i}']=(0,{term((201,18,i),(202,16,j),0)})
    for j in range(len(cells[202,15])):
        for i in range(len(cells[201,17])):
            goals[f'd_202_15_{j}_{i}']=(0,{term((201,17,i),(202,15,j),0)})
    for n in [196,197]:
        for j in range(len(cells[n,14])):
            for i in range(len(cells[n-1,16])):
                goals[f'd{n}_{j}_{i}']=(0,{term((n-1,16,i),(n,14,j),0)})
    for j in range(len(cells[196,14])):
        for i in range(len(cells[196,16])):
            if i!=5:goals[f'two196_{j}_{i}']=(0,{term((196,16,i),(196,14,j),0)})
    for n,d,i,key in [(200,2,1,'eta'),(198,4,7,'nu')]:
        for j,h in enumerate(op(n,16,d)):
            if not h:goals[f'{key}_{j}']=(0,{term((201,18,i),(n,16,j),0)})
    data=json.loads(gzip.decompress((HERE/'witnesses.json.gz').read_bytes()))
    assert goals.keys()==data['goals'].keys()
    for name,(rhs,terms) in goals.items():
        if rhs:terms.add(None)
        for k in data['goals'][name]:
            n,s,i,m,t,j,h=data['keys'][k]
            terms.symmetric_difference_update(equation((n,s,i),(m,t,j),h))
        assert not terms,name
    assert len(data['keys'])==equation.cache_info().currsize
    return {key:len(ids) for key,ids in data['goals'].items()}

def sigma(n,s):
    assert A.base[8][0]==8
    return [sum((DX[x].get(y,0)&1)<<x[2]for x in cells[n+7,s+1])for y in cells[n,s]]

def op(n,s,d,m=1):
    """The primary functional with mask m in increasing dual Milnor degree d."""
    return [sum(((DX[t].get(u,0)&m).bit_count()%2)<<t[2]for t in cells[n+d-1,s+1])
            for u in cells[n,s]]
def hit(cols,x):return add(cols[i]for i in bits(x))
def coproduct(d,m,pairs):
    for a in range(1,d):
        for i,u in enumerate(A.base[a]):
            for j,v in enumerate(A.base[d-a]):
                assert (A.mul(u,v)&m).bit_count()%2==int((a,i,j)in pairs)
def third_rows():
    coproduct(3,2,{(2,0,0)})           # xi_2
    coproduct(6,4,{(4,0,0)})           # xi_2^2
    coproduct(6,5,{(2,0,0)})           # xi_1^6 + xi_2^2
    coproduct(7,8,{(6,2,0),(4,0,1)})   # xi_3
    assert op(200,17,2)==[0,32,0,32,224,32,64]
    assert op(198,17,4)==[8,0,0,16,0,0]
    assert not any(x&2 for x in op(200,17,2))
    assert not any(x&128 for x in op(198,17,4))
    assert op(200,16,2)==[4,0,0,0]
    assert op(198,16,4)==[5,0,0,1,0,0,0,0,0,0,0]
    # Both primary kernels are coordinate subspaces.
    for n,k,i in [(200,2,1),(198,4,7)]:
        for j,h in enumerate(op(n,16,k)):
            if not h:assert not set(DX[201,18,i])&set(up[n,16,j])
    # Moore lifts with bottom symbol 1 or 2 and zero top.
    assert op(196,14,1)==[0,0,0]
    assert op(196,15,1)==[0,0,32,0,0,0]
    # eta cone. Test bit 2 on j(3), the nu-extension of mask 6.
    assert hit(op(197,14,4),6)==0
    assert hit(op(197,14,6,5),6)==3
    assert all(not x&2 for x in op(196,17,6,5))
    # nu cone. Test bit 128 on raw images of three maps.
    q=op(199,14,4)
    assert q==[4,8,0,0,0,32,0,0]
    assert op(197,14,2)==[64,128,0,0,0]
    assert op(197,14,6,4)==[0,0,2,0,0]
    assert op(196,14,3,2)==[64,0,0]
    assert op(196,14,7,8)==[67,20,0]
    assert all(not x&128 for x in op(196,17,6,4)+op(195,17,7,8))
    # j(4),j(8),j(32) vanish. The remaining combinations are images with
    # zero bottom coordinate. Third differentials all have zero bit 128.
    zero=[q[0],q[1],q[5]]
    for a,b in [(4,0),(0,2),(1,1)]:
        assert hit(op(197,14,2),a)^hit(op(196,14,3,2),b)==0
        zero.append(hit(op(197,14,6,4),a)^hit(op(196,14,7,8),b))
    assert zero==[4,8,32,2,20,67]
    # Sigma test is bit 2 + bit 128 on mask 3. Eta cone kills bit 2.
    zero.append(3)
    span={0}
    for c in zero:span|={v^c for v in span}
    assert span==set(range(128))
    return {'nu_cone_test_zero_on':zero[:-1],'eta_cone_bit2_zero_on':3,
            'bit128_of_d3_on_U202_15':[0]*7}


def run():
    assert len(cells[194,16])==6 and len(cells[201,18])==8
    assert len(cells[202,16])==4 and len(cells[201,17])==3
    assert sigma(195,14)==[3,2,20,0]
    assert sigma(194,16)==[0,4,0,0,0,0]
    amb=sigma(194,17)
    assert amb==[146,12,112,96,0]
    assert all((v&130).bit_count()%2==0 for v in amb+[64])
    for j in bits(45):
        for i in [1,7]:
            assert not set(DX[201,18,i])&set(up[194,16,j])
    lengths=check_witnesses()
    assert add([1,0,1,0])==0
    out={'ordinary_resolution_sha256':digest(source),
         'distinct_secondary_rows':equation.cache_info().currsize,
         'witnesses':len(lengths),'d2_on_195_14_first':45,'sigma_source':3,
         'sigma_on_194_17':amb,'test_mask':130,
         'hidden_test_on_inputs_1_4_8_32':[1,0,1,0], **third_rows()}
    print(json.dumps(out,indent=2))
if __name__=='__main__':run()

