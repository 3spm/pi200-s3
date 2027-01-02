"""Replay a Moore lift at stable stem 195, including its comparison at 21."""
import gzip
import json
from collections import defaultdict
from functools import reduce
from operator import xor
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here=Path(__file__).resolve().parent
math=Path.cwd()/'math'
d=math/'75-h'
sys.path[:0]=[str(d),str(math/'32-prime2-dec26-cut37-lemmas')]
from ninth_symmetry import estables as e,prepare
from verify_cut37 import load_s0
st=e.st
changes=e.moore.changes+[(195,20,0,2)]
stems=(166,216)
grades=(13,36)
widths=(23,22,20,18,16,14,12,10,8,6,4,2)

# Suppress readings not independently reproduced from the archive.
# These omissions only relax the system. See czero_data.py.
omit={
    2:{7387,7520,7521,8250,8354,8355,8459,8720,9020,9059,
       9153,9158,9303,9641,10101,10102,10290,10523,10690,10853,
       11018,11383,11703,11982,13098,14422,14569,16055,17191,17491,
       17511,17512,17772},
    3:{7387,7520,8243,8617,9019,9021,9059,9520,9661,11389,
       11949,12542,12543,13332,13439,13641,14569,15121,17212},
}

def data(path):
    return json.loads(gzip.decompress(path.read_bytes()))

def primary():
    S=st.Resolution(st.res/'lin38.res')
    A=st.Algebra(25)
    old=data(d/'lin-bcols.json.gz')
    extra=data(here/'lin-czero.json.gz')
    assert len(old)==1476 and len(extra)==845
    merged={}
    for rows in [old,extra]:
        last=-1
        for serial,k,n,s,i,col in rows:
            assert serial>last and 199<=n<=216 and 13<=s<=36
            last=serial
            assert col==sorted(col) and (s>13 or not col)
            if rows is extra:
                assert all(n+1-r<177 or not 17<=s<=32 for r,_,_ in col)
            merged.setdefault((serial,k,n,s,i),[]).extend(col)
    assert len(merged)==2115 and sum(map(len,merged.values()))==95431
    for (_,k,n,s,i),col in sorted(merged.items()):
        z=(n,s,i)
        assert z not in S.d and i==len(S.rows[n,s])
        assert k==sum(len(S.rows[m,s]) for m in range(n))+i
        for r,j,a in col:
            assert 1<=r<=25 and n+1-r>=166 and (n+1-r,s-1,j) in S.d
            assert 0<a<1<<len(A.base[r])
        S.rows[n,s].append(z)
        S.d[z]={(n+1-r,s-1,j):a for r,j,a in col}
        assert len(col)==len(S.d[z])
    cells=sorted([(n,s,len(row))for (n,s),row in S.rows.items() if row and
                  166<=n<=216 and 13<=s<=36],key=lambda z:(z[1],z[0]))
    assert len(cells)==1222 and sum(n for _,_,n in cells)==5424
    original={(n,s,i,m,j):x for (m,t,j),col in S.d.items()
              if 166<=m<=216 and 14<=t<=36 for (n,s,i),x in col.items()
              if 166<=n and m+1-n<=25}
    edges=e.moore.change(original,changes)
    assert len(edges)==163974 and e.moore.change(edges,reversed(changes))==original
    by=defaultdict(list)
    for (n,s,i,m,j),x in edges.items():by[m,s+1,j].append((n,s,i,x))
    for (m,t,j),col in by.items():
        v=defaultdict(int)
        for n,s,i,x in col:
            for r,b,k,w in by.get((n,s,i),()):
                if m+2-r<=25:
                    v[r,b,k]^=A.mulvec(x,w,m+1-n,n+1-r)
        assert not any(v.values())
    print('PASS 5424 generators, primary square in the changed basis through degree 25',flush=True)
    return S,A,cells,edges

def bit_indices(x):
    while x:
        v=x&-x
        yield v.bit_length()-1
        x-=v

def chart(S):
    D=load_s0()
    b=D['bullets']
    deg=defaultdict(list)
    for i,p in enumerate(b):
        n,s=round(p['x']),round(p['y'])
        if 166<=n<=216 and 13<=s<=36:
            deg[n,s].append(i)
    rep=defaultdict(list)
    for n,s,mon,R in data(here/'lin-czero-e2.json.gz'):
        k=sum(len(S.rows[m,s]) for m in range(n))
        assert len(R)==len(set(R)) and all(k<=i<k+len(S.rows[n,s])for i in R)
        rep[n,s].append((mon,sum(1<<(i-k)for i in R)))
    assert set(rep)==set(deg) and sum(map(len,rep.values()))==5424
    coord={}
    for (n,s),rows in deg.items():
        size=len(S.rows[n,s])
        assert len(rows)==len(rep[n,s])==size
        piv={}
        for i in rows:
            w=0
            for j in b[i]['b']:
                mon,v=rep[n,s][j]
                assert mon==','.join(map(str,D['basis'][b[i]['i0']+j]))
                w^=v
            for m,t,a,z in changes:
                if (n,s)==(m,t) and w>>a&1:w^=1<<z
            coord[i]=w
            while w and w.bit_length() in piv:w^=piv[w.bit_length()]
            assert w
            piv[w.bit_length()]=w
    diffs={r['i']:(r['r'],r['j'])for r in D['diffs']}
    assert len(diffs)==len(D['diffs'])
    def image(i,r,n,s):
        if i in omit[r]:return None
        level=b[i]['l']
        if level<10000-r:return 0
        if i not in diffs:return None
        a,t=diffs[i]
        assert a==r and level==10000-r and all(j in deg[n-1,s+r] for j in t)
        mask=lambda row:sum(1<<k for k in row)
        assert reduce(xor,(mask(b[j]['b']) for j in t),0)==mask(b[i]['d'])
        return reduce(xor,(coord[j] for j in t),0)
    second=[];third=[];incoming={};free=1
    for n in range(167,217):
        for s in range(13,35):
            nx=len(S.rows[n,s])
            ny=len(S.rows[n-1,s+2])
            if not nx or not ny:
                incoming[n,s]=[]
                continue
            piv={};known=True;im=[]
            for i in deg[n,s]:
                w=coord[i]
                out=image(i,2,n,s)
                if out is None:
                    known=False
                    terms={(free+j,j)for j in range(ny)}
                    free+=ny
                else:
                    if out:im.append(out)
                    terms={(0,j) for j in bit_indices(out)}
                while w:
                    j=w.bit_length()-1
                    if j not in piv:
                        piv[j]=(w,terms)
                        break
                    w^=piv[j][0]
                    terms=terms^piv[j][1]
                assert w
            if known:incoming[n,s]=im
            for j in range(nx):
                w=1<<j
                v=defaultdict(int)
                while w:
                    a,p=piv[w.bit_length()-1]
                    w^=a
                    for k,t in p:v[k]^=1<<t
                col=[z for k,t in v.items()if t for z in [k,t]]
                second.append([n,s,j,len(col)//2,*col])
    for n in range(167,217):
        for s in range(13,34):
            if (n,s+1) not in incoming or not S.rows[n-1,s+3]:continue
            im=incoming[n,s+1]
            for i in deg[n,s]:
                if b[i]['l']>=9998:continue
                if i in omit[2]:continue
                out=image(i,3,n,s)
                if out is None:continue
                third.append([n,s,coord[i],*([1,0,out] if out else [0]),len(im),*im])
    assert (len(second),len(third),free)==(4871,1941,3151)
    print('PASS Lin coordinates, 4871 second columns, 1941 third inputs with full boundary freedom',flush=True)
    return second+[[-1]]+third+[[-1]]

def write(path):
    S,A,cells,edges=primary()
    charts=chart(S)
    with path.open('w')as f:
        st.tables(f,A)
        print(len(cells),file=f)
        for r in cells:print(*r,file=f)
        print(len(edges),file=f)
        for k in sorted(edges,key=lambda k:(k[1],k[3],k[4],k[0],k[2])):
            print(*k,edges[k],file=f)
        for r in charts:print(*r,file=f)

def solver(t):
    prepare(t)
    def edit(file,changes):
        path=t/file
        code=path.read_text()
        for orig,new in changes:
            assert code.count(orig)==1,orig
            code=code.replace(orig,new)
        path.write_text(code)
    # No change to the signed relations or to the endpoint margins.
    # Limit optional coordinate choices, flatten pivots, use short aliases.
    edit('tower.hpp',[('n<=204 &&','n<=right_stem &&')])
    edit('linear.hpp',[('shorter.size()>16','shorter.size()>2')])
    edit('secondary.hpp',[
        ('d<=width; ++d) {','d<=min(width,19); ++d) {'),
        ('if (coordinates.add(row)) zero.insert(key);',
         'if (coordinates.add(row)) zero.insert(key);\n            if(d==12||d==14)coordinates.flatten();'),
        ('d<=width+1; ++d)','d<=width+1; ++d){'),
        ('#ifndef PI200_WINDOW\n        if (!diff)',
         '            if(d>=12)equations.flatten();\n        }\n#ifndef PI200_WINDOW\n        if (!diff)')])
    edit('test.cpp',[
        ('g==3 ? 500 : g==4 ? 70 : g==5 ? 30 : 12','g==3 ? 160 : g==4 ? 20 : g==5 ? 8 : 4'),
        ('d<=width[g]; ++d) {','d<=min(width[g],19); ++d) {'),
        ('if (independent.add(row)) equations.add({key});',
         'if (independent.add(row)) equations.add({key});\n            if(d==12||d==14)independent.flatten();'),
        ('d<=width[g]+1; ++d)','d<=width[g]+1; ++d){'),
        ('        cout << "Span ', '            if(d>=12 && (d%3==0||d==width[g]+1))equations.flatten();\n        }\n        cout << "Span '),
        ('        // Solve for the new operation.', '        equations.flatten();\n        // Solve for the new operation.')])
    src=(math/'66-hidden19/sigma_common.hpp').read_text()
    src+='#define STABLE_INPUT19\n'
    src+=(d/'input19.hpp').read_text().replace('#include "sigma_common.hpp"','').replace('void check(', 'void change_of_placement(')
    exp=(d/'a28value13.hpp').read_text().split('void run(')[0]
    exp=exp[:exp.rfind('};')+2].replace('assert(max_gap==9);','assert(max_gap==12);')
    src+=exp+'\n}\n'+(here/'czero.hpp').read_text()
    (t/'check.hpp').write_text(src)

def main():
    with TemporaryDirectory() as td:
        t=Path(td)
        solver(t)
        write(t/'input')
        st.run(t/'input',t/'check.hpp',stems=stems,grades=grades,widths=widths,
               max_gap=12,extended=True,charts=True,limit=25)

if __name__=='__main__': main()
