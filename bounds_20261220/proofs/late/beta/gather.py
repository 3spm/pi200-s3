"""Copy only the differential entries reaching the dual certificates."""
from pathlib import Path
from collections import defaultdict
import json, struct
def rows(p):
 t={}
 with open(p,'rb') as f:
  while (h:=f.read(16)):
   i,d,j,k=struct.unpack('4i',h)
   terms=struct.unpack(f'{k}Q',f.read(8*k))
   assert (i,j) not in t
   t[i,j]=(d,terms)
 return t
R=rows('r.res');S=rows('../rel/b.res2')
def probes(p):
 out={}
 with open(p,'rb') as f:
  while (h:=f.read(16)):
   i,d,j,k=struct.unpack('4i',h)
   terms=struct.unpack(f'{k}Q',f.read(8*k))
   if d==209 and i in (5,6):out[i,j]=(d,terms)
 return out
X=probes('../rel/probes.bin')|probes('../rel/extra.bin')
mask=(1<<50)-1
result=[]
for top in (4,5):
 groups=defaultdict(list)
 for line in open(f'w{top}.txt'):
  i,z,g,d,w,v=map(int,line.split())
  groups[i,z,g,d].append((w,v))
 syms=sorted(j for (s,j) in X if s==top+1)
 targ=sorted(j for (s,j),(t,_) in R.items() if s==top and t==209)
 assert syms==list(range(len(syms)))
 data=[]
 for (i,z,g,d),coeff in groups.items():
  tr,dr=R[i,z];ts=S[i,g][0]
  assert tr-ts==d and ts-i-5>=105 and tr-i-7<=198
  assert (i==top and tr==209) or (i<top and tr<=202)
  rm=defaultdict(list);sm=[];special=[]
  for a in dr:
   h=a>>50
   if R[i-1,h][0]>=ts:rm[h].append(a&mask)
  left=[[h,R[i-1,h][0],q] for h,q in rm.items()]
  for (s,h),(u,dx) in S.items():
   if s!=i+1 or u<=ts or u>tr:continue
   q=[a&mask for a in dx if a>>50==g]
   if q:sm.append([h,u,q])
  if i==top:
   for j in syms:
    dx=X[i+1,j][1]
    q=[a&mask for a in dx if a>>50==g]
    if q:special.append([targ.index(z)*len(syms)+j,q])
  data.append([i,z,g,tr,ts,coeff,left,sm,special])
 result.append([top,len(targ),len(syms),data])
Path('certificate.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
