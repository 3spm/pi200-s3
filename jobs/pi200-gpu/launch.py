"""Submit once to a new private dataset and collect results on demand."""
from pathlib import Path
import hashlib, json, sys, os, uuid, zipfile, io
from huggingface_hub import HfApi, get_token, hf_hub_download
os.chdir(Path(__file__).resolve().parent)
state=Path('job.json')
api=HfApi()
def collect():
    cfg=json.loads(state.read_text())
    repo=cfg['repo']
    if cfg.get('job'):print('Job',api.inspect_job(cfg['job']).status)
    found=set(api.list_repo_files(repo_id=repo,repo_type='dataset'))
    layers=[f'results/layer-{s:02}.zip' for s in range(10,35)]
    files=[n for n in layers if n in found]
    if not files:print('No new layer available yet. Check the job logs and fetch later.');return
    assert files==layers[:len(files)]
    dst=Path('Pi200-return.zip')
    with zipfile.ZipFile('return.partial','w',zipfile.ZIP_STORED) as out:
        for n in files:
            p=hf_hub_download(repo_id=repo,repo_type='dataset',filename=n)
            with zipfile.ZipFile(p) as layer:
                assert layer.testzip() is None
                for f,h in json.loads(layer.read('hashes.json')).items():
                    assert hashlib.sha256(layer.read(f)).hexdigest()==h
            out.write(p,Path(n).name)
        out.writestr('layers.json',json.dumps(files))
    Path('return.partial').replace(dst)
    print('Collected',len(files),'of 25 new layers in',dst.resolve())
def launch():
    if state.exists():sys.exit('This folder has already been submitted or prepared. Use bash fetch.sh to check it.')
    token=get_token()
    if not token:sys.exit('Sign in using hf auth login first.')
    owner=api.whoami()['name']
    repo=owner+'/pi200-gpu-'+uuid.uuid4().hex[:10]
    f=Path('payload.zip')
    digest=hashlib.sha256(f.read_bytes()).hexdigest()
    if digest!=Path('payload.sha256').read_text().strip():sys.exit('Input checksum mismatch.')
    api.create_repo(repo_id=repo,repo_type='dataset',private=True,exist_ok=False)
    api.upload_file(repo_id=repo,repo_type='dataset',path_in_repo=f.name,path_or_fileobj=f)
    cfg=dict(repo=repo,sha256=digest)
    with state.open('x') as w:json.dump(cfg,w)
    print('Private dataset https://huggingface.co/datasets/'+repo,flush=True)
    bootstrap="""from huggingface_hub import hf_hub_download
import tempfile, os, hashlib, zipfile, subprocess, sys
p=hf_hub_download(repo_id=os.environ['PI_REPO'],repo_type='dataset',filename='payload.zip')
assert hashlib.sha256(open(p,'rb').read()).hexdigest()==os.environ['PI_SHA']
with tempfile.TemporaryDirectory() as tmp:
    zipfile.ZipFile(p).extractall(tmp)
    subprocess.run([sys.executable,'-u','run.py'],cwd=tmp,check=True)
"""
    cmd=['bash','-ec','python -m pip install -q "huggingface_hub>=1,<2" && exec python -u -c "$1"','pi200',bootstrap]
    job=api.run_job(image='pytorch/pytorch:2.6.0-cuda12.4-cudnn9-devel',command=cmd,flavor='l4x1',timeout='7h',
        env={'PI_REPO':repo,'PI_SHA':digest},secrets={'HF_TOKEN':token})
    cfg['job']=job.id
    state.write_text(json.dumps(cfg,indent=2))
    print('Job',job.id,'submitted. The terminal can close.')
    print('Follow with .venv/bin/hf jobs logs '+job.id)
    print('Cancel with .venv/bin/hf jobs cancel '+job.id)
    print('Collect with bash fetch.sh')
if __name__=='__main__':
    if sys.argv[1:]==['start']:launch()
    elif sys.argv[1:]==['fetch']:collect()
    else:sys.exit('Use bash start.sh or bash fetch.sh.')
