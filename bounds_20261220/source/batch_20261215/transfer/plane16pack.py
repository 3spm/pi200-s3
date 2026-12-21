"""Bundle the new certificates and their matrix inputs in the project layout."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import tempfile,hashlib,sys,subprocess
here=Path(__file__).resolve().parent
root=here.parents[1]
out=root/'outputs'
dest=out/'Pi200-plane16.zip'
readme="""# Filtration 16 and the rank of doubles

Start with batch_20261215/transfer/plane16.md and outputs/Pi200-work-log.md.
The four plane16 CSVs separate the global conclusions from the conditional
projection on a hypothetical budget for later Moore boundaries.

From this extracted directory use Python 3.11 or newer with assertions enabled.

    python3 -B batch_20261215/transfer/plane16.py
    python3 -B batch_20261215/transfer/plane16check.py

The first checks exact integer combinations of the rank inequalities. The
second recomputes the common third matrices from the included chart and
comparison inputs. Neither command needs a network connection or a solver.
The proofs use the project's assumptions on the tower and the earlier
certified input rows. This archive does not regenerate those older inputs
from the original resolution. Some historical links in the notes point
to additional material in the full workspace.
"""
members=set((here/'plane16-inputs.txt').read_text().splitlines())
for file in ['plane16.py','plane16.json','plane16.md','plane16pack.py','plane16-inputs.txt',
             'rankcuts.py','rankcuts.json','rankcuts.md','longer.py','longer.md','longer.json',
             'jumpflow.py','jumps.py','jumps.md','jumpopt.cpp','jumpcones.json','PROOF.md',
             'bshort.md','early17.md','four20.md','band26.md','tail33.md','seven.md']:
    members.add((here/file).relative_to(root).as_posix())
for f in ['batch_20261215/PROOF.md','batch_20261215/c17/proof.md',
          'batch_20261215/hsigma/early.md','batch_20261215/fiber/v14.md','batch_20261215/fiber/v17.md',
          'lower_20261215/LIFTS.md','bockstein_20261214/theory_agent/split_rank.md',
          'bockstein_20261214/theory_agent/transport.md','bockstein_20261214/theory_agent/c17.md',
          'bockstein_20261214/theory_agent/rank_bound.md','bockstein_20261214/joint_bound.md',
          'bockstein_20261214/R_comparison.md','bockstein_20261214/beta2.md',
          'outputs/Pi200-work-log.md','outputs/Pi200-longer-allowed.csv',
          'outputs/Pi200-rankcuts-global.csv','outputs/Pi200-rankcuts.csv']:
    members.add(f)
for tag in ['allowed','excluded','global','conditional']:
    members.add('outputs/Pi200-plane16-'+tag+'.csv')
sums=[]
with ZipFile(dest,'w',compression=ZIP_DEFLATED,compresslevel=6)as z:
    for f in ['README.md']+sorted(members):
        assert '..' not in Path(f).parts and not Path(f).is_absolute()
        s=readme.encode() if f=='README.md' else (root/f).read_bytes()
        z.writestr(f,s)
        sums.append(hashlib.sha256(s).hexdigest()+'  '+f)
    z.writestr('SHA256SUMS','\n'.join(sums)+'\n')
with tempfile.TemporaryDirectory()as d,ZipFile(dest)as z:
    z.extractall(d)
    for file in ('plane16.py','plane16check.py'):
        subprocess.run([sys.executable,'-B','batch_20261215/transfer/'+file],cwd=d,check=True)
dest.with_suffix('.sha256').write_text(hashlib.sha256(dest.read_bytes()).hexdigest()+'  '+dest.name+'\n')
print('PASS from fresh extraction',len(sums),'files',dest.stat().st_size,'bytes')
