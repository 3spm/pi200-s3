"""Combine the filtration-14 relative cut, the two actual lifts and the global ledger."""
from split import *
import subprocess
def calc(g0=41,split0=10,l0=67):
    # I13, a subcount of I, is not bounded more closely than 0<=I13<=I.
    rows=[]
    for I in range(l0+1):
        for O in range(l0+1-I):
            for J in range(min(3,O)+1):
                L=l0-I-O
                a0=max(3,split0-I-J)
                # worst I13=I. Apply the better of the cuts through 17 and 18.
                G17=g0-I-2*O+2*J
                G18=G17+1-I
                Gmin=max(G17,G18)
                b=min((L-a0)//2,L-Gmin)
                if b<0 or L-b>64:continue
                a=L-2*b
                G=L-b
                H=L+b
                assert a>=a0 and G>=Gmin and G<=64
                assert H<=2*l0-g0-max(1,I)-2*J
                rows.append(dict(I=I,O=O,J=J,L=L,G=G,a=a,b=b,H=H))
    assert rows
    answer=dict(L0=l0,through17=g0,through18=g0+1)
    for x in ('b','H'):
        top=max(r[x] for r in rows)
        answer['max_'+x]=top
        answer['attaining_'+x]=[r for r in rows if r[x]==top]
    answer['min_a_at_L0']=min(r['a']for r in rows if r['L']==l0)
    return answer

def verify():
    root=BASE/'batch_20261215'
    ans=json.loads(subprocess.check_output([sys.executable,'-B',str(root/'fiber/v14.py')]))
    assert ans==json.loads((root/'fiber/v14.json').read_text())
    assert ans['V14_V15_V16_tested_boundary_rank']==0
    assert ans['filtration14_hidden_double_on_kernel']==0 and ans['Cj18']==[0,8,16,0,0]
    # The f17 test and C17 rank are passed by an earlier replay.
    sb=json.loads((root/'driver/split17.json').read_text())
    assert sb['mixed']['G0']==41 and sb['mixed']['k']==10
    assert sb['tests']==[1,3,2,1,1,1,1]
    m,_=constrained(CERT/'wide_affine.json.gz')
    r=R(m)
    U=m.data
    Y13=fixed(r.mat(201,13))
    assert U.dim[200,13]-rank(Y13+[1])==3
    assert U.dim[200,12]-rank([3])==1
    assert not any(U.h[200,15])
    R17=fixed(r.mat(200,17))
    J17=compose(Actions(m).get('coextension',199,17),m.j(200,17))
    D17=fixed(U.m[200,17,0])
    assert not any(D17)
    Q17=[(v&~8)|dot(x,128)<<4 for v,x in zip(R17,J17,strict=True)]
    assert rank(Q17)==3 and not Q17[2] and not R17[2]
    # 2 paid incoming, 3 primary tests and 1 signed hidden test on 4.
    residual17=len(D17)-2
    f17=residual17-rank(Q17)-1
    f18=len(U.m[200,18,0])-rank(fixed(U.m[200,18,0]))-1
    assert (f17,f18)==(1,3)
    prefix_length=2+6+6+8+3+5+4
    doubles=1+3+f17+f18
    assert prefix_length-doubles==26
    assert 26+1+17-2-2+3-1==42
    data=dict(prefix=prefix_length,doubles_when_I13_zero=doubles,primary=calc(38),mixed=calc())
    assert [data['mixed'][k]for k in ('max_b','max_H','min_a_at_L0')]==[27,92,17]
    return data

if __name__=='__main__':
    result=verify()
    print({k:v for k,v in result['mixed'].items()if type(v)==int})
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2)+'\n')
