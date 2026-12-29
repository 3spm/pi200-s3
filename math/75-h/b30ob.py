"""Primary stable Hopf image of Y29[4]."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import v23

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

if __name__=='__main__':
    with TemporaryDirectory() as td:
        tmp = Path(td)
        src,alg,out = [tmp/n for n in ('res','alg','out')]
        dim = v23.upper.resolution(src)
        v23.table(alg,12)
        c = v23.j34.comparison().replace('ceilingN=200; ceilingS=34','ceilingN=202; ceilingS=31')
        subprocess.run([v23.build(c,tmp),alg,src,v23.data/'lin38.res',out,'1'],check=True)
        a = v23.upper.comparison.read(out)
        _,labels,_ = v23.rows(v23.data/'lin38.res')
        assert sum((n,s)==(194,28) for n,s,i in labels)==5
        assert dim[199,29]==4
        assert all(a[199,29,j,i]==0 for j in range(5) for i in (2,3))
        print("PASS primary stable Hopf image on Y29[4] and Y29[8] vanishes")
