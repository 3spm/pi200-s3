"""Stable Hopf comparison with two extra stages in the fibre tower."""
from collections import Counter
from pathlib import Path
import gzip
import json
import subprocess
import sys
from tempfile import TemporaryDirectory
if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
math = here.parent
sys.path.insert(0, str(math/'41-incoming37'))
import v23
import verify as ordinary
from high_driver import tables


def compare(tmp):
    """Primary σH through degree 12, extended in the strips of v23."""
    src,wide,alg,out = (tmp/k for k in ("source","wide","alg","comparison"))
    v23.upper.resolution(src)
    v23.widen(src,wide)
    v23.table(alg,16)
    cc = v23.j34.comparison()
    for old,new in [
            ('ceilingN=200; ceilingS=34','ceilingN=202; ceilingS=31'),
            ('M==12','M==16'),
            ('if(x.n-d<3)return;',
             'if(x.n-d<3||(d>=12&&(x.n-d<183||x.s<10)))return;'),
            ('d<=M;++d)feed(i,d);',
             'd<=M;++d)if(d<=12||(Q[i].n+1-d>=183&&Q[i].s>=11))feed(i,d);')]:
        assert cc.count(old)==1
        cc=cc.replace(old,new)
    subprocess.run([v23.build(cc,tmp),alg,wide,v23.data/'lin38.res',out,'1'],
                   check=True)
    return v23.upper.comparison.read(out)


def columns(stems,grades,moore=False):
    (lo,hi),(a,b)=stems,grades
    if moore:
        assert 163<=lo<hi<=201 and 9<=a<b<=20
    else:
        assert 183<=lo<hi<=202 and 9<=a<b<=28
    folder='69-incoming' if moore else '45-no15'
    raw=json.loads(gzip.decompress((math/folder/'primary.json.gz').read_bytes()))
    if b>22:
        extra=json.loads(gzip.decompress((math/'44-doubling/primary28.json.gz').read_bytes()))
        def shared(rows):
            return {(n,s,i):sorted((d,j,c) for d,j,c in terms
                                   if n+1-d>=lo and d<=21)
                    for n,s,i,terms in rows if lo<=n<=hi and 19<=s<=22}
        assert shared(raw)==shared(extra)
        raw.extend(r for r in extra if r[1]>=23)
    U=[(n,s,i,[(d,j,c) for d,j,c in terms if d<=21 and n+1-d>=lo and s>a])
       for n,s,i,terms in raw if lo<=n<=hi and a<=s<=b]
    shift=3 if moore else 4
    _,ids,L=v23.rows(v23.data/('q198.res' if moore else 'lin38.res'))
    S=[]
    for (n,t,i),col in L.items():
        if not (lo<=n+shift<=hi and a<=t+3<=b):
            continue
        terms=[]
        for k,c in col.items():
            m,r,j=ids[k]
            assert r+1==t and n>=m
            if m+shift>=lo and t+3>a and n+1-m<=21:
                terms.append((n+1-m,j,c))
        S.append((n+shift,t+3,i,terms))
    return U,S


def build(tmp,stems,grades,widths,F,moore=False):
    (lo,hi),(a,b)=stems,grades
    U,S=columns(stems,grades,moore)
    N=Counter((n,s) for n,s,i,col in U)
    T=Counter((n,s) for n,s,i,col in S)
    # In each group put the ordinary cells first, preserving both orders.
    cells=U+[(n,s,i+N[n,s],[(d,j+N[n+1-d,s-1],q) for d,j,q in col])
             for n,s,i,col in S]
    cells.sort(key=lambda x:(x[1],x[0],x[2]))
    folder='69-incoming' if moore else '45-no15'
    chart=(math/folder/'ordinary.txt').read_text().split('\n-1')[0].splitlines()
    known={}
    for line in chart:
        n,s,i,r,*terms=map(int,line.split())
        assert len(terms)==2*r and all(k<1000000 for k in terms[::2])
        if lo<n<=hi and a<=s<=b-2:
            known[n,s,i]=dict(zip(terms[::2],terms[1::2]))
    second=[]
    free={}
    for n,s,i,_ in U:
        if not lo<n<=hi or s>b-2:
            continue
        col=known.get((n,s,i))
        if col is None:
            # The ordinary second column is unrestricted away from §45.
            col={1000000+len(second)*100+j:1<<j for j in range(N[n-1,s+2])}
        for j in range(T[n-1,s+2]):
            if moore and (n,s,j,i) not in F:
                # Each omitted comparison entry remains independent.
                key=3000000+len(second)*100+j
                assert j<100
                col[key]=1<<(j+N[n-1,s+2])
                continue
            v=F[n,s,j,i]
            while v:
                u=v&-v
                k=u.bit_length()-1
                key=0 if k==0 else free.setdefault(k,len(free)+2000000)
                col[key]=col.get(key,0) ^ (1<<(j+N[n-1,s+2]))
                v^=u
        row=[n,s,i,len(col),*(q for t in col.items() for q in t)]
        second.append(' '.join(map(str,row)))
    print(len(free),'free comparison coefficients',flush=True)
    ordinary.stems,ordinary.grades=stems,grades
    with (tmp/'inputs').open('w') as f:
        alg=ordinary.Algebra(22)
        tables(f,alg)
        # Do not prescribe third columns or stable second columns.
        ordinary.primary(f,cells,alg,charts='\n'.join(second)+'\n-1\n-1\n')
        for n,s,i,col in cells:
            print(int(i>=N[n,s]),file=f)
    (tmp/'window.hpp').write_text(f"""
constexpr int left_stem={lo},right_stem={hi}, first_grade={a},last_grade={b};
constexpr int max_gap={len(widths)}, secondary_width={widths[0]}, keep_width={widths[1]};
constexpr int band_width[max_gap+1]={{0,21,{','.join(map(str,widths[1:]))}}};
""")


def patch(tmp):
    """Retain only triangular equations and changes. Keep ordinary indexing."""
    def rewrite(name,changes):
        text=(math/'33-secondary'/name).read_text()
        for old,new in changes:
            assert text.count(old)==1,(old,text.count(old))
            text=text.replace(old,new)
        (tmp/name).write_text(text)
    rewrite('tower.hpp',[
        ('struct Primary {','struct Primary {\n    int stable[8192]={};\n'
                           '    int nn[right_stem+1][last_grade+1]={};'),
        ('for (int y : group[m][s+g]) visit(x,y);',
         'for (int y : group[m][s+g]) if(stable[x]<=stable[y]) visit(x,y);')
    ])
    rewrite('test.cpp',[
        ('    cin >> ws;', '''    for(int i=0;i<int(P.cells.size());i++){
        cin>>P.stable[i]; auto u=P.cells[i];
        if(!P.stable[i])++P.nn[u.n][u.s];
    }
    cin >> ws;'''),
        ('    assert(P.second.empty() && P.third.empty());',
         '    assert(!P.second.empty() && P.third.empty());')
    ])
    rewrite('secondary.hpp',[])
    rewrite('linear.hpp',[])


def run(inc,stems=(185,202),grades=(9,22),widths=(13,12,10,8),moore=False):
    with TemporaryDirectory() as d:
        tmp=Path(d)
        F=(v23.upper.comparison.read(v23.data/'cmp44w14.txt')
           if moore else compare(tmp))
        build(tmp,stems,grades,widths,F,moore)
        patch(tmp)
        subprocess.run(['c++','-std=c++20','-O2','-DPI200_WINDOW','-DPI200_EXTENDED',
                        f'-DPI200_CHECK="{inc.resolve()}"','-I',tmp,tmp/'test.cpp',
                        '-o',tmp/'test'],check=True)
        with (tmp/'inputs').open() as f:
            subprocess.run([tmp/'test'],stdin=f,cwd=tmp,check=True)


if __name__=='__main__':
    run(here/'mixed_low.hpp')
