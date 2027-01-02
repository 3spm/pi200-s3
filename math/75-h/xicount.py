"""Check the extra restriction from the whole second row, on top of w.py."""
import sys
from pathlib import Path
from itertools import product
sys.path.insert(0,str(Path.cwd()/'math/75-h'))
from w import possibilities
if not __debug__:
    raise RuntimeError('Keep assertions enabled')

def compatible(row):
    pair,counts,h,s,a,b,state,u,v,w=row
    i34=int(state[4]=='I')
    eps=b-w
    for U in planes:
        if rank(U)!=a+b or int(any(j&1 for j in U))!=a or int(2 in U)!=b:
            continue
        c=int(any(j&2 for j in U))
        if c>i34:
            continue
        for V in planes:
            if not V<=U or rank(V)+u!=rank(U) or int(2 in V)!=eps:
                continue
            if int(any(j&2 for j in V))!=c or (s==0 and 1 not in V):
                continue
            m=rank(V)+1-s
            assert m==31-sum(pair)+h-s
            assert s or m==2+c
            assert int(m==3)==(1-s)*c
            yield c,m

def rank(U):
    return len(U).bit_length()-1
planes={frozenset([0,a,b,a^b]) for a,b in product(range(4),repeat=2)}
def project():
    for row in possibilities(details=True):
        z=set(compatible(row))
        if z:yield row,z
def check():
    R=list(possibilities(details=True))
    A=list(project())
    V=[r for r,t in A]
    assert V==[r for r in R if not r[7] or r[3] and r[4]]
    assert len(R)==105 and len(V)==99
    assert {r[0] for r in R}=={r[0] for r in V}
    print('PASS retained',len(V),'witnesses,',len({(r[0],r[4],r[5],r[6]) for r in V}),'signatures and',len({r[0]for r in V}),'pairs')
    for h in range(4):
        print('h',h,len({r[0]for r in V if r[2]==h}))
    for label,f,N in [('c',lambda r,c,m:c,2),('S30',lambda r,c,m:r[3],2),('m',lambda r,c,m:m,4),('m>=2',lambda r,c,m:m>=2,2)]:
        print(label,[len({r[0]for r,z in A for c,m in z if f(r,c,m)==u})for u in range(N)])
    for s,c in product(range(2),repeat=2):
        B={r for r,z in A if r[3]==s and c in {y[0]for y in z}}
        print('S30,c',s,c,'witnesses',len(B),'pairs',len({r[0]for r in B}))
    for f in [lambda r:(r[0],r[2],r[3]),lambda r:(r[0],r[2])]:
        print('Lost projections',set(map(f,R))-set(map(f,V)))
if __name__=='__main__':check()
