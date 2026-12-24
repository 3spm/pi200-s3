"""Rebuild low ordinary secondary rows relevant to the degree-90 antecedent."""
import re,sys,os,subprocess,json
from pathlib import Path
from functools import cache,reduce
from operator import xor
R=Path.cwd();here=Path(__file__).resolve().parent
p=R/'bounds_20261220/proofs/degrees/four.py'
w=20; out=R.parent/'orderfour-90-153-ordinary-w20';out.mkdir(exist_ok=True);os.chdir(out)
t=p.read_text().split('Z=1',1)[0].replace('Algebra(18)',f'Algebra({w})')
t=re.sub(r'(?<=[<>=+])18(?=[+ :\n])',str(w),t)
g={'__file__':str(p),'Z':1}
exec(t,g)
g['wide']=R/'work/wide'
g['work']('sphere',(0,),tmax=161,cref=0,smax=16,low=135,smin=7)
src=(p.parent.parent/'projective/ksec14.cpp').read_text().replace('M=14;load',f'M={w};load')
Path('sec.cpp').write_text(src)
subprocess.run(['g++','-O3','-std=c++17','sec.cpp','-o','sec'],check=True)
subprocess.run(['./sec',str(p.parent.parent/'low/power28.alg'),'sphere.res','sphere.json'],check=True)
