"""Replay the ordinary and stable comparisons for the filtration-13 sources."""
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse
import gzip
import json
import runpy
import subprocess
import sys
if not __debug__:
    raise RuntimeError('Keep assertions enabled')

here=Path(__file__).resolve().parent
math=Path('math').resolve()
sys.path.insert(0,str(math/'75-h'))
import v23
driver=runpy.run_path(str(math/'54-grade23/replay.py'))
special=runpy.run_path(str(math/'69-incoming/replay.py'))['specialize']
p=driver['primary']

def primary():
    dim,r=v23.upper.compare()
    def test(n,s,i,value):
        assert i.bit_length()<=dim[n,s] and value.bit_length()<=dim[n-1,s]
        for j in range(dim[n-1,s]):
            v=0
            for k in range(dim[n,s]):
                if (i>>k)&1:v^=r[n,s,j,k]
            assert v==((value>>j)&1)
    for i,v in [(1,13),(32,16),(38,20),(20,0),(4,0)]:
        test(200,13,i,v)
    for i,v in [(2,1),(4,0),(8,0)]:
        test(185,12,i,v)
    test(185,14,25,9)
    test(185,15,1,0)
    for i in [1,2,4,8,16]:test(185,16,i,128 if i==16 else 0)
    for i in [1,2,4,8]:test(200,16,i,256 if i==8 else 0)
    test(184,22,1,0)
    assert dim[187,24]==2 and all(r[187,24,1,i]==0 for i in (0,1))
    assert not dim[185,11]
    print('PASS R on the ordinary inputs and the nu test',flush=True)
    def primary_col(n,s,m):
        D=[0]*dim[n,s]
        cols=driver['read_columns'](math/('45-no15' if s<20 else '70-grade21'),'')
        outs=[(i,b)for a,u,i,b in cols if (a,u)==(m,s+1)]
        assert len(outs)==dim[m,s+1]
        for j,b in outs:
            for d,i,v in b:
                if n+d-1==m:D[i]^=(v&1)<<j
        return D
    assert primary_col(200,11,207)==[0] and primary_col(199,13,206)==[1,0,0,1,0]
    assert primary_col(184,12,199)==[20,0] and primary_col(184,13,199)==[26,96,4,80,0]
    assert primary_col(185,12,192)==[1,2,4,8,0] and primary_col(192,13,199)==[4,8,16,64,0]
    assert primary_col(185,17,192)[3]==320 and primary_col(192,18,199)==[8]+[0]*8
    assert primary_col(184,22,187)[0]==0 and primary_col(183,23,186)==[2,0,0,0]
    assert primary_col(182,23,183)[1]==4
    assert primary_col(181,27,182)[2]==0 and not any(primary_col(196,27,196))
    assert primary_col(182,23,197)[1]==primary_col(181,27,196)[2]==0
    assert primary_col(182,23,189)[1]==0 and not any(primary_col(189,25,196))
    assert not any(primary_col(184,21,191)) and not any(primary_col(184,25,191))
    assert all(v&12==0 for v in primary_col(191,27,198))
    assert not any(primary_col(183,27,183)) and not any(primary_col(183,27,198))
    assert primary_col(184,22,191)==[0,8,0,0,0]
    assert dim[191,25]==4 and dim[191,26]==2
    cols=driver['read_columns'](math/'70-grade21','')
    assert [(1<<i,v) for n,s,i,b in cols if (n,s)==(183,28)
            for d,k,v in b if d==3 and k==2]==[(8,2)]
    for i,v in [(2,0),(3,4008)]:
        row,=[b for n,s,j,b in cols if (n,s,j)==(198,28,i)]
        assert [q for d,k,q in row if d==18 and k==2]==([v] if v else [])
        assert not any(d==3 for d,k,q in row)
    A=p.Algebra(18)
    f=0
    for d,i,j in [(5,0,0),(5,0,1),(5,1,1),(5,4,0),(6,0,2),(8,2,0)]:
        f^=A.mul(A.base[18-d][i],A.base[d][j])
    assert f==4008
    second,third,_=(math/'45-no15/ordinary.txt').read_text().split('-1\n')
    assert '200 11 0 3 0 16 7 1 8 12' in second.splitlines()
    assert '184 13 5 2 1011 9 1012 9 0' in third.splitlines()
    assert [q for q in second.splitlines() if q.startswith('184 13 ')]==[
            f'184 13 {i} '+('1 0 12' if i in (0,2) else '0')for i in range(5)]
    assert '185 12 1 1 1155 8 0' in third.splitlines()
    assert '185 12 2 1 1158 8 0' in third.splitlines()
    assert '186 13 0 0' in second.splitlines()
    assert '186 13 1 3 0 16 1250 2 1251 4 1 8' in third.splitlines()
    assert '200 14 6 1 0 256' in second.splitlines()
    for k in [4,8,16]:assert f'185 12 {k} 0 0' in third.splitlines()
    second,third,_=(math/'70-grade21/ordinary.txt').read_text().split('-1\n')
    for i in range(dim[187,22]):assert f'187 22 {i} 0' in second.splitlines()
    print('PASS ordinary products, second and third entries, and the degree-18 factorization',flush=True)
    with TemporaryDirectory() as td:
        src,alg,out=(Path(td)/n for n in ('res','alg','out'))
        v23.upper.resolution(src)
        v23.table(alg,12)
        c=v23.j34.comparison().replace('ceilingN=200; ceilingS=34','ceilingN=201; ceilingS=22')
        subprocess.run([v23.build(c,Path(td)),alg,src,v23.data/'lin38.res',out,'1'],check=True)
        a=v23.upper.comparison.read(out)
        _,labels,_=v23.rows(v23.data/'lin38.res')
        n=sum((k,s)==(179,18)for k,s,i in labels)
        assert n==5
        for j in range(n):
            assert a[184,19,j,3]==int(j==4)
    print('PASS stabilized Hopf value on U(184,19)[8]',flush=True)

def stable():
    import moore
    st=moore.st
    st.stems=(169,198)
    st.grades=(7,20)
    widths=(16,15,13,11,9)
    with TemporaryDirectory() as td:
        path=Path(td)/'stable'
        with path.open('w') as f:
            st.tables(f,st.Algebra(22))
            st.primary(f,st.Resolution(st.res/'lin38.res'))
        st.run(path,here/'a28r13.hpp',stems=st.stems,grades=st.grades,widths=widths,max_gap=len(widths),extended=True)

def ordinary(window):
    if window in ('small','late'):
        small=window=='small'
        lo,hi=p.stems=(179,202) if small else (174,204)
        first,last=p.grades=(9,21) if small else (20,31)
        widths=(18,17,15,13,11) if small else (19,18,16,14,12)
        folder=math/('71-unit2' if small else '70-grade21')
        columns=[[n,s,i,sorted(t for t in col if t[0]<=21 and s>first and n+1-t[0]>=lo)]
                 for n,s,i,col in driver['read_columns'](folder,'') if lo<=n<=hi and first<=s<=last]
        columns.sort(key=lambda c:(c[1],c[0],c[2]))
        book=(folder/'ordinary.txt').read_text()
        charts=''.join(''.join(line+'\n'for line in sec.splitlines()
                             if lo<int(line.split()[0])<=hi and first<=int(line.split()[1])<=last-g)+'-1\n'
                     for g,sec in enumerate(book.split('-1\n')[:2],2))
        if small:
            charts=special(charts,counts=tuple(len(x.splitlines())for x in charts.split('-1\n')[:2]))
            assert charts.count('\n185 12 2 1 1158 8 0\n')==1
            charts=charts.replace('\n185 12 2 1 1158 8 0\n','\n185 12 2 0 0\n')
    else:
        p.stems=(183,202)
        p.grades=(15,28)
        widths=(17,16,14,12,10,8,6)
        columns,charts=driver['combined']()
        charts=special(charts,counts=tuple(len(x.splitlines())for x in charts.split('-1\n')[:2]))
    with TemporaryDirectory() as td:
        path=Path(td)/'input'
        A=p.Algebra(22)
        with path.open('w')as f:
            driver['tables'](f,A)
            p.primary(f,columns,A,charts=charts,limit=21)
        driver['run'](path,here/'a28r13.hpp',stems=p.stems,grades=p.grades,widths=widths,max_gap=len(widths),
                      extended=True,charts=True,limit=21,stage_equations=math/'67-chi/refine.hpp')

if __name__=='__main__':
    args=argparse.ArgumentParser(description=__doc__)
    args.add_argument('--window',choices=('primary','stable','small','early','late'))
    w=args.parse_args().window
    if w in (None,'primary'):primary()
    if w in (None,'stable'):stable()
    for window in ('small','early','late'):
        if w in (None,window):ordinary(window)
