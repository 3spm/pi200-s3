"""Short replay of the conditional f17 rank test. See c17.md."""
from pathlib import Path
import json,sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from family import constrained,chart_rows
from binary import apply,rank,compose,dot,kernel
from r_join import R
from actions import Actions
from inputs import BASE,CERT
from split_rank import fixed
from d3flags import chart_value
def check():
    m,_=constrained(CERT/'wide_affine.json.gz')
    a=Actions(m)
    r=R(m)
    t=chart_rows()['202,15']
    assert t['source_cycles_exact'] and t['target_B2_is_exact']
    assert t['target_B2_upper']==[64]
    v=[chart_value(t,1<<i,128)for i in range(7)]
    assert v==[1<<2506,0,1<<2513,0,1<<2513,0,1<<2520]
    z=json.loads((BASE/'swarm/hidden_right.json').read_text())['xor']
    assert int(z[740],16)==1<<2513
    assert int(z[898],16)==(1<<2506)^(1<<2520)
    assert fixed(m.data.m[202,16,0])==[64,64,64,0]
    assert a.get('coextension',200,13)==[0]*12
    assert a.get('coextension',200,14)==[0,16,0,0,0,0,0,0,0,32,64,0,0]
    assert fixed(m.differential(200,14))==[0]*10+[512,0,0]
    U=a.get('coextension',199,17)
    for c in m.differential(200,15):
        assert all(not dot(u,128)or not y for u,y in zip(U,c,strict=True))
    J=compose(U,m.j(200,17))
    assert J==[0,32,0,32,224,32,64]
    assert fixed(r.mat(201,17))==[0,112,0]
    assert fixed(m.data.m[201,17,0])==[0,0,0]
    D=fixed(r.mat(200,17))
    assert rank(D+[8])==3
    assert apply(D,4)==apply(D,112)==0
    assert apply(J,4)==0 and apply(J,112)==128
    assert dot(apply(J,10),128)==dot(apply(J,64),128)==0
    assert not any(fixed(m.data.m[200,17,0]))
    assert m.data.dim[200,17]==7
    out={}
    for g in (36,39):
        tab=[]
        for I in range(68):
            for J17 in range(4):
                for O in range(J17,68-I):
                    L=67-I-O
                    G=g+1-I-2*O+2*J17
                    k=max(1,7-I-J17)
                    b=min(L-G,(L-k)//2)
                    if b<0:continue
                    assert 3*b<=126-g-J17
                    if g==39 and b==29:assert J17==0 and O==2
                    if g==36 and b==30:assert J17==0 and O==0
                    tab.append((b,I,J17,O))
        best=max(v[0]for v in tab)
        out[g]={'ceiling':best,'extrema':[x for x in tab if x[0]==best]}
    print(out)
    (HERE/'c17.json').write_text(json.dumps(out,indent=1)+'\n')
if __name__=='__main__':check()
