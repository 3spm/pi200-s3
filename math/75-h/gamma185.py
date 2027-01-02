"""Verify the eta-null comparison at degree 185 and the common signed projection."""
from collections import defaultdict
from functools import cache
from pathlib import Path
from tempfile import TemporaryDirectory
import os,sys,runpy,subprocess
if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here=Path(__file__).resolve().parent
if __name__=='__main__' and len(sys.argv)>1:
    os.chdir(sys.argv[1])
base=Path('math/75-h').resolve()
sys.path.insert(0,str(base))

sys.path.insert(0, str(Path.cwd()/'data/resolutions/secondary'))
from milnor import Algebra,add

A=Algebra(16)
G=defaultdict(list)
D=defaultdict(dict)

# Same equations and ordering as b30cone.py, on the earlier layers.
def cut(v, degree, k):
    # Contraction by xi_1^k, dual to multiplication in A_*.
    return add(A.code(a-k) for a in A.vec(v, degree) if a % 64 >= k)


@cache
def equation(n, s, i, m, j, t, index):
    # Use degree d of the R (t=0) or the T (t=1) equation.
    assert t in (0, 1)
    d = m+2-2*t-n
    assert 150 <= n <= 213 and 150 <= m <= 212 and 6 <= s <= 25
    assert 0 <= d <= 16-2*t and 0 <= index < len(A.base[d])
    x = G[n, s][i]
    y = G[m, s+1][j]
    row = set()

    def term(key, v):
        if (v >> index) & 1:
            row.symmetric_difference_update([key])

    if t:
        term('constant', cut(D[x].get(y, 0), d+1, 1))
    for e in range(d+1):
        # D R or D T
        for p in G[n-1+2*t+e, s]:
            if y not in D[p]:
                continue
            for a in range(len(A.base[e])):
                term((t, x, p, a), A.mulvec(D[p][y], 1 << a, d-e, e))
        # R D or T D
        for p in G[m+1-2*t-e, s+1]:
            if p not in D[x]:
                continue
            for a in range(len(A.base[e])):
                term((t, p, y, a), A.mulvec(1 << a, D[x][p], e, d-e))
        if t:
            # R applied to the cross term on the eta cone
            for p in G[m+1-e, s+1]:
                if p not in D[x]:
                    continue
                b = cut(D[x][p], d-e+2, 2)
                for a in range(len(A.base[e])):
                    term((0, p, y, a), A.mulvec(1 << a, b, e, d-e))
    return frozenset(row)



def primary(folder):
    from jx19 import prepare,v23
    _,ids,cols=v23.rows(prepare(folder))
    for y in ids:
        n,s,i=y
        assert len(G[n,s])==i
        G[n,s].append(y)
        for j,k in cols[y].items():
            D[ids[j]][y]=k

    cert=defaultdict(set)
    for line in (here/'gamma185.txt').read_text().splitlines():
        tag,bit,*row=line.split()
        cert[tag,int(bit)].symmetric_difference_update(equation(*map(int,row)))
    assert len(G[186,11])==2
    for x in G[186,11]:
        assert not any(y[0]<=187 for y in D[x])
    assert not G[185,11] and len(G[187,12])==2 and len(G[186,16])==5
    for tag,t,n,s,i in [('T2',1,185,12,1),('T8',1,185,12,3),
                         ('R1',0,187,12,0),('R2',0,187,12,1)]:
        for j in (0,1,3):
            w={(t,(n,s,i),(186,s,j),0)}
            if tag=='T2' and j==0:w.add('constant')
            assert cert.pop((tag,1<<j))==w
    for i in range(5):
        w={(0,(186,16,i),(185,16,j),0) for j in range(3)}
        assert cert.pop(('R16',1<<i))==w
    assert not cert
    print('PASS primary T at 12 and R at 12 and 16')

def signed():
    d=runpy.run_path(str(base/'compat.py'))
    orig=d['original']
    def stage(path,header,**kwargs):
        assert header==base/'compat.hpp'
        inc=path.parent/'gamma185_driver.hpp'
        inc.write_text('#define check check_compat\n'
                       f'#include "{header}"\n#undef check\n'
                       f'#include "{base}/moore18.hpp"\n'
                       f'#include "{here}/gamma185.hpp"\n'
                       'void check(const Computation& c){check_compat(c);moore18(c);gamma185(c);}\n')
        orig.__globals__['source']=path.parent
        orig(path,inc,**kwargs)
    d['replay'].__globals__['original']=stage
    d['driver']['run']=d['replay']
    d['base']['main'].__globals__['inputs']=d['inputs']
    d['base']['main']()

if __name__=='__main__':
    with TemporaryDirectory() as t:
        primary(Path(t))
    signed()
