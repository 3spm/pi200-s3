"""Recompute the secondary equations and run the degree-76 and degree-170 checks."""
from pathlib import Path
from tempfile import TemporaryDirectory
import os,sys,subprocess
if not __debug__:raise RuntimeError('Run without -O')
base=Path(__file__).resolve().parent
source=base.parents[1]/'source'
low=base.parent/'low'
power=low/'power28.alg'
python=sys.executable
def run(*args,out=None):
 with (open(out,'w') if out else open(os.devnull,'w')) as stream:
    subprocess.run([str(x) for x in args],check=True,stdout=stream,stderr=log,stdin=subprocess.DEVNULL)
prev=Path.cwd()
with TemporaryDirectory() as folder:
 try:
  os.chdir(folder)
  with open('run.log','w') as log:
    for name,path in [('compact',source/'work/src/compact.cpp'),('sec',base/'sec.cpp'),('cmpu',base/'compare.cc'),('cgen',base/'cgen.cc')]:
      run('c++','-std=c++17','-O2',path,'-o',name)
    Path('u').mkdir()
    os.chdir('u')
    run('../compact',88,50,1,0,out='dims')
    os.chdir('..')
    for n,p in [(4,'y'),(37,'band')]:run(python,'-B',low/'write.py','u',28,1,25,n,88,p)
    run('./sec',power,'band.res','d2.json')
    run('./cmpu',power,'y.res',source/'work/baer/q198.res',88,25,18,4,1,18,'cmp.txt')
    sys.path.append(str(low))
    from write import Algebra,export
    export(Algebra(18),'pow18')
    for k in (1,2,4,8):
      p='lz'+str(k)
      run('./cgen',power,'y.res',k,87,24,p)
      run(python,'-B',base/'cr.py',p+'.res',p+'_18.res',18,2,19,43 if k<4 else 49,85)
      run('./sec','pow18.alg',p+'_18.res',p+'.json')
    os.environ["OLD"]=str(source)
    here=Path.cwd()
    co=base/'corr15'
    import shutil
    import y170,nubit,reduce77
    import runpy
    Path('corr15').mkdir()
    os.chdir('corr15')
    run(python,'-B',co/'make_unstable.py')
    for x in ('unst','susp'):
      run('c++','-std=c++17','-O2',x+'.cpp','-o',x)
    u=Path('unst51_36_101_0')
    u.mkdir()
    os.chdir(u)
    run('env','DATA='+str(source/'work/wide'),'F=1','START=51','N=51','../unst',101,35,1,0,out='dims')
    os.chdir('..')
    run('sh',co/'susp.sh',u,51,35,101,-20)
    run('sh',co/'unst.sh',31,7,15,77,7)
    run('sh',co/'susp.sh','unst31_15_77_7',38,8,84,-7)
    a=Path('susp51_35_101_-20')
    shutil.copyfile(a/'dims',a/'rows0-11.txt')
    run(python,'-B',low/'write.py',a,28,1,14,31,81,'s31')
    run('../cgen',power,'s31.res',2,80,13,'s31e')
    run(python,'-B',base/'cr.py','s31e.res','s31e18.res',18,2,12,42,80)
    run('../sec','../pow18.alg','s31e18.res','s31e.json')
    runpy.run_path(str(co/'check.py'))
    os.chdir(here)
 except Exception:
  if Path('run.log').is_file():print(Path('run.log').read_text()[-1600:],file=sys.stderr)
  raise
 finally:os.chdir(prev)
