"""Independent finite elimination and sparse XOR witnesses for the two test complexes."""
from pathlib import Path
from functools import cache
from collections import defaultdict
import json,sys,hashlib
if not __debug__:raise RuntimeError("Run with assertions.")
here=Path(__file__).resolve().parent
project=here.parents[2]
sys.path[:0]=[str(project/'work/secondary'),str(here.parents[1]/'bockstein')]
from milnor import Algebra,add,bits,parse
from cone_d2 import pull
A=Algebra(28)
source=here.parent/'core/band.res'
DX={};up=defaultdict(dict);cells=defaultdict(list)
with source.open() as file:
    assert list(map(int,next(file).split()))[:4]==[1,20,37,76]
    gen=[]
    for row in file:
        n,s,i,k,*rest=map(int,row.split())
        x=n,s,i
        assert len(rest)==2*k and i==len(cells[n,s])
        DX[x]={gen[j]:m for j,m in zip(rest[::2],rest[1::2])}
        for z,a in DX[x].items():
            assert s==z[1]+1 and n>=z[0]
            up[z][x]=a
        gen.append(x); cells[n,s].append(x)
def dim(n,s):return len(cells[n,s])
def degree(x,z):return x[0]-z[0]+1
unit=1
var={}
for d in range(A.M-1):
    for x in gen:
        for z in cells[x[0]+1-d,x[1]-2]:
            var[x,z]=unit
            unit+=len(A.base[d])
def bit(x,z,j):return 1<<(var[x,z]+j)
@cache
def pair(x,z):
    paths=[]
    for p,v in DX[x].items():
        if z not in DX[p]:continue
        for a in A.vec(v,degree(x,p)):
            for b in A.vec(DX[p][z],degree(p,z)): paths.append((a,b))
    return A.secprod(paths,degree(x,z)+1)
def equations():
    for D in range(1,A.M):
        for x in gen:
            if x[0]>=76:continue
            for z in cells[x[0]+2-D,x[1]-3]:
                if z[0]<=37:continue
                row=[0]*len(A.base[D]);rhs=0
                for p,v in DX[x].items():
                    e=degree(p,z)
                    if e<0:continue
                    for a in A.vec(v,D-e):
                        rhs^=A.obstruction(a,pair(p,z))
                        for j,b in enumerate(A.base[e]):
                            for h in bits(A.mul(a,b)):row[h]^=bit(p,z,j)
                for p,v in up[z].items():
                    e=degree(x,p)
                    if e<0:continue
                    for a in A.vec(v,D-e):
                        for j,b in enumerate(A.base[e]):
                            for h in bits(A.mul(b,a)):row[h]^=bit(x,p,j)
                for h,c in enumerate(row):
                    r=c^((rhs>>h)&1)
                    if r: yield (x,z,h),r
def resolve(q,piv):
    path=set()
    while q:
        b=q.bit_length()-1
        if b not in piv:break
        r,t=piv[b]
        q^=r;path.symmetric_difference_update(t)
    return q,path
# Dual Steenrod functionals on the top cell of each complex.
mu=A.code(parse([0,1]))
tau=A.code(parse([12]))^A.code(parse([0,4]))
def test_coaction(d,mask,inner,outer):
    for a in range(1,d):
        for m in A.base[d-a]:
            assert (mask&A.mul(a,m)).bit_count()%2==int(a==outer and m==inner)
test_coaction(3,mu,1,2);test_coaction(12,tau,8,4)
assert (mu,tau)==(2,17)
s=(62,12,1);c=(63,12,0);z=(62,13,0)
out=(64,14,0);left=(73,14,0);right=(73,14,1)
assert [dim(n,12)for n in [62,63,70]]==[2,1,0]
assert [dim(n,13)for n in [62,63,70]]==[1,0,1]
assert [dim(n,14)for n in [64,73]]==[1,2]
def evaluate(x,y,m):
    return (DX[x].get(y,0)&m).bit_count()%2
for x in (out,left,right):
    assert not set(DX[x]) & set(up[s])
assert not set(DX[out]) & set(up[c])
assert all(not evaluate(t,s,m)for n,m in [(62,1),(64,mu),(69,1),(73,tau)] for t in cells[n,13])
assert all(not evaluate(t,c,1)for t in cells[64,13])
assert [evaluate(out,z,mu),evaluate(left,z,tau),evaluate(right,z,tau)]==[1,1,0]
assert not any(evaluate(t,(70,13,0),1)for t in [left,right])
goals={
    'V_64_top_Moore':bit(out,c,0),
    'V_73_first_plus_V_64_bottom':bit(left,s,0)^bit(left,s,4)^bit(out,s,1),
    'V_73_second':bit(right,s,0)^bit(right,s,4)}
piv={};index=[];rows=[]
for key,r in equations():
    i=len(rows);rows.append(r);index.append(key)
    val,proof=resolve(r,piv)
    if val:
        assert val!=1,'inconsistent'
        proof.add(i);piv[val.bit_length()-1]=val,proof
witness={}
for name,g in goals.items():
    rem,t=resolve(g,piv)
    assert rem==0,(name,rem.bit_count())
    assert add(rows[i] for i in t)==g
    witness[name]=[index[i] for i in sorted(t)]

# The Moore quotient in bidegree (60,13) and stable sphere rows for the test.
def terms(db,tag,n,s,table="ss",cols="id,base,diff,level"):
    return list(db.execute(f"select {cols} from {tag}_AdamsE2_{table} where t-s=? and s=? order by id",(n,s)))
db=pull('S0_AdamsSS_t261.db')
ss=lambda n,s:terms(db,'S0',n,s)
def sols(n):return [(s,i,b,l)for s in range(50)for i,b,d,l in ss(n,s)if l>=9000 and d is None]
assert all(s<7 for s,*_ in sols(37))
assert min(s for s,*_ in sols(38))==4
assert terms(db,'S0',38,4,'basis','mon')==[('35,1',),('0,2,3,1,18,1',)]
assert terms(db,'S0',20,4,'basis','mon')==[('13,1',)]
for rel in ('3,1,13,1','13,1,35,1'):
    assert db.execute("select 1 from S0_AdamsE2_relations where rel=?",(rel,)).fetchone()==(1,)
assert [s for s,*_ in sols(58)]==[8,30]
assert ss(59,13)==[(542,'0',None,9000)] and ss(59,14)==[]
assert not any(l>=9000 and d is None for s in range(12)for i,b,d,l in ss(60,s))
db=pull('C2_AdamsSS_t200.db')
assert terms(db,'C2',60,13)==[(472,'0',None,9000)]

qids=[(int(l[2]),int(l[3])) for r in (project/'work/baer/q110.ids').read_text().splitlines() if (l:=r.split())[:2]==['60','13']]
assert qids==[(0,1)]

def cmp(n,f):
    out=[]
    for line in (here.parent/'core'/'cmp76.txt').read_text().splitlines():
        i,m,s,a,b,*v=map(int,line.split())
        if (m,s)==(n,f):
            assert v in ([i],[0,i])
            out.append((a,b,len(v)-1))
    return out
assert cmp(64,14)==[(0,0,1)]
assert dim(73,15)==0
p=here/'xor_rows.json'
data={'band_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'row_indices':witness}
if '--write' in sys.argv:
    p.write_text(json.dumps(data,separators=(',',':'))+'\n')
frozen=json.loads(p.read_text())
assert frozen['band_sha256']==data['band_sha256']
lookup={(tuple(a),tuple(b),j):r for (a,b,j),r in zip(index,rows)}
for name,g in goals.items():
    cert=frozen['row_indices'][name]
    assert add(lookup[tuple(a),tuple(b),j]for a,b,j in cert)==g
print(json.dumps(dict(equations=len(rows),rank=len(piv),variables=unit-1,proof_lengths={k:len(v)for k,v in witness.items()},
                      Moore_and_sigma_functionals=[mu,tau],common_choice_columns=[1,1,0],
                      q_64_14=1,Moore_pinch_60_13=1,sphere_59_13=542,
                      conclusions=['symbol_73=(symbol_64,0)','symbol_64=0','vN in F16']),indent=1))
