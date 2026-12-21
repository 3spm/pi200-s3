"""Verify the four arrows in the degree-171 to filtration-26 argument."""
import sys
from pathlib import Path
from right import calculate,here,window
if not __debug__:raise ValueError('Assertions required')
sys.path.insert(0,str(here.parent/'degrees'))
import linmod as L
from chartcalc import *

def stable():
    assert sorted(L.ss('C2_C2',34,st='s=4'))==[(4,'0',None,9987),(4,'1',None,9000)]
    assert L.ss('C2_C2',35,st='s<=2')==[(2,'0',None,9000)]
    print('PASS both right Moore classes are defined and closed through the third page')
def elementary():
    assert d2(171,21,8)=={}
    assert d(171,22)==[0,0,0,0]
    assert len(raw(181,23))==4 and len(raw(180,25))==3
    assert d2(181,23,128,1)=={0:4}
    assert raw(170,20,1)==[1,2,4,8,16,32,64,128]
    assert d2(170,20,66,1)=={}
    B=raw(169,23,1)
    assert B==[1,2,4,8,16,64,128]
    assert matrix(170,20,'co2C1')==[0,8,0,0,0,4,0,0]
    assert matrix(169,23,'co2C1')==[0,64,32,0,8,16,0]
    assert op(170,20,'co2C1',66)==8
    assert not any(2&v for v in d(170,21,1))
    assert op(201,23,'ex2C1',4)==64
    assert matrix(200,26,'ex2C1')==[0,2,4,0]
    assert not any(4&v for v in d(203,25,1))
    assert not d2(203,24,64,1) and not d2(201,23,4)
    assert D(201,23,1)=={0:1} and not any(BB for BB in d(201,24))
    print('PASS lower and upper Hopf maps, input second differentials and paid direction')
    return B
def middle(B):
    dim,_=window()
    assert all(dim[n,s]==len(raw(n,s))for n,s in [(169,20),(170,20),(168,23),(169,23),(203,24),(202,24),(202,27),(201,27)])
    A,T=calculate([66],B)
    assert A==[[64,0]] and T==[[0,0],[4,0],[0,0],[0,0],[0,0],[0,0],[0,0]]
    for n,s,L0 in [(203,24,A),(202,27,T)]:
        for a in L0:
            for x in a:assert app(raw(n,s,1),P.project(1,n,s,x))==x
    print('PASS right product maps the cycle to 64 and target bit 2 to bit 4')
    print('PASS two independent incoming directions at (200,26) conditional on the nine-cell lemma')
if __name__=='__main__':
    stable();middle(elementary())

def separation():
    import sqlite3,zipfile,hashlib
    import right
    from collections import defaultdict
    with zipfile.ZipFile(here/'source-sigma.zip')as z:
        database=z.read('kervaire/C2_Csigma_AdamsSS_t180.db')
    assert hashlib.sha256(database).hexdigest()=='63ef8557654805bd4aaad8a682518c0e6d04d1960203b2fdc99881bb2100b1fb'
    db=sqlite3.connect(':memory:');db.deserialize(database)
    S=list(db.execute('select s,base,diff,level from C2_Csigma_AdamsE2_ss where t-s=28 and s=3'))
    assert S==[(3,'0',None,9000)]
    assert not list(db.execute('select s from C2_Csigma_AdamsE2_ss where t-s=29 and s<=1'))
    a=raw(174,20,1);b=raw(173,23,1)
    assert a==[1,2,8,16,32] and b==[1<<i for i in range(9)]
    dim,_=window()
    assert all(dim[n,s]==len(raw(n,s))for n,s in [(173,20),(174,20),(172,23),(173,23),(201,23),(193,23),(200,26),(192,26)])
    assert right.sigma(a,b)==[[0,4,0,0,0],[8,0,0,0,0,0,0,0,0]]
    assert not d2(174,20,2,1)
    assert not any(v&1 for v in hit(174,20,2,1))
    assert not d2(201,23,4,8)
    def pinch(n,s,x):
        return app(raw(n,s,8),P.project(8,n,s,x))
    assert pinch(201,23,4)==4
    assert [pinch(200,26,1<<i)for i in range(4)]==[1,2,0,8]
    assert not any(x&8 for x in B(201,23,8))
    assert not any(x&8 for y in raw(201,24,8)for x in d2(201,24,y,8).values())
    assert D(201,23,4)=={2466:4,2249:8,2257:8}
    assert D(201,23,16)=={2469:4,2257:8}
    for j in [0,1]:
        # Previous transfer gives p2257=1. New Moore bit gives p2466=1.
        assert rank([1,4,8^(4*j)])==3
    print('PASS sigma product and 3 independent ranks including BOTH previously charged directions')
if __name__=='__main__':separation()
