"""Continuation of the primary resolution and of the affine secondary strip."""
import sys,json,subprocess
from inputs import BASE,ROOT,CERT
from widen import DIR,digest,WIDTH
from source_data import make_data
from uniform import run as census

LAST=108
DEEP=CERT/'deep_affine.json.gz'
def run():
    prog=BASE.parent/'work/src/driver.py'
    missing=next((s for s in range(49,LAST+1) if not (DIR/f'stage{s}.json').exists()),None)
    if missing:
        subprocess.run([sys.executable,'-B',str(prog),str(missing),str(LAST),'4',str(WIDTH)],cwd=DIR,check=True)
    records=[]
    for s in range(49,LAST+1):
        row=json.loads((DIR/f'stage{s}.json').read_text())
        assert row['stage']==s
        for name,h in row['hashes'].items():
            if not name.startswith('stage'):assert digest(DIR/name)==h
        for line in (DIR/f'rows{s}.txt').read_text().splitlines()[:-1]:
            j,t,a,prev,r,h,k,q=map(int,line.split())
            assert j==s and r+a==prev and r+k==h
        records.append(row)
    sys.path.insert(0,str(ROOT/'work/secondary'))
    from write import Algebra, Res, extract
    header=(41,LAST,166,WIDTH)
    v=Res(Algebra(28),*header).unstable(DIR)
    raw=DIR/'deep.res'
    extract(v,raw)
    sys.path.insert(0,str(ROOT/'work/thirdpage'))
    from kappa import Resolution
    earlier=Resolution(DIR/'extended.res').d
    for g,c in v.dx.items():
        if 41<g[1]<=48:assert earlier[g]==c
    sec=DIR/'deep.json'
    subprocess.run([str(DIR/'hidden'),str(ROOT/'continuation_build/power28.alg'),str(raw),
                    '19',str(DIR/'empty.txt'),str(sec)],check=True)
    receipt=dict(source=[digest(raw),digest(sec)],width=19,header=header,stages=records)
    (CERT/'continuation.json').write_text(json.dumps(receipt,indent=1)+'\n')
    make_data([DIR/'extended.res',DIR/'extended.json',raw,sec],DEEP)
    census(DEEP,LAST-3,'uniform_deep')
if __name__=='__main__':run()
