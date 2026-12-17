"""A direct test of p694 from the actual Cnu and Csigma equations.
Run from this directory with python3 -B direct694.py [path/to/pi200.zip].
Requires the companion binary.py and no saved matrix caches.
"""
import hashlib,json,sys
from pathlib import Path
from collections import Counter,defaultdict
from zipfile import ZipFile
HERE=Path(__file__).resolve().parent
ZFILE=HERE/'direct694_inputs.zip'
O='work/sub60/operations/u_low27_hidden28.json'
def key(t):
    if not t:return ()
    (m,f,j),(n,s,i)=t
    assert f==s+2
    return m+1-n,n,s,i,j
sys.path.insert(0,str(HERE.parent))
from binary import bits,dot,Solver
P='numerical_upper_workspace/'
NU=P+'crossed_nu/high18/u_cnu'
SI=P+'delta/csigma20/u_csigma'
R=P+'delta/ceta18/u_merged.res'
CH='work/sub60/operations/d3_joint_solution.json'
def solve(z,path):
    piv={}
    with z.open(path)as f:
        for line in f:
            line=line.strip().rstrip(b',')
            if line in (b'[',b']',b''):continue
            a=set()
            for t in json.loads(line):a.symmetric_difference_update((key(t),))
            while a:
                u=max(a);assert u
                a.remove(u)
                if u not in piv:
                    piv[u]=tuple(a);break
                a.symmetric_difference_update(piv[u])
    for u in sorted(piv):
        a=set()
        for v in piv[u]:a.symmetric_difference_update(piv.get(v,(v,)))
        piv[u]=tuple(a)
    def test(n,s,i,q):
        a=set()
        for j in bits(q):
            u=(0,n,s,i,j)
            a.symmetric_difference_update(piv.get(u,(u,)))
        return a
    print(path,len(piv),'pivots')
    return test

def run(z):
    sums={line[66:]:line[:64]for line in z.read('SHA256SUMS').decode().splitlines()}
    for p in (NU+'18.json',SI+'20.json',O,NU+'.ids',SI+'.ids',R,CH):
        assert sums[p]==hashlib.sha256(z.read(p)).hexdigest()
    D=Counter();A=defaultdict(int);C=defaultdict(list);indices=[]
    with z.open(R)as f:
        assert list(map(int,next(f).split()))==[10,35,160,204,4704]
        for line in f:
            n,s,i,b,*r=map(int,line.split())
            assert i==D[n,s] and b*2==len(r)
            indices.append((n,s,i));D[n,s]+=1
            for u,v in zip(r[::2],r[1::2],strict=True):
                m,t,j=indices[u]
                assert t==s-1
                if n<=188 and 18<=t<=28:A[m,t,n-m+1,j,i]^=v
    for k,path in ((4,NU),(8,SI)):
        with z.open(path+'.ids')as f:
            for line in f:
                n,s,i,c,j=map(int,line.split())
                assert i==len(C[k,n,s])
                C[k,n,s].append((c,j-sum(D[m,s] for m in range(n-k*c))))
    def Q(n,s,d,a=1):
        return [sum(dot(A[n,s,d,j,i],a)<<i for i in range(D[n+d-1,s+1]))for j in range(D[n,s])]
    def cofiber(k,n,s):
        B=Q(n-k+1,s-1,k);H=Q(n-k,s,k)
        assert len(set(H)-{0})==sum(bool(v)for v in H)
        assert all(not v&(v-1)for v in H)
        raw=[1<<(i+c*D[n,s])for c,i in C[k,n,s]]
        assert [i for c,i in C[k,n,s]if c]==[i for i,v in enumerate(H)if not v]
        T=Solver(raw+B)
        assert len(T)==D[n,s]+H.count(0) and len(Solver(raw))==len(raw)
        assert len(raw)+len(Solver(B))==len(T)
        def proj(x):return T.coordinates(x)&((1<<len(raw))-1)
        return raw,proj
    def phi(n,s,d,a):
        N=n+d+3
        raw,proj=cofiber(4,N,s+1)
        return [proj(v^(w<<D[N,s+1])) for v,w in zip(Q(n,s,d+4,a),Q(n,s,d),strict=True)]
    u=solve(z,O)
    assert all(not u(175,19,0,1<<j)for j in range(D[174,21]))
    assert all(not u(175,20,i,44)for i in range(D[175,20]))
    del u
    # The unknown t in the Cnu family is killed by extension of eta across nu.
    assert phi(162,25,2,4)==[1042,512,1024,2048,4,0]
    assert phi(161,27,2,4)==[1,4,8,16,256]
    nu=solve(z,NU+'18.json')
    t=nu(167,26,9,32)
    assert t and () not in t
    raw,_=cofiber(4,186,21)
    assert raw==[1,2,8,16,32,64,256,512,1024,2048,4096]
    assert len(cofiber(4,185,23)[0])==6
    for i,x in enumerate(raw):
        a=nu(186,21,i,22)
        if dot(52,x>>D[186,21]):a.symmetric_difference_update(((),))
        assert not a or a==t
    print('Cnu test 22 pulls back to lower test 52 after killing t',t)
    del nu
    # Extension of sigma across nu on x and on its d3.
    assert Q(175,19,8)[0]==Q(175,19,12,17)[0]==0
    assert phi(174,22,8,17)==[1,20,36,2,0,2]
    assert sum(dot(22,y)<<i for i,y in enumerate(phi(174,22,8,17)))==44
    w,proj=cofiber(8,183,19)
    assert proj(1<<D[183,19])==8
    assert not any(dot(v,52)for v in Q(175,20,8))
    out,_=cofiber(8,182,21)
    assert sum(dot(v&((1<<D[182,21])-1),52)<<i for i,v in enumerate(out))==14
    si=solve(z,SI+'20.json')
    assert si(183,19,3,14)=={()}
    print('Csigma test 14 on source 8 is one.')
    R0=json.loads(z.read(CH))['rows']['175,19']
    assert R0['source_cycles']==[1,4] and R0['quotient_tests']==[1,4,8,18,32]
    assert int(R0['columns_hex'][0][1],16)^int(R0['columns_hex'][0][2],16)^int(R0['columns_hex'][0][4],16)==1<<694
    print('[44] d3 U(175,19)[1] = p694 = 1')
if __name__=='__main__':
    with ZipFile(sys.argv[1]if len(sys.argv)>1 else ZFILE)as z:run(z)
