"""Replay the finite parts of the proof. Requires Python 3.11+ and C++17."""
import concurrent.futures as cf
import hashlib,json,os,subprocess,sys
from pathlib import Path
here=Path(__file__).resolve().parent
if not __debug__ or os.getenv("PYTHONOPTIMIZE"):raise SystemExit('Turn off Python optimization to enable assertions.')
env=dict(os.environ,PYTHONPATH='',PYTHONDONTWRITEBYTECODE='1',PI200_LIN=str(here/'inputs/kervaire_database.zip'))
def run(path,cmd,against=None):
    base=here/path
    p=subprocess.run(cmd,cwd=base,env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    if p.returncode:raise RuntimeError(f'{cmd} in {path}\n'+(p.stdout+p.stderr).decode(errors='replace')[-2048:])
    if against:
        expected=(base/against).read_bytes()
        if against.endswith('.json'):assert json.loads(p.stdout)==json.loads(expected),against
        else: assert p.stdout==expected,against
    print(f"PASS   {path} / {' '.join(cmd[1:])}",flush=True)
def py(path,prog,against=None,*args):
    run(path,[sys.executable,'-B',prog,*args],against)
def geo():
    py('geometry','generator.py')
    run('geometry',[env.get('CXX','c++'),'-std=c++17','-O2','allres.cpp','-o','allres'])
    run('geometry',['sh','-ec','mkdir -p cert3 && cd cert3 && ../allres 69 27 1 0 >log 2>timing'])
    py('geometry','certify61.py','certificate61.json')
    py('geometry','anu.py','anu.json')
    run('geometry',['sh','zeta.sh',env['PI200_LIN']])
def detection():
    py('bockstein','k42.py','../shared/k42.json')
    run('bockstein',['sh','detect_W.sh'])
    py('bockstein','detection.py','../shared/detection.json')
    py('bockstein','scale13.py','scale13.json')
    run('root/core',['sh','replay.sh'],'certificate.json')
    print('PASS   degree-61 lift selection, degree-61 order and degree-62 extension',flush=True)
    py('root/extend','threecells.py','threecells.json')
def tail():
    run('collective',['sh','extend19.sh'],'extend19.json')
def tables():
    old=str(here/'inputs/Pi200-work-log.zip')
    py('literature','right.py','right.json')
    py('literature','check_nu65.py')
    py('literature','extend_eta.py','extend_eta.json',env['PI200_LIN'])
    py('collective','extend.py','extend.json')
    py('collective','k13check.py','k13.json',old)
    py('global','y_exact.py','y_exact.log',old)
if __name__=='__main__':
    if (here/'SHA256SUMS').exists():
        for line in (here/'SHA256SUMS').read_text().splitlines():
            digest,file=line.split('  ',1)
            assert hashlib.sha256((here.parent/file).read_bytes()).hexdigest()==digest,file
        print('PASS   input hashes',flush=True)
    with cf.ThreadPoolExecutor(max_workers=3) as pool:
        for job in [pool.submit(task) for task in (geo,detection,tables,tail)]:
            job.result()
    py('root/scale','selection.py','selection.json')
    print('All finite checks passed. The topology and source assumptions are in LIFTS.md and LOWER.md.')
