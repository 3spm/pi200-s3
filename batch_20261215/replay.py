"""Replay all degree-200 bounds without modifying the source tree."""
import hashlib,json,os,shutil,subprocess,sys,tempfile
from pathlib import Path
if not __debug__:raise RuntimeError("Run without -O")
root=Path(__file__).resolve().parents[1]
def check():
    manifest=root/'SHA256SUMS'
    if not manifest.is_file():
        # In the live research directory use the packaged snapshot.
        from zipfile import ZipFile
        with tempfile.TemporaryDirectory(prefix='Pi200-snapshot-')as d:
            with ZipFile(root/'outputs/Pi200-batch-replay.zip')as z:z.extractall(d)
            subprocess.run([sys.executable,'-B',str(Path(d)/'batch_20261215/replay.py'),*sys.argv[1:]],check=True)
        return
    with tempfile.TemporaryDirectory(prefix='Pi200-check-')as d:
        out=Path(d)
        for line in manifest.read_text().splitlines():
            sha,name=line.split("  ",1)
            p=root/name
            assert p.resolve().is_relative_to(root)
            assert hashlib.sha256(p.read_bytes()).hexdigest()==sha,name
            q=out/name
            q.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(p,q)
        print('PASS hashes',len(manifest.read_text().splitlines()),flush=True)
        def run(file):
            path=out/file
            proc=subprocess.run([sys.executable,'-B',path.name],cwd=path.parent,
                env=dict(os.environ,PYTHONPATH='',PYTHONDONTWRITEBYTECODE='1',PYTHONOPTIMIZE=''),
                stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
            if proc.returncode:
                print(proc.stdout[-3500:])
                raise RuntimeError(file)
            print('PASS',file,flush=True)
        if '--quick' not in sys.argv:
            run('lower_20261215/verify.py')
            run('bockstein_20261214/bounds.py')
        base='batch_20261215/driver/'
        run(base+'batch.py')
        for tag in ['split','split17','split18','split_joint']:
            run(base+tag+'.py')
            file=base+tag+'.json'
            data=json.loads((out/file).read_text())
            assert data==json.loads((root/file).read_text())
            x=data['mixed']
            print('Upper b, upper a+3b, lower a when L=67:',x['max_b'],x['max_H'],x['min_a_at_L0'],flush=True)
        print('All selected checks passed. The hypotheses are listed in PROOF.md.')
if __name__=='__main__':check()
