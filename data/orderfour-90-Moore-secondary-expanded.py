"""Secondary scalar screen for two formal theta-chain cell patterns."""
import os,re,sys,subprocess
from pathlib import Path
from functools import cache
root=Path.cwd(); here=Path(__file__).resolve().parent
g=root/'bounds_20261220/proofs/degrees/four.py'
mode='theta5-antecedent-expanded'; w=int(sys.argv[1]); D=(90,91); E={(90,91)}
S=max(D)
dest=root.parent/f'theta-chain-{mode}-w{w}';dest.mkdir(exist_ok=True);os.chdir(dest)
src=g.read_text().split('Z=1',1)[0].replace('Algebra(18)',f'Algebra({w})')
src=re.sub(r'(?<=[<>=+])18(?=[+ :\n])',str(w),src)
ns={'__file__':str(g)}
exec(src,ns);A=ns['A']
@cache
def coact(word,i,j):
 if j<i:return 0
 if not word:return int(i==j)
 a,*v=word;t=sum(word)-(j-i)
 if not 0<=t<=w:return 0
 z=0
 for k in D:
  h=j-k
  if k<i or not 0<=h<=a or (h and (k,j)not in E):continue
  p=coact(tuple(v),i,k)
  if p:z^=A.mulvec(1,p,a-h,t-a+h)
 return z
ns['coact']=coact
ns['wide']=root/'work/wide'
ns['work']('fullcp15',D,tmax=111,cref=0,smax=16,low=70,smin=5)
m=(g.parent.parent/'projective/ksec14.cpp').read_text()
m=m.replace('M=14;load',f'M={w};load').replace('pool.size()<65','pool.size()<1200')
Path('sec.cpp').write_text(m)
subprocess.run(['g++','-O3','-std=c++17','sec.cpp','-o','sec'],check=True)
subprocess.run(['./sec',str(g.parent.parent/'low/power28.alg'),'fullcp15.res','fullcp15.json'],check=True)
proj=(here/'projective-secondary-projection.py').read_text().replace("'cp15':199",f"'cp15':{S}").replace('labels(n0,11)','labels(n0,10)').replace('labels(n0-1,13)','labels(n0-1,12)').replace('n0-1,13,j','n0-1,12,j').replace('n0,11,i','n0,10,i')
os.environ['PROJECTIVE_WORK']=str(dest)
sys.argv=['projection','cp15',str(here/f'orderfour-theta-chain-{mode}-w{w}.json')]
exec(proj,{'__name__':'__main__'})
