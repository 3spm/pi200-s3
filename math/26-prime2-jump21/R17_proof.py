"""Derive the six hidden R tests (adapted from hidden_R20_proof) by expanding signed mixed equations.
Pass the root of the archived mathematical inputs as the sole argument.
"""
import json,sys
from collections import defaultdict
from functools import cache
from pathlib import Path
from zipfile import ZipFile
if not __debug__:raise RuntimeError('Assertions required')
base=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(base/'bockstein_20261214'))
sys.argv=['','r16','-1','0','8','188','203','13','25']
import left_hidden as L
L.U.clear()  # treat the ordinary secondary entries as independent
def coord(q):
 if not q:return ()
 ((m,t,j,*op),(n,s,i))=q
 return m+1-n,n,s,i,j,op[0] if op else 0
targets=[]
s=17
for idx,test,terms in json.loads(Path(__file__).with_name('R17_rows.json').read_text()):
 src=[(200,s,i)for i in L.bits(idx)];dst=[(200,s+1,i)for i in L.bits(test)]
 assert not any(L.xor(L.c(q,p)for p in src)for q in L.Q[200,s])
 assert not any(p in src and d==1 for q in L.P[200,s+1]for p,a,d in L.PD[q])
 assert not any(L.xor(L.c(q,p)for q in dst)for p in L.P[200,s+1])
 assert not any(d==1 for q in L.Q[200,s+1] for p,b,d in L.QD[q])
 a={L.h(q,p)for p in src for q in dst}
 if test==32:a.add(0)
 for q,p,i in terms:
    a.symmetric_difference_update(L.mixed(tuple(q),tuple(p))[i])
 C=defaultdict(set)
 for u in a:
    i,j=divmod(u,L.envelope)
    assert u<L.HBASE
    if j in L.unknown:
        assert i<20000
        C[i].add(L.unknown[j][1])
    else:
        assert i<20000 and j<20000
        C[i or j].add(())
 targets.append((test,idx,C))
assert [(x,t) for t,x,C in targets]==[(4,t) for t in [1,2,12,20,32,68]]
assert [x for x in range(128) if all(((x&t).bit_count()%2)==(t==32) for t,_,_ in targets)]==[32,124]
take=set().union(*(v for _,_,x in targets for v in x.values()))
rows={}
with ZipFile(base/'batch_20261215/fiber/v17_data.zip')as z:
 data=z.read('higher_comparison_workspace/secondary_extension/u_v8_28.json')
i=len(data)
while i>0:
 j=data.rfind(b'\n',0,i);line=data[j+1:i].strip().rstrip(b',');i=j
 if len(line)<4:continue
 v=coord(json.loads(line[line.rfind(b'[['):-1]))
 if v in take:
    rows[v]=[coord(q) for q in json.loads(line)[:-1]]
    take.update(rows[v])
@cache
def nf(v):
 if v not in rows:return frozenset({v})
 return frozenset(L.xor(nf(b)for b in rows[v]))
print('ordinary rows',len(rows))
for test,idx,C in targets:
 rem=[L.xor(nf(v) for v in m)for m in C.values()]
 print(s,idx,'test',test,'coefficients',len(C),'residual',sum(bool(x)for x in rem),str([m for m in rem if m])[:200])
 assert not any(rem)
