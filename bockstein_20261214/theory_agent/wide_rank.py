"""Wider primary input in rank transport at f12.
Use python3 -B theory_agent/wide_rank.py [rebuild].
"""
from pathlib import Path
import sys,json,subprocess
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent))
from leftops import read
from transport import check as transport
from binary import kernel,apply,rank
from family import constrained
from inputs import CERT
from r_join import R
from split_rank import fixed

def rebuild():
    def run(*args): subprocess.run(args,cwd=here,check=True)
    run(sys.executable,'-B','wide.py','36')
    run('clang++','-std=c++17','-O2','../left/rawloop.cc','-o','rweaker')
    run('./rweaker','p36.alg','f36.res','f36.res','204','13','32','5','2','43','rw32.txt','-1','0','0')

def extremes(L0,g):
    end={}
    for p in range(3):
        for d in range(min(p,1)+1):
            # r is the rank on final raw cycles of R20112, with D2 nonzero iff d.
            for r in range(int(p==0),min(1-d,2-p)+1):
                top=None
                pairs=[]
                for j in range(20):
                    for O in range(d,L0-p-j+1):
                        I=p+j
                        L=L0-I-O
                        # A split at 12 contributes one direct generator and protects one
                        # Moore-source cycle. A paid D2 pair uses neither late capacity.
                        k=max(1,6-I+d+2*r)
                        G=g-I-2*O+2*d+r
                        b=min((L-k)//2,L-G)
                        if b<0:continue
                        a=L-2*b
                        assert a>=k and 2*b+O+d+2*r<=L0-6
                        assert 3*b<=2*L0-g-6-3*d-3*r
                        if top is None or b>top:pairs=[];top=b
                        if b==top:pairs.append([I,O,a,b,L])
                end[f'I12={p},d={d},r={r}']=dict(top=top,attaining=pairs)
    return end

def check():
    transport()
    v,_=read(here/'rw32.txt')
    assert v[201,12]=={(0,0):1,(1,0):1,(0,1):0,(1,1):0}
    m,_=constrained(CERT/'wide_affine.json.gz'); r=R(m)
    # R is injective on all possible images of D2 at U20112.
    M=fixed(r.mat(200,14))
    assert [apply(M,x)for x in [2,8,32]]==[4,80,64]
    assert rank([4,80,64])==3
    assert not any(m.data.m[201,12,0][1])
    # D2^M on Jy has no 512 bit and is injective on the three possible image labels.
    assert [apply(m.j(200,14),x)for x in [2,8,32]]==[256,1024,4096]
    assert m.k(200,12)==[1,2,0,0] and m.j(201,12)==[4,8]
    out=dict(primary=extremes(67,36),mixed=extremes(67,39))
    assert out['mixed']['I12=0,d=0,r=1']['top']==28
    assert all(y['top']<=28 for name,y in out['mixed'].items() if 'd=1' in name or 'r=1' in name)
    assert out['primary']['I12=0,d=0,r=1']['top']==29
    (here/'wide_rank.json').write_text(json.dumps(out,indent=1)+'\n')
    for n,z in out['mixed'].items():print(n,'b <=',z['top'])
    return out
if __name__=='__main__':
    if 'rebuild' in sys.argv:rebuild()
    check()
