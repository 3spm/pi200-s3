"""Exact finite RP31 affinity and second-square witness replay."""
from pathlib import Path
import json,sys
D=Path(__file__).resolve().parent
assert __debug__
BUNDLE=json.loads((D/'rp31-middle-screen-inputs.json').read_text())
DATA=BUNDLE['matrices']
sys.argv=[sys.argv[0],'--w28','--corrections','--middle','--tight']
"""Necessary affine equations across nested complex skeleta and real pullback."""
import json,sys
from pathlib import Path
from collections import Counter
from itertools import combinations
D=Path(__file__).resolve().parent
load=lambda s:DATA[s]
names=('r31','c15','c12','c10','c9','c8')
M={k:load(s) for k,s in zip(names,('projective-rp31-d2.json',
 'projective-cp-lim30-w26.json',('projective-cp-lim24-w28.json' if '--w28' in sys.argv else 'projective-cp-lim24-w26.json'),
 'projective-cp-lim20-w26.json','projective-cp-lim18-w26.json',
 'cp8-width26-obstruction.json'),strict=True)}
const=1; V={}
def expr(k,eq):
    n=0
    for a in eq:
        if a is None:n^=1;continue
        t=k,tuple(map(tuple,a))
        n^=1<<V.setdefault(t,len(V)+1)
    return n
A={k:[[expr(k,c)for c in v]for v in M[k]['columns']]for k in names}
def app(xs,n):
    u=0
    for i,x in enumerate(xs):
        if n>>i&1:u^=x
    return u
def transpose(xs,n):
    return [sum(((y>>j)&1)<<i for i,y in enumerate(xs))for j in range(n)]
def rowmat(A,b):
    return [app(row,b) for row in A]
rows=[]
def natural(k,l,P,Q):
    assert len(P)==len(A[k]) and len(Q)==len(A[k][0])
    L=list(zip(*A[l],strict=True))
    Q=transpose(Q,len(A[l][0]))
    for i,w in enumerate(P):
        for v,x in zip(Q,L,strict=True):
            rows.append(app(A[k][i],v)^app(x,w))
G=load('projective-cp15-cp10-pullback.json')
assert G['11']['rp']==M['r31']['source'] and G['13']['rp']==M['r31']['target']
assert G['11']['cp']==M['c15']['source'] and G['13']['cp']==M['c15']['target']
natural('c15','r31',G['11']['map'],G['13']['map'])
for l,path,left in [('c10','projective-cp15-cp10-pullback.json','c15'),
                    ('c12','projective-cp15-cp12-pullback.json','c15'),
                    ('c9','projective-cp15-cp9-rp23.json','c15'),
                    ('c9','projective-cp10-pullback.json','c10'),
                    ('c8','projective-cp9-pullback.json','c9')]:
    if "--early" in sys.argv and l=="c12":continue
    H=load(path)
    for f,a in [('11','source'),('13','target')]:
        assert H[f]['cp']==M[left][a]
        assert (H[f].get('lower') or H[f]['cp8'])==M[l][a]
    natural(left,l,H['11']['restriction'],H['13']['restriction'])
# Exact new stunted comparison on the top-eight real corrections.
if '--corrections' in sys.argv:
    J=load('projective-rp31-stunted24-pullback.json')
    M['rhigh']=load('projective-rp-stunted24-lim31-w28.json')
    for f,label in [('11','source'),('13','target')]:
        assert J[f]['quot']==M['rhigh'][label] and J[f]['cp12']==M['r31'][label]
    A['rhigh']=[[expr('rhigh',x)for x in col]for col in M['rhigh']['columns']]
    natural('rhigh','r31',J['11']['map'],J['13']['map'])
    S=M['c15']['source']
    a,b=S.index([189,1,20]),S.index([191,1,22])
    rows.extend(x^y for x,y in zip(A['c15'][a],A['c15'][b],strict=True))
if '--middle' in sys.argv:
    J=load('projective-rp31-rp25-rp16-restriction.json')
    K=load('projective-rp25-stunted17-pullback.json')
    M['rmid']=load('rp25-stunted17-through20.json')
    M['r25']={}
    for f,label in [('11','source'),('13','target')]:
        assert J[f]['rp31']==M['r31'][label] and J[f]['rp25']==K[f]['cp12']
        assert K[f]['quot']==M['rmid'][label]
        M['r25'][label]=J[f]['rp25']
    A['rmid']=[[expr('rmid',x)for x in col]for col in M['rmid']['columns']]
    A['r25']=[[expr('r25',[((i,13),(j,11))]) for i in range(len(M['r25']['target']))]
       for j in range(len(M['r25']['source']))]
    natural('r31','r25',J['11']['first'],J['13']['first'])
    natural('rmid','r25',K['11']['map'],K['13']['map'])
# Actual CP9 second differentials as independently established.
for i,s in enumerate(M['c9']['source']):
    for j,t in enumerate(M['c9']['target']):
        rows.append(A['c9'][i][j]^(s==[171,1,2] and t==[184,16,16]))
# Earlier result: those two pure directions and their low target rows
# vanish on RP15. Only impose their restriction where an exact map
# has already been checked; this global system deliberately omits
# unverified row identifications.
def elim(eqs):
    E={}
    for r in eqs:
        while r>1:
            j=r.bit_length()-1
            if j in E:r^=E[j]
            else:E[j]=r;break
        else:
            if r:return None
    return E
E=elim(rows)
assert E is not None
def nf(E,v):
    for j in sorted(E,reverse=True):
        if (v>>j)&1:v^=E[j]
    return v
def witness(E,free=0):
    a=1|free
    for j,r in sorted(E.items()):
        assert not a>>j&1
        if (a&r).bit_count()%2:a^=1<<j
    return a
def eval_m(k,a):
    return [sum((((a&v).bit_count()%2)<<j)for j,v in enumerate(xs))for xs in A[k]]
def combine(k,v):
    s=0
    for x in v:s|=x
    return s
def survives(R):
    return any(((y>>8)^(y>>9))&1
        and not app(R,y) for y in range(1<<len(R)))
def sees(R):
    vv=transpose(R,len(A['r31'][0])); B={}
    for r in vv:
        while r:
            i=r.bit_length()-1
            if i in B:r^=B[i]
            else:B[i]=r;break
    r=(1<<8)|(1<<9)
    while r:
        i=r.bit_length()-1
        if i not in B:return False
        r^=B[i]
    return True
def verify(a):
    assert a&1 and all(not (a&r).bit_count()%2 for r in rows)
    R=eval_m('r31',a)
    assert survives(R)!=sees(R)
    return survives(R)

stem='projective-cp-lim24-w22-s15tight-f' if '--tight' in sys.argv else 'projective-cp-lim24-w26-s16-f'
C=load(stem+'11.json')
Q=load(stem+'13.json')
assert C['source']==M['c12']['source'] and C['target']==Q['source']==M['c12']['target']
P1=[[expr('c12s',x) for x in c] for c in C['columns']]
P2=[[expr('c12s',x) for x in c] for c in Q['columns']]
linear=rows+[r^s for x,y in zip(P1,A['c12'],strict=True)for r,s in zip(x,y,strict=True)]
E=elim(linear);assert E is not None
def bits(n):
    while n:
        j=n.bit_length()-1
        yield j
        n^=1<<j
def prod(a,b):
    p=set()
    for i in bits(a):
        for j in bits(b):
            o=(0,max(i,j)) if i==j else tuple(sorted((i,j)))
            p.symmetric_difference_update([o])
    return p
def quadratic(E):
    h=[]
    N1=[[nf(E,x)for x in c]for c in P1]
    N2=[[nf(E,x)for x in c]for c in P2]
    for i,s in enumerate(C['source']):
        for j,t in enumerate(Q['target']):
            p=set()
            for x,v in zip(N1[i],N2,strict=True):
                p^=prod(x,v[j])
            if p:h.append((p,s,t))
    return h
def reduce(H):
    E={}
    for p,s,t in H:
        p=set(p)
        while p:
            k=max(p,key=lambda m:(bool(m[0]),m))
            if k in E:p^=E[k]
            else:E[k]=p;break
    return E
rank_before=len(E)
for it in range(12):
    H=quadratic(E);F=reduce(H)
    assert (0,0) not in F,'inconsistent necessary equations'
    derived=[sum(1<<j for i,j in r) for k,r in F.items() if k[0]==0]
    update=elim(linear+derived)
    assert update is not None
    if len(update)==len(E):break
    linear.extend(derived)
    E=update
else:raise AssertionError('incomplete closure')
print('linear rank before and after square',rank_before,len(E),'square count',len(H),'linearized rank',len(F))
idx=M['c15']['source'].index([171,1,2])
for t in ([192,4,24],[192,8,24],[192,16,24]):
    j=M['c15']['target'].index(t)
    w=nf(E,A['c15'][idx][j])
    print(t,'fixed' if w<=1 else 'unfixed',w)
# Any exact joint witness can be independently checked without the solver.
def replay(a):
    assert a&1
    assert all(not (a&r).bit_count()%2 for r in linear)
    for i,s in enumerate(C['source']):
        for j,t in enumerate(Q['target']):
            assert not sum(((a&v).bit_count()&1)*((a&w[j]).bit_count()&1)
                           for v,w in zip(P1[i],P2,strict=True))%2
    return verify(a)


assert len(rows)==1671 and len(E)==820 and len(H)==0
for name,rec in BUNDLE['witnesses'].items():
    x=int(rec['assignment'],16)
    assert replay(x)==rec['passes']
    rows_real=eval_m('r31',x)
    if name=='pure-z-passes':
        assert rows_real[M['r31']['source'].index([171,1,2])]==0
        assert rec['passes']
    elif name=='one-row-block':
        col=M['r31']['target'].index([192,16,24])
        assert transpose(rows_real,len(M['r31']['target']))[col]==(1<<8)|(1<<9)
        assert not rec['passes']
    else:raise AssertionError(name)
    print('PASS:',name)
