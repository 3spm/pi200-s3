"""Check the supplied starting certificates, new finite calculations and final bounds."""
from pathlib import Path
import subprocess,sys
base=Path(__file__).resolve().parent
def run(script,*args):
    print('Running',script,flush=True)
    subprocess.run([sys.executable,'-B',str(base/script),*args],check=True,cwd=base)
for script in ('plane16.py','plane16check.py'):
    run('source/batch_20261215/transfer/'+script)
run('proofs/check18.py',str(base/'source'))
run('proofs/delta_check.py')
run('proofs/protect_check.py')
run('proofs/lock20.py',str(base/'source'))
run('proofs/independent.py',str(base/'source'),str(base/'proofs/delta20.raw'))

src=str(base/'source')
run('proofs/identities/adjacent.py',src)
run('proofs/identities/structure_check.py')
run('proofs/hidden201.py',src,str(base/'proofs/identities/f36.res'))
for item in ('sigma16','no16','sigma17','R17sign','five13','R19sign','last13','R20sign','jump15','transport17','late24','eta20','transfer29','grade33'):
    run('proofs/'+item+'.py',src)
run('proofs/grade26/transfer.py',src)
run('proofs/twentyone/check.py',src)
if '--full' in sys.argv:
    run('proofs/grade26/secondary.py')
    run('proofs/twentyone/four.py')
    run('proofs/lift201.py',src)
    run('proofs/low/check.py','--algebra')
    run('proofs/low/suspend5.py',src)
    run('proofs/low/corrected201.py',src)
    run('proofs/degrees/check.py')
    run('proofs/degrees/hopf/check.py')
    run('proofs/degrees/moore170.py')
    run('proofs/degrees/four.py')
    run('proofs/late/beta/gray199.py')
    run('proofs/powerlift/check.py')
    run('proofs/powerlift/mixed.py')
    run('proofs/late/rel/check.py')
    run('proofs/late/beta/verify.py')
    for item in ('grid','projective','coextension','combined','p2178'):
        run('proofs/projective/'+item+'.py',src)
run('bounds.py')
