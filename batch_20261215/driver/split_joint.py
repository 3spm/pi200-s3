"""Simultaneous tests at 17 and 18. Count the integer region, without assuming attainability."""
from split import *
from binary import kernel
from moore import evaluate,symbols
from inputs import HOME_ZIP
import subprocess
root=BASE/'batch_20261215'
def check():
    src=root/'fiber/v17_data.zip'
    ans=json.loads(subprocess.check_output([sys.executable,'-B',str(root/'fiber/v17.py'),str(src if src.exists() else HOME_ZIP)]))
    assert ans==json.loads((root/'fiber/v17.json').read_text())
    m,_=constrained(CERT/'wide_affine.json.gz')
    u=m.data
    r=R(m)
    assert ans['normalized']==[2,8,16]
    assert ans['joint_values']==[0,0,1]
    assert ans['stable_pairs']==[[8,0],[256,0],[0,4],[16,32]]
    K=ans['literal_kernel']
    R17=fixed(r.mat(200,17))
    J17=compose(Actions(m).get('coextension',199,17),m.j(200,17))
    T=[(x&~8)|(dot(y,128)<<4) for x,y in zip(R17,J17,strict=True)]
    assert rank(T)==3 and len(T)==7 and K==[4,10,34]
    assert rank(K)==3 and not any(compose(T,K)) and not any(compose(R17,K))
    # f12 hidden double column on the second input. It is a universal cycle.
    # Incoming d2 to U(200,14) vanishes by R_201,12 and injectivity below.
    R14=fixed(r.mat(200,14))
    assert rank(compose(R14,[2,8,32]))==3
    assert all(not y or i in (1,3,5) for c in u.m[201,12,0] for i,y in enumerate(c))
    assert fixed([u.m[200,12,1][1]])==[68]
    assert not any(u.m[200,12,0][1])
    assert not any(u.h[200,12]+u.h[200,13])
    assert rank(fixed(r.mat(201,14))+[68]+ans['normalized'])==6
    assert rank(fixed(u.m[200,14,0]))==1
    assert not any(compose(fixed(u.m[200,14,0]),[67,56,68,2,8,16]))
    assert rank(K)-1-1==1 # signed hidden R and joint functional leave just the paid 10
    assert 7-3-1-1-2==0 # primary rank 3, two extra independent tests, two paid incoming
    prev=json.loads((root/'driver/split18.json').read_text())
    assert prev['mixed']['through18']==42
    assert prev['prefix']==34 and prev['doubles_when_I13_zero']==8
    return 43

def calc():
    g=check()
    pairs=set()
    for I in range(65):
        for O in range(65-I):
            L=67-I-O
            for J in range(min(3,O)+1):
                # Allow the full I as loss of normalizations, including I_13 and I_14.
                lo=max(3,10-I-J)
                Gmin=max(41-I-2*O+2*J,g-2*I-2*O+2*J)
                bmax=min((L-lo)//2,L-Gmin)
                for b in range(max(0,L-64),bmax+1):
                    a=L-2*b
                    assert a+3*b<=91-2*J and b<=27
                    pairs.add((a,b))
    initial={(a,b)for a in range(3,65)for b in range(30)if a+b<=64 and a+2*b<=67 and a+3*b<=94}
    prev={(a,b)for a,b in initial if b<=27 and a+3*b<=92}
    assert pairs=={(a,b)for a,b in prev if a+3*b<=91}
    bounds={'max_b':max(b for a,b in pairs),'max_H':max(a+3*b for a,b in pairs),
            'min_a_at_L0':min(a for a,b in pairs if a+2*b==67)}
    assert list(bounds.values())==[27,91,19]
    return dict(mixed=bounds,counts=[len(initial),len(prev),len(pairs)],
                by_b={b:[min(a for a,d in pairs if d==b),max(a for a,d in pairs if d==b)]for b in range(28)})
if __name__=='__main__':
    data=calc()
    print(data['mixed'],data['counts'])
    Path(__file__).with_suffix('.json').write_text(json.dumps(data,indent=2)+'\n')
