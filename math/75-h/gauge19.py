"""A stable fourth scalar for the coefficient of the second eta input."""
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError('Keep assertions enabled.')
here=Path(__file__).resolve().parent
math=Path.cwd()/'math'
sys.path[:0]=[str(here),str(math/'75-h')]
import input19 as base
import fz20

def high_columns(stems,grades,moore=False):
    (lo,hi),(a,b)=stems,grades
    assert not moore and (lo,hi,a,b)==(183,207,17,26)
    ordinary=fz20.ordinary(lo,hi,a,b)
    sphere=base.e.load()
    assert sum(len(sphere.rows[n,16]) for n in range(199))==419
    for n,count in enumerate([5,7,6,4,4],199):
        for j in range(count):
            g=n,16,j
            assert len(sphere.rows[n,16])==j and g not in sphere.d
            sphere.rows[n,16].append(g)
            sphere.d[g]={}
    stable=[(n+4,s+3,i,[(n+1-m,j,z) for (m,t,j),z in col.items()
                           if m+4>=lo and s>16 and n+1-m<=21])
            for (n,s,i),col in sphere.d.items() if lo<=n+4<=hi and 16<=s<=b-3]
    assert len(ordinary)==1074 and len(stable)==947
    return ordinary,stable

def driver(mode):
    with TemporaryDirectory() as td:
        tmp=Path(td)
        base.here=tmp
        code=(here/'gauge19.hpp').read_text()
        header=tmp/'input19.hpp'
        header.write_text('#define GAUGE_'+mode+'\n'+code)
        if mode=='HIGH':
            fz20.run(header,high_columns,(183,207),(17,26),(19,18,16,13,10,8))
        elif mode=='LOW':
            base.replay(tmp)
        else:
            assert mode=='STABLE'
            base.stable()

if __name__=='__main__':
    for mode in sys.argv[1:] or ['LOW','HIGH','STABLE']:
        driver(mode)
