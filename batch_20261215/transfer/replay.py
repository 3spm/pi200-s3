"""Run the current proof, optionally including the older snapshot."""
import hashlib,sys,subprocess,tempfile,os
from pathlib import Path
from zipfile import ZipFile
if not __debug__:raise RuntimeError('Run without optimization')
root=Path(__file__).resolve().parents[2]
def run(r):
    r=r.resolve()
    env=dict(os.environ,PYTHONOPTIMIZE='',PYTHONPATH='',PYTHONDONTWRITEBYTECODE='1')
    lines=(r/'SHA256SUMS').read_text().splitlines()
    for line in lines:
        sha,p=line.split('  ',1)
        f=r/p
        assert f.resolve().is_relative_to(r) and hashlib.sha256(f.read_bytes()).hexdigest()==sha,p
    print('PASS hashes',len(lines),flush=True)
    def verify(p):
        subprocess.run([sys.executable,'-B',str(r/p)],cwd=r,env=env,check=True)
    if '--quick' not in sys.argv:verify('batch_20261215/replay.py')
    verify('batch_20261215/transfer/verify.py')
    print('PASS conditional bounds a <= 61, b <= 26, G <= 61, L <= 64, H <= 87')
if __name__=='__main__':
    if (root/'SHA256SUMS').is_file():run(root)
    else:
        with tempfile.TemporaryDirectory(prefix='Pi200-transfer-')as t:
            with ZipFile(root/'outputs/Pi200-transfer-replay.zip')as f:f.extractall(t)
            run(Path(t))
