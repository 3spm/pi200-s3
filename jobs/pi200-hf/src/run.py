"""Reproduce the comparison through layer 9 and compute the remaining lifts through 20."""
from pathlib import Path as P
import hashlib, json, os, platform, shutil, struct, subprocess, sys, time, zipfile
from driver import check,sha
ROOT=P(__file__).resolve().parent
MAN=json.loads((ROOT/'manifest.json').read_text())
STOP=20
def inputs():
    assert __debug__ and sys.byteorder=='little'
    for n,h in MAN['inputs'].items():
        assert sha(ROOT/'inputs'/n)==h,n
def validate(s):
    check(s,203)
    if s:
        a=P(f'dg{s}.bin').read_bytes()
        assert a and (ROOT/'inputs'/f'dg{s}.bin').read_bytes().startswith(a),'primary overlap failed'
    files=[P(f'{p}{s}.txt') for p in ('rows','sq')]+[P(f'stage{s}.json')]
    for k,r in [('J',1),('N',2)]:
        op=P(f'{k}{s}.op')
        units=P(f'{k}{s}.txt')
        shutil.copyfile(f'{k}-units.txt',units)
        with open(ROOT/'inputs'/f'dg{s+r}.bin','rb') as f, op.open('rb') as g:
            j=0
            last=-1
            while rec:=f.read(16):
                deg,t,i,d=struct.unpack('<4I',rec)
                if t-deg>204:break
                assert deg==s+r and i==j and d>0
                f.seek(8*d,1)
                idx=idx+1 if last==t else 0
                last=t
                a,b,c,terms=struct.unpack('<4I',g.read(16))
                assert (a,b,c)==(t,idx,j)
                assert len(g.read(4*terms))==4*terms
                j+=1
            assert j and not g.read(1)
        for p in (op,units):
            if s<=9:assert sha(p)==MAN['prior'][p.name],p.name
            files.append(p)
    dst=P(f'layer-{s:02}.zip')
    with zipfile.ZipFile(dst,'w',zipfile.ZIP_DEFLATED,compresslevel=2) as z:
        for p in files:z.write(p,p.name)
        z.writestr('hashes.json',json.dumps({p.name:sha(p) for p in files},indent=1))
    with zipfile.ZipFile(dst) as z:assert z.testzip() is None
    return dst

def main():
    inputs()
    assert os.environ.get('PI_REPO')
    from huggingface_hub import HfApi
    api=HfApi()
    os.chdir(ROOT)
    P('scratch').mkdir()
    os.chdir('scratch')
    subprocess.run(['c++','-std=c++20','-O3','-pthread','-march=native','../joint.cpp','-o','joint'],check=True)
    print('Compiled',platform.machine(),flush=True)
    for s in range(STOP+1):
        print(f'Layer {s} of {STOP}',time.asctime(),flush=True)
        assert shutil.disk_usage('.').free>6*2**30
        with open(f'rows{s}.txt','w') as o,open(f'log{s}.txt','w') as e:
            proc=subprocess.run(['./joint','203',str(s),'8',str(s)],stdout=o,stderr=e,
                      input='J 3 1 1 0 ../inputs\nN 3 3 2 0 ../inputs\n',text=True,
                      env={k:v for k,v in os.environ.items() if k!='HF_TOKEN'})
        print('\n'.join(P(f'log{s}.txt').read_text().splitlines()[-4:]),flush=True)
        proc.check_returncode()
        dst=validate(s)
        if s>=10:
            for attempt in range(4):
                try:
                    api.upload_file(repo_type='dataset',repo_id=os.environ['PI_REPO'],path_in_repo='results/'+dst.name,path_or_fileobj=dst)
                    break
                except Exception:
                    if attempt==3:raise
                    time.sleep(5*2**attempt)
            print('Saved',dst,sha(dst),flush=True)
        if s:
            for name in ['stage%d.bin','J%d.op','N%d.op']:P(name%(s-1)).unlink()
    print('Finished through layer 20',flush=True)
if __name__=='__main__':main()
