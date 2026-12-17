"""Short XOR proofs for first hidden R from the same signed mixed rows.
Use python3 -B theory_agent/hidden_certificate.py make 6 to discover.
Use python3 -B theory_agent/hidden_certificate.py to replay saved subsets.
"""
from pathlib import Path
import sys,json
from collections import defaultdict
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
OUTPATH=HERE/'hidden_certificate.json'
make=len(sys.argv)>1 and sys.argv[1]=='make'
if make:
 width=int(sys.argv[2]) if len(sys.argv)>2 else 6
else:
 cert=json.loads(OUTPATH.read_text())
 width=cert['width']
sys.argv=['left_hidden.py','rawloop','-1','0',str(width),'196','203','16','27']
from left_hidden import *
from binary import dot
def add(row,piv,tag=None):
 row=set(row);dep=[]
 while row:
  k=max(row)
  if not k:raise ValueError('inconsistent')
  if k not in piv:
   if tag is None:return None
   piv[k]=(tuple(row),tag,tuple(dep));return
  row.symmetric_difference_update(piv[k][0]);dep.append(k)
 return dep
def certificate(piv,row):
 used=add(row,piv);out=[]
 if used is None:return None
 chosen=set(used)
 for k in sorted(piv):
  if k in chosen:
   _,tag,dep=piv[k]
   out.append(tag)
   chosen.symmetric_difference_update(dep)
 return sorted(out)
def build():
 piv={}
 for n in range(high,low-1,-1):
  for s in range(smin,smax+1):
   for q in Q[n,s]:
    for g in range(wid+1):
     for z in P[n+1-g,s-2]:
      for i,row in enumerate(mixed(q,z)):
       if row:add(row,piv,(q,z,i))
 rep('rank',len(piv))
 return piv
def check():
 refs=[(17,4,32,1),(24,1,4,0),(24,4,4,1),(26,2,4,1)]
 if make:
  piv=build();proofs={}
 else:proofs=cert['proofs']
 summary={}
 for s,x,test,b in refs:
  name=f'{s}/{x}/{test}'
  assert x.bit_count()==test.bit_count()==1
  src=(200,s,x.bit_length()-1)
  dst=(200,s+1,test.bit_length()-1)
  assert src in P[200,s] and dst in Q[200,s+1]
  assert not any(c(q,src)for q in Q[200,s])
  assert not any(c(dst,p)for p in P[200,s+1])
  row={h(dst,src)}
  if b:row.add(0)
  if make:
   proof=certificate(piv,row)
   if proof is None:
    print('missing',name)
    continue
   proofs[name]=proof
  tot=set()
  for q,z,i in proofs[name]:
   q,z=tuple(q),tuple(z)
   assert q in Q[q[:2]] and z in P[z[:2]]
   assert z[1]==q[1]-2 and 0<=q[0]+1-z[0]<=width
   tot.symmetric_difference_update(mixed(q,z)[i])
  assert tot==row,(name,len(tot),[str(name)for name in list(tot^row)[:12]])
  print('verified',name,b,'using',len(proofs[name]),'equations')
  summary[name]=b
 if make:
  if len(proofs)==len(refs):
   OUTPATH.write_text(json.dumps(dict(width=width,proofs=proofs))+'\n')
 else:assert len(summary)==4
 return summary
if __name__=='__main__':check()

