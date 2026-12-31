"""Check the Boolean symmetry of the stable ninth-source system."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
here=Path(__file__).resolve().parent
if (here/'estables.py').is_file():
    base=here
else:
    base=here.parents[1]/'parent/ledger/math/75-h'
sys.path.insert(0,str(base))
import estables

def prepare(tmp):
    source=base.parent/'33-secondary'
    for name in ['test.cpp','linear.hpp','tower.hpp','secondary.hpp']:
        text=(source/name).read_text()
        if name=='test.cpp':
            for u,v in [
                ('s.solve(true,l);',''),
                ('for (int p=0; p<=max_gap-2; ++p) {','for (int p=0; p==0; ++p) {'),
                ('if (h==1) p=0;','p=0;'),
                ('for (int p=0; p<=max_gap-g; ++p) stage(g,p);','stage(g,0);')]:
                assert text.count(u)==1
                text=text.replace(u,v)
        (tmp/name).write_text(text)
    (tmp/'ninth_four.hpp').write_text((base/'ninth_four.hpp').read_text())
    estables.st.run.__globals__['source']=tmp

def main():
    with TemporaryDirectory() as td:
        tmp=Path(td)
        prepare(tmp)
        (tmp/"ninth_symmetry.hpp").write_text((here/"ninth_symmetry.hpp").read_text())
        estables.run(tmp/"ninth_symmetry.hpp")

if __name__=='__main__':main()
