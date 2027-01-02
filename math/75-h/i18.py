"""Certify the incoming line at 18. Run from the repository root."""
import argparse
import gzip
import json
import os
import runpy
from collections import defaultdict
from functools import cache
from pathlib import Path

if not __debug__:
    raise RuntimeError("Enable assertions")
here=Path(__file__).resolve().parent
base=Path("math/75-h").resolve()
math=base.parent
lo,hi,first,last,limit=160,214,9,18,35

def columns(A, p, check_dg):
    def read(path):
        return json.loads(gzip.decompress(path.read_bytes()))
    old=read(math/'71-unit2/primary.json.gz')
    extra={(n,s,i):r for n,s,i,r in read(here/'i18extra.json.gz')}
    assert len(extra)==760 and sum(map(len,extra.values()))==14092
    data=[]
    for n,s,i,col in old:
        if not (lo<=n<=hi and first<=s<=last):
            continue
        row=[t for t in col if s>first and n+1-t[0]>=lo]
        assert all(1<=d<=27 for d,j,v in row)
        add=extra.pop((n,s,i),[])
        assert all(28<=d<=limit for d,j,v in add)
        data.append([n,s,i,sorted(row+add)])
    assert not extra and len(data)==1416 and sum(len(r) for n,s,i,r in data)==58040
    if check_dg:
        raw=[[n,s,i,sorted(r) if s>first else []] for n,s,i,r in
             p.recover(check_dg,A,first=first-1,last=last,limit=limit,bottom=lo) if n<=hi]
        assert raw==data
        print("PASS extended primary input reproduced from compact resolution",flush=True)
    # Apply the same changes as compat.py, omitting changes above grade 18.
    chi=runpy.run_path(str(math/'67-chi/replay.py'))
    moves=[m for m in chi['changes'] if m[1]<=last]+[(186,14,1,3)]
    change=chi['change']
    basis,chart=change(data,'-1 -1\n',*moves)
    assert change(basis,chart,*reversed(moves))==(data,chart)
    original=runpy.run_path(str(base/'compat.py'))['inputs']()[0]
    small=[[n,s,i,[t for t in r if t[0]<=27 and n+1-t[0]>=173]]
           for n,s,i,r in basis if n>=173]
    assert small==[x for x in original if x[1]<=last]
    p.stems=(lo,hi)
    p.grades=(first,last)
    with open(os.devnull,'w') as null:
        p.primary(null,basis,A,limit=limit)
    return basis

def secondary(directory):
    p=runpy.run_path(str(math/'69-incoming/replay.py'))['primary']
    A=p.Algebra(limit)
    I=defaultdict(dict)
    O=defaultdict(dict)
    cells=set()
    for n,s,i,r in columns(A,p,directory):
        y=n,s,i
        cells.add(y)
        for d,j,v in r:
            x=n+1-d,s-1,j
            assert x in cells and x not in I[y]
            I[y][x]=O[x][y]=v
    def deg(x,y):
        return y[0]-x[0]+1
    @cache
    def section(x,z):
        terms=[]
        for w,u in I[z].items():
            if w in O[x]:
                terms.extend((a,b) for a in A.vec(u,deg(w,z))
                             for b in A.vec(O[x][w],deg(x,w)))
        return A.secprod(terms,deg(x,z)+1)
    @cache
    def correction(x,y):
        ans=0
        for z,u in I[y].items():
            if z[0]>=x[0]:
                for a in A.vec(u,deg(z,y)):
                    ans ^= A.obstruction(a,section(x,z))
        return ans
    # Aggregate the selected output coordinates for each pair of endpoints.
    equations=defaultdict(int)
    proof=(here/'i18.txt').read_text().splitlines()
    assert proof and len(proof)==len(set(proof))
    for line in proof:
        n,s,i,m,t,j,k=map(int,line.split())
        x,y=(n,s,i),(m,t,j)
        d=deg(x,y)+1
        assert x in cells and y in cells and t==s+3
        assert n>lo and m<hi and 1<=d<limit and 0<=k<len(A.base[d])
        assert not equations[x,y]>>k&1
        equations[x,y] ^= 1<<k
    # Evaluate P V + V P, including all entries even if their interval
    # has height two. The right side uses carries on the whole path sum.
    rhs=0
    lhs=set()
    for (x,y),mask in equations.items():
        d=deg(x,y)+1
        rhs^=(correction(x,y)&mask).bit_count()&1
        for z,u in I[y].items():
            e=deg(x,z)
            if e<0:
                continue
            for k in range(len(A.base[e])):
                if (A.mulvec(u,1<<k,d-e,e)&mask).bit_count()&1:
                    lhs.symmetric_difference_update([(x,z,k)])
        for z,u in O[x].items():
            e=deg(z,y)
            if e<0:
                continue
            for k in range(len(A.base[e])):
                if (A.mulvec(1<<k,u,e,d-e)&mask).bit_count()&1:
                    lhs.symmetric_difference_update([(z,y,k)])
    print("Certificate",len(proof),"equations,",len(equations),"endpoint pairs,",
          len(lhs),"secondary entries, right side",rhs,flush=True)
    assert (len(proof),len(equations),len(lhs),rhs)==(5965,2828,7289,1)
    assert {(x,y,k) for x,y,k in lhs if min(x[0],y[0])<173}=={((167,12,0),(166,14,1),0)}
    return lhs,rhs

def signed(lhs,rhs):
    # This ordinary second column is q_2 times the second unit. No basis
    # move changes its input or output. Section 57 proves q_2 = 1.
    q=((167,12,0),(166,14,1),0)
    chart=(math/'71-unit2/ordinary.txt').read_text().split('-1\n')[0].splitlines()
    assert [line for line in chart if line.startswith('167 12 0 ')]==['167 12 0 1 2 2']
    assert q in lhs and rhs==1
    terms=sorted(lhs-{q})
    assert all(x[0]>=173 and y[0]>=173 for x,y,k in terms)
    d=runpy.run_path(str(base/'compat.py'))
    original=d['original']
    def replay(path,header,**kwargs):
        assert header==base/'compat.hpp'
        inc=path.parent/'incoming18.hpp'
        entries=',\n'.join('{'+','.join(map(str,(*x,*y,k)))+'}' for x,y,k in terms)
        inc.write_text('#define check check_compat\n'
                       f'#include "{header}"\n#undef check\n'
                       'const vector<array<int,7>> residual{\n'+entries+'};\n'
                       f'#include "{here}/i18.hpp"\n'
                       'void check(const Computation& c){check_compat(c);incoming18(c);}\n')
        original.__globals__['source']=path.parent
        original(path,inc,**kwargs)
    d['replay'].__globals__['original']=replay
    d['driver']['run']=d['replay']
    d['base']['main'].__globals__['inputs']=d['inputs']
    d['base']['main']()
    print('PASS Q = 0 and A2 + A3 = 1, hence i18 = 1',flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--from-dg',type=Path)
    parser.add_argument('--secondary',action='store_true')
    args=parser.parse_args()
    lhs,rhs=secondary(args.from_dg)
    if not args.secondary:
        signed(lhs,rhs)
