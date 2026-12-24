"""Replay the local CP9 and RP19 obstruction; optional rebuild uses the pinned project checkout."""
from pathlib import Path
import json,sys
PUBLIC=Path(__file__).resolve().parent
REF=json.loads((PUBLIC/'cp9-width26-obstruction.json').read_text())

PROJECTION=r'''
import json,sys,os
from functools import cache,reduce
from operator import xor
from pathlib import Path
kind=sys.argv[1]
P=Path(os.environ.get("PROJECTIVE_WORK","/tmp/"+kind+"-full")); F=P/f'full{kind}.json'
n0={'rp31':200,'cp15':187}[kind]
def key(c):return None if c is None else tuple(tuple(r)for r in c)
offset={}
with F.open('rb') as f:
 f.readline()
 while True:
  p=f.tell();s=f.readline().rstrip()
  if s==b']':break
  assert s
  row=json.loads(s.rstrip(b','))
  assert key(row[-1]) not in offset
  offset[key(row[-1])]=p
f=F.open('rb')
@cache
def nf(x):
 if x not in offset:return frozenset([x])
 f.seek(offset[x]);L=json.loads(f.readline().rstrip().rstrip(b','))
 return reduce(xor,(nf(key(w))for w in L[:-1]),frozenset())
def labels(n,s):
 return [(a,1<<i,j)for m,t,k,a,i,j in (tuple(map(int,l.split()))for l in (P/f'full{kind}.ids').open())if (m,t)==(n,s)]
src=labels(n0,11);tgt=labels(n0-1,13)
print('equations',len(offset), 'src',src,'target',len(tgt),flush=True)
C=[]
for i,S in enumerate(src):
 row=[nf(((n0-1,13,j),(n0,11,i)))for j in range(len(tgt))]
 print(i,S,'possibly nonzero',sum(bool(v)for v in row),'provably nonzero',sum(v=={None}for v in row),flush=True)
 C.append(row)
E={}
for i,row in enumerate(C):
 for j,v in enumerate(row):
  for x in v:E[j,x]=E.get((j,x),0)^(1<<i)
Z=[]
for w in range(1<<len(src)):
 if not any((u&w).bit_count()&1 for u in E.values()):Z.append(w)
print('uniform kernel',Z)
print('desired coordinates:', [(w,[t for i,t in enumerate(src)if w>>i&1]) for w in Z],flush=True)
if len(sys.argv)>2:
 p=Path(sys.argv[2])
 p.write_text(json.dumps(dict(row_count=len(offset), source=src,target=tgt, columns=[[[y for y in sorted(z,key=str)] for z in row]for row in C],uniform_kernel=Z),separators=(',',':'))+'\n')
'''
REBUILD=r'''
"""Rebuild the complex-projective obstruction through the degree-185 cell."""
import os,re,sys,subprocess
from pathlib import Path
R=Path.cwd()
p=Path(__file__).resolve().parent
g=R/'bounds_20261220/proofs/degrees/four.py'
width=int(sys.argv[1]); assert 16<=width<=26
dest=Path('/tmp/cp-first9-'+str(width));dest.mkdir(exist_ok=True)
cpp=(g.parent.parent/'projective/ksec14.cpp').read_text()
assert 'M=14;load' in cpp and 'pool.size()<65' in cpp
cpp=cpp.replace('M=14;load',f'M={width};load').replace('pool.size()<65','pool.size()<1200')
os.chdir(dest)
ns={'__file__':str(g),'__debug__':True}
src=g.read_text().split('Z=1',1)[0]
src=src.replace('Algebra(18)',f'Algebra({width})')
src=re.sub(r'(?<=[<>=+])18(?=[+ :\n])',str(width),src)
assert 'Algebra('+str(width)+')' in src
exec(src,ns)
ns['Z']=2
ns['work']('fullcp15',range(2,19,2),tmax=193,cref=169,smax=14,low=153,smin=5)
Path('sec.cpp').write_text(cpp)
subprocess.run(['g++','-O3','-std=c++17','sec.cpp','-o','sec'],check=True)
subprocess.run(['./sec',str(g.parent.parent/'low/power28.alg'),'fullcp15.res','fullcp15.json'],check=True)
proj=PROJECTION
os.environ['PROJECTIVE_WORK']=str(dest)
sys.argv=[str(p/'projective-secondary-projection.py'),'cp15',str(dest/'projected.json')]
exec(proj,{'__name__':'__main__'})
'''
NATURALITY=r'''
"""Primary cochain restriction and pullback for CP8, CP7 and RP15."""
from pathlib import Path
from tempfile import TemporaryDirectory
import os
G=Path('bounds_20261220/proofs/degrees/four.py').resolve()
src=G.read_text().split('\nZ=1',1)[0]
src=src.replace(' gone={}\n'," raw0={x:{y:v for y,v in row.items() if y[1]==x[1]} for x,row in dx.items() if (x[1]-x[0],x[0]) in slots}\n gone={}\n")
src+='\n'
token=" print(tag,len(X),ind[cref+S,7],ind[cref+S-1,9],flush=True)"
assert src.count(token)==1
src=src.replace(token,token+"\n return raw0,gone,cyc,[x for x in X if (x[1]-x[0],x[0]) in slots]")

def build(name,step,maximum):
    slots={(169+maximum,11),(168+maximum,13)}
    a={'__file__':str(G),'slots':slots}
    exec(src,a);a['Z']=step
    with TemporaryDirectory() as q:
        old=Path.cwd();os.chdir(q)
        try:return a['work'](name,range(step,maximum+1,step),tmax=max(191,172+maximum),cref=169,smax=14,low=max(151,134+maximum),smin=5)
        finally:os.chdir(old)
def extract(pack,f):
    raw,gone,tag,gen=pack
    grid=[x for x in raw if x[0]==f]
    reps=[x for x in gen if x[0]==f]
    key={x:i for i,x in enumerate(reps)}
    cols=[]
    for x in grid:
        if x in key:cols.append(1<<key[x]);continue
        u=0
        for y,v in gone[x].items():
            if y[1]==x[1]:
                assert v==1 and y in key
                u^=1<<key[y]
        cols.append(u)
    return grid,reps,cols
def bx(a,v):
    x=0
    for j,y in enumerate(a):
        if v>>j&1:x^=y
    return x
def vec(rows,b):
    E={}
    for i,r in enumerate(rows):
        v=b>>i&1
        while r:
            p=r.bit_length()-1
            if p in E:r^=E[p][0];v^=E[p][1]
            else:E[p]=r,v;break
        else:assert not v
    w=0
    for p,(r,v) in sorted(E.items()):
        if (w&r).bit_count()%2!=v:w^=1<<p
    assert all((w&r).bit_count()%2==(b>>i&1) for i,r in enumerate(rows))
    return w
def rank(xs):
    E={}
    for r in xs:
        while r:
            p=r.bit_length()-1
            if p in E:r^=E[p]
            else:E[p]=r;break
    return len(E)
def labels(rep,tag):
    return [(tag[u][0],1<<tag[u][2],tag[u][3]) for u in rep]
def transpose(V,n):
    return [sum((x>>i&1)<<j for j,x in enumerate(V)) for i in range(n)]
def cochain(P,Q,f):
    # This is the cellular chain map P -> Q; map matching cells to
    # themselves and all absent cells to zero. Transpose at the end.
    A,X,a=extract(P,f);B,Y,b=extract(Q,f)
    dict_B={Q[2][y]:j for j,y in enumerate(B)}
    tags_Q={t for y,t in Q[2].items()}
    qraw={Q[2][y]:y for y in B}
    def scal(pack,x):return {pack[2][y] for y,v in pack[0][x].items() if v&1}
    for x in A:
        y=qraw.get(P[2][x])
        lhs=scal(P,x)&tags_Q
        rhs=scal(Q,y) if y is not None else set()
        assert lhs==rhs,(P[2][x],lhs,rhs)
    C=[b[dict_B[P[2][x]]] if P[2][x] in dict_B else 0 for x in A]
    Arows=transpose(a,len(X));R=sorted({y for x in A for y in P[0][x]})
    dist=[sum((P[0][x].get(y,0)&1)<<i for i,x in enumerate(A)) for y in R]
    cols=[bx(C,vec(Arows+dist,1<<i)) for i in range(len(X))]
    for row,ans in zip(transpose(C,len(Y)),transpose(cols,len(Y)),strict=True):
        z=row^bx(Arows,ans)
        assert rank(dist+[z])==rank(dist)
    return labels(X,P[2]),labels(Y,Q[2]),transpose(cols,len(Y))



from json import dumps
rp=build('RP19',1,19); cp=build('CP9',2,18); prior=build('CP8',2,16)

out={}
for f in (11,13):
    R,C,P=cochain(rp,cp,f)
    E,L,I=cochain(prior,cp,f)
    assert C==L
    print('f',f,'pullback rank',rank(P),'restriction rank',rank(I))
    out[f]={'rp':R,'cp':C,'map':P,'cp8':E,'restriction':I}
assert json.loads(dumps(out))==COMPARISON
'''

assert __debug__, 'Run with asserts enabled.'
COMPARISON=json.loads((PUBLIC/'cp9-rp19-comparison.json').read_text())
assert REF['row_count']==27400
assert REF['source']==COMPARISON['11']['cp']==[[187,1,18],[171,1,2]]
assert REF['target']==COMPARISON['13']['cp'] and len(REF['target'])==17
assert COMPARISON['11']['restriction']==[0,2]
for f in ('11','13'):
    data=COMPARISON[f]
    assert all(v >> len(data['rp'])==0 for v in data['map'])
    assert all(v >> len(data['cp8'])==0 for v in data['restriction'])
z=REF['source'].index([171,1,2])
w=1-z
p=REF['target'].index([184,16,16])
a=REF['target'].index([172,1,4])
b=REF['target'].index([172,2,4])
assert REF['columns'][z][p]==[None] and REF['columns'][w][p]==[]
assert [j for j,v in enumerate(REF['columns'][z]) if v]==[p,a,b]
assert [j for j,v in enumerate(REF['columns'][w]) if v]==[a,b]
assert all(REF['columns'][i][a]==REF['columns'][i][b] for i in (z,w))
T=COMPARISON['13']
assert T['restriction'][a]^T['restriction'][b]
assert T['restriction'][p]==1<<T['cp8'].index([184,16,16])
assert T['map'][p]==0
assert COMPARISON['11']['map'][z]==1<<COMPARISON['11']['rp'].index([171,1,2])
# In the already established CP8 formula the lower two rows cancel.
# Naturality then makes both lower sums zero for both columns on CP9:
# pullback is not needed here, only restriction from CP9 to CP8.
print('PASS: CP9 d2 sends pure bottom to the fixed nonzero detector and the other column to zero.')
print('PASS: the fixed detector restricts to the CP8 detector and vanishes on RP19.')
if '--rebuild' in sys.argv:
    argv=sys.argv[:]
    sys.argv=[argv[0],'26']
    cwd=Path.cwd()
    state={'__file__':argv[0], 'PROJECTION':PROJECTION}
    exec(REBUILD,state)
    assert json.loads((state['dest']/'projected.json').read_text())==REF
    state['os'].chdir(cwd)
    sys.argv=argv
    exec(NATURALITY,{'__file__':argv[0], 'COMPARISON':COMPARISON, 'json':json})
