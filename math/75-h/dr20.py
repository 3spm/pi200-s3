"""Check the two rank computations at lower endpoints 20 and 19."""
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path.cwd()/'math/75-h'))
from w import possibilities

if not __debug__:
    raise RuntimeError('Keep assertions enabled')


def span(*columns):
    a={0}
    for x in columns:
        a.update({y^x for y in a})
    return a


def rank(*columns):
    return len(span(*columns)).bit_length()-1


def run():
    rows=list(possibilities(details=True))
    assert len(rows)==105
    totals={}
    cases=0
    for alpha,beta,c,h0,h1,p8,p16,j8,j16 in product(range(2),repeat=9):
        if alpha and beta:
            continue
        # Coordinates 1 and 2 are u and g. A bit on g is the test at 32.
        k=beta|c
        t8=2*p8+j8
        t16=2*p16+j16
        a20=span(k,t8^h0,t8^h1)
        m20=len(a20).bit_length()-1
        assert max(x>>1 for x in a20)==p8
        assert (1 in a20)==(k or (h0^h1) or ((not p8) and (j8^h0)))
        assert m20==p8+int(1 in a20)
        if not k:
            # Both choices of representative for the second column.
            assert m20==rank(t8^h0,t8^h1)
        a19=span(*a20,t8,t16)
        tests=[((i&1)*t8)^((i>>1)*t16) for i in [1,2,3]]
        h19=max(k,h0,h1,int(1 in tests))
        v19=max(p8,p16)
        assert len(a19)==1<<(h19+v19)
        assert a19==span(k,h0,h1,t8,t16)
        assert (h19+v19==2)==(1 in a19 and 2 in a19)
        for A in range(2):
            # Changing g by u gives the same answers.
            assert rank(k,h0,h1,t8^(A*p8),t16^(A*p16))==h19+v19
        cases+=1
    assert cases==384
    def count(tag,f):
        totals[tag]=len({p for p,_,_,_,_,_,s,*_ in rows if f(s)})
    count('all',lambda s:True)
    count('v lost modulo u',lambda s:s[3]!='S')
    count('u lost',lambda s:s[4]!='S')
    count('i32',lambda s:s[3]=='I')
    count('i34',lambda s:s[4]=='I')
    count('both lost',lambda s:'S' not in s[3:])
    count('i32 and u lost',lambda s:s[3]=='I' and s[4]!='S')
    count('i32 and i34',lambda s:s[3:]=='II')
    count('i30 and i32 and i34',lambda s:s[2:]=='III')
    print('Checked',cases,'Boolean combinations')
    for k,v in totals.items():print(k,v)
    assert totals['all']==20 and totals['i34']==14
    assert list(totals.values())==[20,18,18,13,14,15,11,8,4]


if __name__=='__main__':
    run()
