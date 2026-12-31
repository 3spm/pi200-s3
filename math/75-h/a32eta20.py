"""Two earlier eta projections in the stable interval through 28."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

here=Path(__file__).resolve().parent
sys.path.insert(0,str(Path.cwd()/'math/75-h'))
from ninth_symmetry import estables as e, prepare

def run(stage):
    with TemporaryDirectory() as td:
        t=Path(td)
        prepare(t)
        p=t/'test.cpp'
        before=p.read_text()
        key='            refine(g);'
        assert before.count(key)==1
        prelude=f'#define ETA_PHASE {stage}\n'
        injection='''
            if ((ETA_PHASE>=1 && g==3) || (ETA_PHASE>=2 && g==5)) {
                int x=g==3 ? P.index(195,21,1) : P.index(195,20,0);
                int y=g==3 ? P.index(196,24,3) : P.index(194,25,3);
                assert(!order.height[x][y]);
                auto it=values[g][0].find(pair_key(x,y));
                if (it!=values[g][0].end()) {
                    assert(it->second.size()==1);
                    auto& [op,v]=it->second.front();
                    assert(op==alg.base[g==3 ? 2 : 0]);
                    equations.add(equations.reduce(v));
                }
            }
'''
        p.write_text(prelude+before.replace(key,injection+key))
        e.run(here/'a32eta20.hpp')

def main():
    e.stems=(165,205)
    e.grades=(17,36)
    e.widths=(19,18,16,14,12,10,8,7,6,5,4,3)
    e.moore.changes=e.moore.changes+[(195,20,0,2)]
    for i in range(3):
        run(i)
if __name__=='__main__':main()
