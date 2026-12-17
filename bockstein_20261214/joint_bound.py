"""Check two filtered R squares and the mixed bound from filtration 12.
The geometric and numerical inputs are explained in joint_bound.md.
"""
import hashlib,json
from family import chart_rows,constrained,promoted
from inputs import BASE,ROOT,CERT
from binary import Solver,compose,rank,dot,bits
from moore import symbols,evaluate
from r_join import R
from d3flags import chart_value
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def grant():
    m,_=constrained(CERT/'wide_affine.json.gz')
    U=chart_rows()
    links=json.loads((BASE/'nonlinear_agent/linked.json').read_text())
    xors=links['with_direct694']
    assert all(xors[k]for k in ('201,21.1.4','200,23.1.4','201,23.1.1','200,24.1.16'))
    assert (BASE/'left/rawloop.txt').read_bytes()==(BASE/'left/r16.txt').read_bytes()
    assert (BASE/'theory_agent/rw32_raw.txt').read_bytes()==(BASE/'theory_agent/rw32.txt').read_bytes()
    r=R(m,'rawloop')
    x=R(m,'../theory_agent/rw32_raw')
    def fixed(cols):
        assert not symbols(cols)
        return evaluate(cols,1)
    assert fixed(x.mat(201,12))==[3,0]
    assert fixed(r.mat(201,21))==[1,0]
    assert fixed(r.mat(200,24))==[0,17,0,8,8,0]
    assert fixed(r.mat(201,24))==[1,24,0,0]
    assert fixed(r.mat(200,27))==[0,16,16,0,0,0,0]
    # No specialization of variable entries in the two Moore-source spaces.
    p=m.at(1)
    K={}
    for n,s in [(201,21),(200,24)]:
        for o in [m.differential(n,s),m.differential(n+1,s-2),m.data.m[n,s,0],m.data.m[n+1,s-2,0]]:
            assert not symbols(o)
        K[n,s]=compose(p.u(n,s).reps,p.k(n,s))+p.u(n,s).boundaries
    assert Solver(K[201,21]).contains(1)
    assert not any(dot(28,z)for z in K[200,24])
    def coefficient(n,s,v,w):
        c=U[f'{n},{s}']
        assert c['source_cycles_exact'] and c['target_B2_is_exact']
        assert all(not dot(w,z)for z in c['target_B2_upper'])
        z=chart_value(c,v,w);assert z is not None
        return z
    # k is bottom-cell restriction. It commutes with d3.
    a=promoted()[0]
    for j in (923,950,2458,2364):a.add((1<<j)^1)
    a.add(coefficient(201,21,1,28))
    assert a.reduce(coefficient(201,21,1,4))==1
    squares=[]
    for s,t,w,bit in [(21,8,24,2343),(24,16,6,2472)]:
        assert sum(dot(z,t)<<i for i,z in enumerate(r.get(200,s+3)))==w
        left=coefficient(200,s,1,t)
        right=coefficient(201,s,1,w)
        a.add(left^right)
        assert a.reduce(left)==a.reduce(right)==1 and a.reduce(1<<bit)==1
        squares.append(dict(source=[201,s],input=1,test=t,pullback=w,identity=list(bits(left^right)),forced=bit))
    # The odd Q2 line is inherited. Check its independence in each branch.
    q2=json.loads((ROOT/'work/continuation/products/q2_location_result.json').read_text())
    assert q2['joint_hopf_kernel']==[0,4,8,12]
    assert U['201,24']['target_B2_upper']==[32,8]
    assert all(not a.reduce(coefficient(201,24,v,4))for v in (4,8,12))
    assert a.reduce(coefficient(201,24,1,4))==1
    for pair in [(0,1),(1,0),(1,1)]:
        for odd in (0,1): assert rank([pair[0],pair[1],odd|4])==2
    # The new R20112 image is at the first possible filtration.
    assert m.data.dim[200,12]==m.data.dim[201,12]==2
    assert m.data.dim[201,10]==m.data.dim[201,11]==0
    assert m.data.dim[200,11]==1 and m.data.m[200,11,0][0][4]==1
    assert not any(m.data.h[200,12])
    return squares,K

def envelope(L0,G0,k):
    feasible={}
    for I in range(L0+1):
        for O in range(L0-I+1):
            L=L0-I-O
            r=int(I==0) # minimum guaranteed independent image
            lower_G=G0-I-2*O+r
            lower_a=max(1,k-I)
            for b in range((L-lower_a)//2+1):
                a=L-2*b;G=a+b
                if G>64 or G<lower_G:continue
                assert 3*b==2*L-G-a<=2*L0-G0-k-r
                assert a+3*b==2*L-G<=2*L0-G0-I-r<=2*L0-G0-1
                feasible.setdefault((a,b),(I,O))
    maxima=[max(v)for v in zip(*[(a+2*b,a+b,a,b,a+3*b)for a,b in feasible])]
    assert maxima==[67,64,64,29,94]
    pairs=[(a,b)for a in range(1,65) for b in range(30)if a+2*b<=67 and a+b<=64]
    cut=[(a,b)for a,b in pairs if a+3*b>94]
    assert cut==[(8,29),(9,29),(11,28)]
    caps={s:max(b for a,b in feasible if a+2*b==s)for s in (65,66,67)}
    assert caps=={65:29,66:28,67:27}
    return dict(order=['a+2b','a+b','a','b','a+3b'],upper=maxima,excluded_by_joint_bound=cut,
                b_caps_by_length=caps,max_length_at_b29=max(a+2*b for a,b in feasible if b==29))

def run():
    if not __debug__:raise RuntimeError('Assertions required')
    squares,K=grant()
    ledger=json.loads((BASE/'theory_agent/transport.json').read_text())['mixed']
    args=[ledger[k]for k in ('L0','G0','k')]
    assert args==[67,39,6]
    obj=envelope(*args)
    obj['scope']='Upper bounds subject to the hypotheses of joint_bound.md. Enumeration is a relaxation.'
    obj['squares']=squares;obj['K']={str(k):v for k,v in K.items()}
    obj['hashes']={p:digest(BASE/p)for p in ['left/rawloop.txt','theory_agent/rw32_raw.txt','certificates/raw_R_reduction.json.gz','theory_agent/transport.json']}
    (CERT/'joint_bound.json').write_text(json.dumps(obj,indent=2)+'\n')
    print(obj['order'],obj['upper'],obj['excluded_by_joint_bound'])
    return obj
if __name__=='__main__':run()
