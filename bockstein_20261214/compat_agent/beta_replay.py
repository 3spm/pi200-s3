"""Verify every exported stable Moore β relation by independent high-pivot elimination."""
from collections import defaultdict
from functools import cache
from pathlib import Path
from zipfile import ZipFile
import json, argparse, gzip, hashlib
root=Path(__file__).resolve().parent
chart='work/sub60/moore_d3/solution_joint.json'
bundle=root/'beta_inputs.json.gz'
def digest(b):return hashlib.sha256(b).hexdigest()
def rebuild(master,lin):
 with ZipFile(master)as z:
  assert digest(z.read('work/lower/m200.res'))==digest((lin/'m200.res').read_bytes())
  files={p:(lin/p).read_bytes()for p in ['lin38.ids','lin38.res','m200.ids']}
  files[chart]=z.read(chart)
  hashes={p:digest(x)for p,x in files.items()}
  blobs={p:x.decode()for p,x in files.items()}
 data=gzip.compress(json.dumps(blobs,separators=(',',':')).encode(),mtime=0)
 bundle.write_bytes(data)
 hashes[bundle.name]=digest(data)
 (root/'beta_inputs.sha256').write_text(''.join(f'{sha}  {name}\n'for name,sha in hashes.items()))
def bits(y):
 while y:
  j=y.bit_length()-1;yield j;y^=1<<j
def combine(L,v):
 out=0
 for i in bits(v):out^=L[i]
 return out
def dot(a,b):return (a&b).bit_count()%2
def solve(cols,rhs):
 basis={}
 for i,col in enumerate(cols):
  k=1<<i
  while col:
   j=col.bit_length()-1
   if j not in basis:basis[j]=(col,k);break
   v,t=basis[j];col^=v;k^=t
  assert col,'columns must be independent'
 k=0
 while rhs:
  j=rhs.bit_length()-1;v,t=basis[j]
  k^=t;rhs^=v
 return k
def replay():
 hashes={k:v for v,k in (line.split('  ')for line in (root/'beta_inputs.sha256').read_text().splitlines())}
 data=bundle.read_bytes();assert digest(data)==hashes[bundle.name]
 blobs=json.loads(gzip.decompress(data))
 for k,v in blobs.items():assert digest(v.encode())==hashes[k]
 ch=json.loads(blobs.pop(chart))['rows']
 m=defaultdict(list);sphere=defaultdict(list);H=defaultdict(list);G=[]
 for row in blobs['m200.ids'].splitlines():
  n,f,j,c,i=map(int,row.split());assert j==len(m[n,f]);m[n,f].append((c,i))
 for row,label in zip(blobs['lin38.res'].splitlines()[1:],blobs['lin38.ids'].splitlines(),strict=True):
  n,f,j,k,*tail=map(int,row.split());a,b,i,c,z=map(int,label.split())
  assert (n,f,j,0)==(a,b,i,c)and len(tail)==2*k and len(sphere[n,f])==j
  sphere[n,f].append(z);H[n,f].append(0);G.append((n,f,j))
  for r,u in zip(tail[::2],tail[1::2],strict=True):
   d,g,t=G[r]
   if n==d:
    assert g==f-1 and u==1
    H[d,g][t]^=1<<j
 @cache
 def operation(n,f):
  s=n-1;ids=sphere[s,f];assert s<=198 and f<38
  top=[(k,ids.index(x))for k,(c,x)in enumerate(m[n,f])if c]
  bot=[(k,ids.index(x))for k,(c,x)in enumerate(m[s,f])if not c]
  # Coordinate projection really is quotient by im h0 in these bases.
  # The discarded bottom labels span precisely this image.
  R={}
  for v in H[s,f-1]:
   assert not any(v>>l&1 for _,l in bot)
   while v:
    l=v.bit_length()-1
    if l in R:v^=R[l]
    else:R[l]=v;break
  assert len(R)+len(bot)==len(ids)
  # Recover every coordinate of the pinch by solving h0(z)=0
  # together with its prescribed values on the surviving top labels.
  cols=[(v<<len(top))|sum((j==l)<<k for k,(_,l)in enumerate(top))for j,v in enumerate(H[s,f])]
  cols0=[0]*len(m[n,f])
  for i,(k,T)in enumerate(top):
   z=solve(cols,1<<i);assert combine(H[s,f],z)==0
   cols0[k]=sum(((z>>l)&1)<<r for r,l in bot)
  return cols0
 def d3(n,f,x,test):
  r=ch[f'{n},{f}'];a=solve(r['source_cycles'],x)
  b=solve(r['quotient_tests'],test)
  assert all(not dot(test,t)for t in r['target_B2_upper'])
  z=0
  for i in bits(a):
   for j in bits(b):z^=int(r['columns_hex'][i][j],16)
  return z
 rows=json.loads((root.parent/'swarm'/'beta.json').read_text())
 for (n,f,x,y,e,g),r in zip(rows['provenance'],rows['xor'],strict=True):
  assert y==combine(operation(n,f),x)
  assert g==sum(dot(e,v)<<j for j,v in enumerate(operation(n-1,f+3)))
  assert int(r,16)==d3(n,f,x,g)^d3(n-1,f,y,e)
 assert len(rows['xor'])==559
 assert rows['provenance'][72]==[175,17,2,5,2,4]
 assert operation(175,17)==[0,5,2,0,8,0] and operation(174,20)==[0,0,2,4,0]
 assert d3(175,17,2,4)==1<<3607 and d3(174,17,5,2)==1
 print('PASS all 559 stable Moore target β comparisons.')
 print('Row 72 gives [4]d3 M(175,17)[2] = [2]d3 M(174,17)[5] = 1, so p3607=1.')
if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--rebuild',type=Path)
 parser.add_argument('--lin',type=Path,default=root.parents[1]/'work/lower')
 args=parser.parse_args()
 if args.rebuild:rebuild(args.rebuild,args.lin)
 replay()
