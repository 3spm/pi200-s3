"""Low stable Hopf projection on Z19."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here=Path(__file__).resolve().parent
base=Path.cwd()/'math'/'75-h'
sys.path.insert(0,str(base))
import mixed_low as m

def run():
    with TemporaryDirectory()as td:
        tmp=Path(td)
        F=m.compare(tmp)
        m.build(tmp,(185,202),(17,26),(15,14,12,10,8),F)
        m.patch(tmp)
        inc=here/'fz19.hpp'
        subprocess.run(['c++','-std=c++20','-O3','-DPI200_WINDOW','-DPI200_EXTENDED',
                        f'-DPI200_CHECK="{inc}"','-I',tmp,'-I',base.parent/'66-hidden19',
                        tmp/'test.cpp','-o',tmp/'test'],check=True)
        with (tmp/'inputs').open()as f:
            subprocess.run([tmp/'test'],stdin=f,cwd=tmp,check=True)
if __name__=='__main__':run()
