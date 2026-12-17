"""Linear XOR proof extraction from archived triangular V and comparison data."""
from pathlib import Path
import json,hashlib,zipfile,sys
HERE=Path(__file__).resolve().parent
ARCH=Path.home()/'Downloads/Pi200-work-log.zip'
H='higher_comparison_workspace/'
U=H+'secondary_extension/u_v8_28.json'
M=H+'secondary_extension/m_v8_28.json'
C=H+'primary_extension/nu_degree8_normalized.txt'
PU='work/prime2/w27.res'
PM=H+'secondary_extension/m_v8.res'
def claims(name):
 if name==U:
  for d,w in [(0,5),(1,3)]:
   for j in range(w):yield (d,196,22,1,j,0),0
 if name==M:
  for d,n,w,j in [(1,192,2,0),(3,192,2,3),(0,193,5,0),(2,193,5,3),(0,195,4,3)]:
   for i in range(w):yield (d,n,22,i,j,int(d==3)),int(n==192 and i==0)
 if name==C:
  for d,w in [(0,5),(1,1),(3,6)]:
   for j in range(w):
    if d==3 and j in [1,2,4,5]:continue
    yield (d,196,22,1,j,int(d==3)),int(d==3 and j==3)
  for d,n,w,j in [(3,195,2,3),(2,196,3,3),(0,198,6,3),(1,195,2,0),(0,196,3,0)]:
   for i in range(w):yield (d,n,25,i,j,int(d==3)),int(d==3 and i==0)
 if name==U:
  for d,w in [(0,2),(1,1),(3,1)]:
   for j in range(w):yield (d,190,21,0,j,int(d==3)),0
 if name==M:
  for d,n,w in [(3,186,2),(2,187,3),(0,189,6)]:
   for i in range(w):yield (d,n,21,i,0,int(d==3)),0
  yield ((3,186,21,2,0,1),(3,186,21,3,0,1)),0
 if name==C:
  for d,w in [(0,7),(1,4),(3,1)]:
   for j in range(w):yield (d,190,21,0,j,int(d==3)),int(d==3)
  for d,n,w in [(3,189,2),(2,190,3),(0,192,4)]:
   for i in range(w):yield (d,n,24,i,0,int(d==3)),int(d==3 and i==0)
def vk(x):
 if x is None:return ()
 (m,t,j,a),(n,s,i)=x
 assert t==s+2
 return (m+1-n,n,s,i,j,a)
def ck(row):
 v,m,s,d,a,j,i,*tail=row
 return d,m-d,s,i,j,a
def getrows(z,p,limit):
 with z.open(p)as f:
  for k,line in enumerate(f):
   if p==C:
    row=tuple(map(int,line.split()));key=ck(row)
    if key[0]>limit:break
    yield k,key,row
   elif len(line)>2:
    row=json.loads(line.rstrip().rstrip(b','));key=vk(row[-1])
    if key[0]>limit:break
    yield k,key,row
def extract(z,p):
 want=dict(claims(p));idkey={};index={};data={}
 for k,key,row in getrows(z,p,3):
  if p==C:
   v=row[0];idkey[v]=key
   co=row[7:]
   if co:assert co[-1]==v
   rem=tuple(idkey[t]if t else ()for t in co[:-1]) if co else None
  else:
   rem=tuple(map(vk,row[:-1]))
  if rem is not None:
   assert key not in index
   index[key]=k;data[key]=rem
 used=set();parts=[]
 for a,t in want.items():
  todo=({a}if isinstance(a[0],int)else set(a));refs=[];done=set()
  while True:
   poss=[b for b in todo if b in index]
   if not poss:break
   b=max(poss,key=index.get);assert b not in done
   todo.remove(b);done.add(b);refs.append(index[b])
   for y in data[b]:todo.symmetric_difference_update((y,))
  if p==C and a==(0,190,21,0,4,0):assert todo=={(0,175,18,0,3,0)}
  else:assert todo==({()}if t else set()),(a,t,todo)
  used.update(refs);parts.append([a,t,sorted(refs)])
 snap={k:row for k,key,row in getrows(z,p,3)if k in used}
 print(p,len(data),len(used),max(len(x[-1])for x in parts),flush=True)
 return dict(proofs=parts,lines=snap)
if __name__=='__main__':
 with zipfile.ZipFile(ARCH)as z:
  for p in (C,U,M):
   T=extract(z,p)
   (HERE/('proof196.'+{C:'c',M:'m',U:'u'}[p]+'.json')).write_text(json.dumps(T,separators=(',',':'))+'\n')
