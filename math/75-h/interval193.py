"""Replay the degree-193 calculation in the common signed diagram."""
from pathlib import Path
from itertools import product
from tempfile import TemporaryDirectory
import sys
from top194 import counts

if not __debug__:
    raise RuntimeError('Keep assertions enabled')


def arithmetic():
    for alpha, mu, lam in product(range(2), repeat=3):
        incoming=set()
        for a2,a8,b1,b2 in product(range(2),repeat=4):
            incoming.add((2*(a2^a8^b2)+8*(a8^b1^b2),
                          (a2^a8^b2)+2*((1^alpha)*a2^a8^b2)+4*alpha*a2+
                          16*(alpha*a2^a8^b1^b2)))
        assert len(incoming)==1<<(2+alpha)
        assert {n for m,n in incoming if m==0}=={0,22*alpha}
        cycles=[]
        doubles=set()
        for K in product(range(2),repeat=13):
            k,a,b,c,d,f,g,l,p,v,w,u,z=K # bit 32 at 24 is already zero
            common=k^a^d^g
            if any([a^b^(mu*(f^g))^l,v^w,common^w,common^v,
                    a^(mu*g)^p,b^c^((1^mu)*f)^(mu*g),c^f^g,lam*(v^w)]):
                continue
            assert (c,b,l,p,v,w)==(f^g,g^mu*c,a^g,a^mu*g,common,common)
            cycles.append(K)
            m=8*(k^g^v^w)+2*(a^w)
            n=(k^g)+2*(k^g^d^u)+4*(d^u)+16*z
            m^=8*d^10*(k^d^g)
            n^=16*d^19*(k^d^g)
            assert m==0 and n==5*d^6*u^16*(z^k^g)
            doubles.add((c,min(n,n^22*alpha)))
        assert len(cycles)==128
        assert len(doubles)==1<<(4-alpha)
        assert all(((22*u in {0,22*alpha})==(not u or alpha)) for u in (0,1))
        incoming_rank=4+alpha
        order_log=31-7-incoming_rank
        b=4-alpha
        assert order_log-2*b==12+alpha
        if not mu and not lam:
            print('PASS alpha',alpha,'degree 193 type',(12+alpha,b),
                  'order',1<<order_log,'common rank',1-alpha,flush=True)
    counts()


def signed():
    import h30sigma
    here=Path(__file__).resolve().parent
    h30sigma.widths=h30sigma.widths[:9]
    with TemporaryDirectory() as tmp:
        header=Path(tmp)/'joint.hpp'
        s=(here/'top194.hpp').read_text()
        assert s.count('void check(')==1
        s=s.replace('void check(', 'void top194_check(')
        s=s.replace('#include "z23short.hpp"',f'#include "{here}/z23short.hpp"')
        header.write_text(s+f'#include "{here}/interval194.hpp"\n'
                          +f'#include "{here}/interval193.hpp"\n'
                          +f'#include "{here}/line186.hpp"\n'
                          +'void check(const Computation& c){top194_check(c);'
                           'interval194::run(c); interval193::run(c); line186::run(c);}\n')
        h30sigma.main(header)


if __name__=='__main__':
    arithmetic()
    if not sys.argv[1:]:
        signed()
    elif sys.argv[1:]!=['--count-only']:
        raise SystemExit('usage: interval193.py [--count-only]')
