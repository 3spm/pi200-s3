"""Test the pure bottom detector on actual shifted stunted real projective spectra."""
import os,re,sys,subprocess
from pathlib import Path
from functools import cache,reduce
from operator import xor
root=Path.cwd();here=Path(__file__).resolve().parent
g=root/'bounds_20261220/proofs/degrees/four.py'
w,S=map(int,sys.argv[1:])
z=int(os.getenv("PI200_STENCIL","1")); assert z in (1,2,4)
fmax=int(os.getenv('PI200_SMAX','14')); assert 14<=fmax<=17
assert 14<=w<=28 and 145<=S<=200
dest=root.parent/(f'orderfour-rp40-z{z}-{S}-w{w}'+(f'-f{fmax}'if fmax!=14 else ''));dest.mkdir(exist_ok=True);os.chdir(dest)
src=g.read_text().split('Z=1',1)[0].replace('Algebra(18)',f'Algebra({w})')
src=re.sub(r'(?<=[<>=+])18(?=[+ :\n])',str(w),src)
ns={'__file__':str(g),'Z':z}
exec(src,ns)
ns['wide']=root/'work/wide'
ns['work']('rp48',range(40,S-104,z),tmax=min(204,S+5),cref=105,smax=fmax,low=max(142,S-20),smin=8)
m=(g.parent.parent/'projective/ksec14.cpp').read_text()
m=m.replace('M=14;load',f'M={w};load').replace('pool.size()<65','pool.size()<1200')
Path('sec.cpp').write_text(m)
subprocess.run(['g++','-O3','-std=c++17','sec.cpp','-o','sec'],check=True)
subprocess.run(['./sec',str(g.parent.parent/'low/power28.alg'),'rp48.res','rp48.json'],check=True)
import json
def key(c):return None if c is None else tuple(tuple(r)for r in c)
off={}
with open('rp48.json','rb')as f:
 f.readline()
 while True:
  p=f.tell();s=f.readline().rstrip()
  if s==b']':break
  assert s
  row=json.loads(s.rstrip(b','));off[key(row[-1])]=p
f=open('rp48.json','rb')
@cache
def nf(x):
 if x not in off:return frozenset([x])
 f.seek(off[x]);r=json.loads(f.readline().rstrip().rstrip(b','))
 return reduce(xor,(nf(key(w))for w in r[:-1]),frozenset())
ids=[list(map(int,l.split()))for l in open('rp48.ids')]
for mask in (1,3):
 x=[(n,s,k)for n,s,k,h,i,j in ids if (n,s,h,j)==(S,11,145,40)and (mask>>i)&1]
 y=[((n,s,k),(h,1<<i,105+j))for n,s,k,h,i,j in ids if (n,s)==(S-1,13)]
 assert x
 ans=[sorted(reduce(xor,(nf((z,h))for h in x),frozenset()),key=str)for z,_ in y]
 print('source compact coordinates',x)
 print('target rows',len(y),'potential nonzero',sum(bool(c)for c in ans),'forced nonzero',sum(c==[None]for c in ans))
 (here/f'orderfour-rp40-z{z}-{S}-w{w}-f{fmax}-m{mask}.json').write_text(json.dumps(dict(source=x,target=y,column=ans,mask=mask),separators=(',',':'))+'\n')
