"""Verify V14, V15, V16 edges and the ordinary filtration-14 kernel."""
import gzip,json,sys
from pathlib import Path

if not __debug__:raise RuntimeError("Run with assertions")
HERE=Path(__file__).resolve().parent
B=HERE.parents[1]/'bockstein_20261214'
sys.path[:0]=[str(B),str(B/'theory_agent'),str(HERE.parent/'c17')]
from verify import DX,up,term,equation,op,cells,coproduct,digest,source
from family import constrained
from inputs import CERT
from split_rank import fixed
from actions import Actions
from binary import compose,apply,kernel,rank,bits,dot

def raw():
    certificate=json.loads(gzip.decompress((HERE/'v14.json.gz').read_bytes()))
    goals={}
    for j in (4,5):
        for i in range(5):
            x,z=(203,17,i),(202,15,j)
            assert not set(DX[x]) & set(up[z])
            goals[f'eta_{j}_{i}']=(term(x,z,0),0)
    for j in range(7):
        goals[f'm_{j}']=(term((200,16,2),(201,14,j),0),int(j==4))
    for j in range(6):
        goals[f'du_{j}']=(term((201,19,3),(202,17,j),0),0)
    for j in range(4):
        goals[f'de_{j}']=(term((202,20,2),(203,18,j),0),0)
    assert certificate['goals'].keys()==goals.keys()
    seen=set()
    for name,(target,b) in goals.items():
        v={target}
        if b:v.add(None)
        for k in certificate['goals'][name]:
            seen.add(k)
            n,s,i,m,t,j,h=certificate['keys'][k]
            v.symmetric_difference_update(equation((n,s,i),(m,t,j),h))
        assert not v,name
    assert seen==set(range(len(certificate['keys'])))
    return dict(resolution_sha256=digest(source),identities=len(goals),raw_equations=len(seen))

def run():
    out=raw()
    m,_=constrained(CERT/'wide_affine.json.gz')
    a=Actions(m)
    # Direct filtration-14 kernel. Nothing is specialized.
    h=op(200,14,1)
    assert h==[256,0,256,0,0,0,256]==fixed(m.data.m[200,14,0])
    assert op(200,15,1)==[0]*9
    H=m.data.m[200,14,1]
    Z=kernel(h)
    assert len(Z)==6
    for z in Z:
        for symbols in zip(*H):
            acc=0
            for j in bits(z):acc^=symbols[j]
            assert acc==0
    # Moore-source coextension, ordered bottom then top.
    coproduct(3,2,{(2,0,0)})
    assert op(200,14,3,2)==[0,0,16,0,0,0,0]
    assert op(201,14,2)==[0,0,0,32,64,0,0]
    C=a.get('coextension',200,14)
    assert C==compose(op(200,14,3,2),m.bottom(200,14))+compose(op(201,14,2),m.top(200,14).reps)
    assert C==[0,16,0,0,0,0,0,0,0,32,64,0,0]
    D=fixed(m.differential(200,14))
    assert D==[0]*10+[512,0,0]
    assert m.j(200,16)[2]==512
    assert fixed(m.data.m[201,14,0])==[0,0,0,0,4,0,0]
    assert set(compose(C,kernel(D)))=={0,16,32}
    assert op(202,15,2)==[8,0,0,0,0,0,16]
    assert op(202,16,2)==[0]*4
    assert len(cells[202,17])==6 and len(cells[203,18])==4
    assert op(201,19,2)==[0,2,2,4,2]
    assert [dot(v,4)for v in op(201,19,2)]==[0,0,0,1,0]
    cj=compose(a.get('coextension',199,18),m.j(200,18))
    assert cj==op(200,18,2)==[0,8,16,0,0]
    D18=fixed(m.data.m[200,18,0])
    assert D18==[0,0,1,0,0] and apply(D18,2)==0
    assert not dot(cj[2],8)
    assert rank([dot(v,8) for v in compose(cj,kernel(D18))])==1
    out.update(filtration14_ordinary_cycle_dimension=len(Z),
               filtration14_hidden_double_on_kernel=0,
               V14_coextension_on_second_cycles=[16,32],
               V14_V15_V16_tested_boundary_rank=0,
               W18_test_mask_after_C=8,Cj18=cj,ordinary_tested_symbol=2)
    return out
if __name__=='__main__':print(json.dumps(run(),indent=2))

