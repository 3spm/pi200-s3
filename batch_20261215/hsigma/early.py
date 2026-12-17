"""Short early Moore h4 tests. Pure Python 3.11+."""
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
A=Algebra(18)
def degree(x,z):return x[0]+1-z[0]
def term(x,z,h):
    assert x[1]==z[1]+2 and 0<=degree(x,z)<18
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
    assert x[1]==z[1]+3 and 1<=d<=17 and 0<=h<len(A.base[d])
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
sys.path.insert(0,str(B))
from binary import Solver,kernel
from d3flags import chart_value
def cobar(x):
    for i,z in enumerate(x):
        for (a,b),c in A._dual[z].items():
            if a and b and c&1:yield x[:i]+(a,b)+x[i+1:]
def stable():
    # Direct mod-two cobar checks in the sphere in internal degrees 16 and 17.
    for x in [(8,8),(1,8,8)]:
        assert not list(cobar(x))
        Y=[(z,)for z in A.base[16]] if len(x)==2 else [(a,b)for d in range(1,17)for a in A.base[d]for b in A.base[17-d]]
        loc={}
        v=[add(1<<loc.setdefault(t,len(loc))for t in cobar(y))for y in Y]
        assert not Solver(v).contains(1<<loc.setdefault(x,len(loc)))
    # No positive decomposable maps to a primitive in either attachment.
    for d in (15,16):
        cols=[A.mul(a,b)for q in range(1,d)for a in A.base[q]for b in A.base[d-q]]
        assert len(A.base[d])-len(Solver(cols))==int(d==16)
    coproduct(16,1,set())
def witnesses():
    goals={}
    def put(k,n,f,x,m,i):
        goals[k]={term((m,f+2,i),(n,f,j),0)for j in bits(x)}
    for n,f,j,m in [(186,11,0,185),(186,11,0,186),(185,12,1,184),(185,12,1,185)]+[(186,12,j,185)for j in range(4)]+[(201,13,j,200)for j in range(6)]+[(200,14,j,199)for j in range(7)]:
        for i in range(len(cells[m,f+2])):
            if n==200 and i not in (2,3,4):continue
            put(f'v_{n}_{f}_{j}_{m}_{i}',n,f,1<<j,m,i)
    for j in range(len(cells[201,14])):
        put(f'v201_14_{j}',201,14,1<<j,200,1)
        put(f'top_{j}_3',201,14,1<<j,200,3)
    assert kernel(op(200,14,1))==[2,5,8,16,32,65]
    for x in kernel(op(200,14,1)):
        for i in (1,3):put(f'bottom_{x}_{i}',200,14,x,200,i)
    data=json.loads(gzip.decompress((HERE/'early.json.gz').read_bytes()))
    assert data['goals'].keys()==goals.keys()
    for name,goal in goals.items():
        for q in data['goals'][name]:
            n,f,i,m,t,j,h=data['keys'][q]
            goal.symmetric_difference_update(equation((n,f,i),(m,t,j),h))
        assert not goal,name
    return len(data['keys']),len(goals)
def run():
    stable()
    count,tests=witnesses()
    assert op(186,11,1)==[0,0] and op(185,12,1)==[0]*5
    assert op(185,15,1)==[0]*5 and op(200,15,1)==[0]*9
    assert op(186,11,16)==[2,0]
    assert op(185,12,16)==[24,38,20,4,0]
    assert op(186,12,16)==[2,36,0,8]
    assert op(185,15,16)==[0,0,12,4,0]
    assert op(185,14,16)==[0,16,0,108,305]
    assert op(184,15,16)==[0,0,0,256,322]
    assert kernel(op(184,15,1))==[1,2,4,8]
    C=json.loads((W/'sub60/operations/d3_joint_solution.json').read_text())['rows']
    def check(n,f,x,expected):
        c=C[f'{n},{f}']
        assert {i:chart_value(c,x,i)for i in c['quotient_tests']}=={i:(1<<expected[i]if i in expected else 0)for i in c['quotient_tests']}
        assert set(expected)<=set(c['quotient_tests'])
    check(186,11,1,{2:1239,4:1240})
    check(186,12,1,{1:1241,2:1242,4:1243,8:1244})
    check(186,12,8,{4:1248,8:1249})
    check(201,12,2,{2:2382,4:2383,8:2384,16:2385,32:2386,64:2387,256:2388})
    check(201,13,2,{2:2391,8:2392})
    check(201,13,8,{2:2393,8:2394})
    assert C['186,11']['target_B2_upper']==[]
    assert C['186,12']['target_B2_upper']==[16]
    assert all(chart_value(C['200,13'],38,b)==1<<p for b,p in [(4,2306),(8,2307),(16,2308)])
    for file,rows in [('r_join',[(344,[1239]),(345,[1240]),(336,[1248]),(602,[2196,2306]),(733,[2390,2392])]),
                      ('fiber_wide',[(176,[1243,1244])]),('right_extension',[(10,[1244])])]:
        v=json.loads((B/'swarm'/f'{file}.json').read_text())['xor']
        for i,cols in rows:assert int(v[i],16)==sum(1<<p for p in cols)
    print(json.dumps({'secondary_equations':count,'tests':tests,
       'd3_U201_12_on_2':0,'d3_U201_13_on_2_and_8':0,
       'zero_parameters':[2196,2306,2307,2308,*range(2382,2389),*range(2390,2395)]},indent=2))
if __name__=='__main__':run()
