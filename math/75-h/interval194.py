"""Verify the relative group and the two right product tests."""
from pathlib import Path
from tempfile import TemporaryDirectory
from top194 import counts
import sys

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

def terminal_mask(mask):
    """Given the ACTUAL last obstruction mask on the corrected line,
    return (product rank, relative group order, conditional pair bound).
    """
    if mask not in (0,2,4,6):
        raise ValueError('The prescribed line must have only bits 2 and 4 at 28')
    eta_rank=int(not(mask&2))
    return eta_rank,1<<(15+eta_rank),20 if eta_rank else 12

def line_from_full_image(masks):
    """Input generators of the full connecting image, not selected samples."""
    span={0}
    for m in masks:
        if m not in (0,2,4,6):
            raise ValueError('Unexpected terminal bit')
        span|={x^m for x in span}
    if 4 not in span:
        raise ValueError('Missing the verified pivot on bit 4')
    return terminal_mask(2 if 2 in span else 0)

def nu_products():
    from functools import reduce
    from operator import xor
    import gzip,json
    root=Path(__file__).resolve().parents[2]
    grade=root/'math/70-grade21'
    raw=json.loads(gzip.decompress((grade/'primary.json.gz').read_bytes()))
    # In both bidegrees every nonzero degree-four term is pure Sq^4.
    sys.path.insert(0,str(root/'data/resolutions/secondary'))
    from milnor import Algebra
    assert Algebra(4).sq((4,))==1
    for n,s,width,mask in [(195,30,4,14),(201,31,5,2)]:
        terms={i:[t for t in row if t[0]==4] for b,a,i,row in raw if (b,a)==(n,s)}
        assert terms=={i:([[4,0,1]] if mask>>i&1 else []) for i in range(width)}
    second=(grade/'ordinary.txt').read_text().split('-1\n')[0]
    cols=[row[2:] for line in second.splitlines()
          if (row:=list(map(int,line.split())))[:2]==[196,25]]
    assert cols==[[0,1,0,10],[1,1,0,10],[2,1,0,2]]
    assert [m for m in range(8) if not reduce(xor,
            (col[3] for i,col in enumerate(cols) if m>>i&1),0)]==[0,3]
    print('PASS primary nu products 14 and 2 and the unique line at 196,25',flush=True)

def nu_mask(mask):
    """Bit 4 of the actual degree-195 obstruction of U(196,25)[3]."""
    if mask not in range(16):
        raise ValueError('Expected a four-bit obstruction at grade 30')
    return terminal_mask(2*((mask>>2)&1))

def rank_count():
    from itertools import product
    from w import possibilities
    nu_products()
    rows=list(possibilities(details=True))
    for alpha in (0,1):
        # t1 = 0 after the first pivot. Omit bit 4 at grade 28
        # which is independently pivoted by T25[2].
        columns=set()
        for t2,t4,u4,u8 in product(range(2), repeat=4):
            columns.add((2*(t2^t4)+8*u8,
                   (t4^u4)+6*(t2^t4)+16*u8,
                   (t2^u4)+2*alpha*t2))
        assert len(columns)==2**(3+alpha)
        assert {c[-1] for c in columns if c[:2]==(0,0)}==({0,2} if alpha else {0})
        incoming=(0,0,1,2,1,1+alpha)
        layers=tuple(n-k-r for n,k,r in zip((4,3,6,4,5,3),(1,1,2,0,0,0),incoming))
        assert layers==(3,2,3,2,4,2-alpha)
        assert sum(layers)==16-alpha
        for adjust in (0,4):
            m=2*alpha+adjust
            result=terminal_mask(m)
            assert result==nu_mask(14*alpha)==nu_mask(3^(14*alpha))
            kept={r[0] for r in rows if not alpha or r[6][2]=='I'}
            assert result==(1-alpha,1<<sum(layers),len(kept))
            assert line_from_full_image([m,4])==line_from_full_image([4^m,m,4])==result
        print('PASS alpha',alpha,'dimensions',layers,'order',1<<sum(layers),flush=True)
    counts()

def signed():
    import h30sigma
    here=Path(__file__).resolve().parent
    h30sigma.widths=h30sigma.widths[:7]
    with TemporaryDirectory() as tmp:
        header=Path(tmp)/'interval.hpp'
        s=(here/'top194.hpp').read_text()
        assert s.count('void check(')==1
        s=s.replace('void check(', 'void top194_check(')
        s=s.replace('#include "z23short.hpp"',f'#include "{here}/z23short.hpp"')
        header.write_text(s+f'#include "{here}/interval194.hpp"\n'
                          +'void check(const Computation& c){top194_check(c);interval194::run(c);}\n')
        h30sigma.main(header)

if __name__=='__main__':
    rank_count()
    if not sys.argv[1:]:
        signed()
    elif sys.argv[1:]==['--count-only']:
        pass
    elif sys.argv[1] in ('--column','--nu-column') and len(sys.argv)==3:
        read=nu_mask if sys.argv[1]=='--nu-column' else terminal_mask
        rank,order,bound=read(int(sys.argv[2],0))
        print('CONDITIONAL on supplied input',*sys.argv[1:])
        print('eta and first nu product rank',rank,'relative group order',order,'pair bound',bound)
    else:
        raise SystemExit('usage: interval194.py [--count-only | --column MASK | --nu-column MASK]')
