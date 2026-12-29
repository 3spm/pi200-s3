"""The first hidden R coefficient on X13 units 4 and 16. Run from the repository root."""
from pathlib import Path
import gzip,json,sys
import tempfile,subprocess
from collections import Counter
here=Path(__file__).resolve().parent
math=Path('math').resolve()
sys.path.insert(0,str(math/'75-h'))
import mixed_low as m
if not __debug__:
    raise RuntimeError('Keep assertions enabled')
F=m.v23.upper.compare()[1]

def columns(stems,grades):
    (lo,hi),(a,b)=stems,grades
    assert 182<=lo<hi<=209 and 11<=a<b<=22
    raw=json.loads(gzip.decompress((math/'45-no15/primary.json.gz').read_bytes()))
    def pure(k):
        return [(n,s+k,i,[(d,j,c) for d,j,c in terms if d<=21 and n+1-d>=lo and s+k>a])
                for n,s,i,terms in raw if lo<=n<=hi and a<=s+k<=b]
    return pure(0),pure(2)

def run(stems=(188,204),grades=(11,18),widths=(13,12,10)):
    (lo,hi),(a,b)=stems,grades
    U,S=columns(stems,grades)
    N=Counter((n,s) for n,s,i,col in U)
    T=Counter((n,s) for n,s,i,col in S)
    cells=U+[(n,s,i+N[n,s],[(d,j+N[n+1-d,s-1],q) for d,j,q in col])
             for n,s,i,col in S]
    cells.sort(key=lambda x:(x[1],x[0],x[2]))
    chart=(math/'45-no15/ordinary.txt').read_text().split('\n-1')[0].splitlines()
    known={}
    for line in chart:
        n,s,i,r,*terms=map(int,line.split())
        assert len(terms)==2*r and all(k<1000000 for k in terms[::2])
        k={}
        for z,u in zip(terms[::2],terms[1::2]):
            if z in (5,6): continue
            if z==2: z=0
            k[z]=k.get(z,0)^u
        known[n,s,i]={z:u for z,u in k.items()if u}
    second=[]
    free={}
    for n,s,i,_ in cells:
        if not lo<n<=hi or s>b-2:
            continue
        k=int(i>=N[n,s])
        col=known.get((n,s-2*k,i-k*N[n,s]))
        shift=k*N[n-1,s+2]
        if col is None:
            if k:continue
            col={1000000+len(second)*100+j:1<<j for j in range(N[n-1,s+2])}
        col={l:v<<shift for l,v in col.items()}
        for j in range((1-k)*T[n-1,s+2]):
            v=F[n,s,j,i]
            while v:
                u=v&-v
                z=u.bit_length()-1
                key=0 if z==0 else free.setdefault(z,len(free)+2000000)
                col[key]=col.get(key,0) ^ (1<<(j+N[n-1,s+2]))
                v^=u
        row=[n,s,i,len(col),*(q for t in col.items() for q in t)]
        second.append(' '.join(map(str,row)))
    print(len(free),'free comparison coefficients',len(cells),'cells',flush=True)
    ordinary=m.ordinary
    ordinary.stems,ordinary.grades=stems,grades
    with tempfile.TemporaryDirectory() as td:
        tmp=Path(td)
        with (tmp/'inputs').open('w') as f:
            alg=ordinary.Algebra(22)
            m.tables(f,alg)
            ordinary.primary(f,cells,alg,charts='\n'.join(second)+'\n-1\n-1\n')
            for n,s,i,col in cells:
                print(int(i>=N[n,s]),file=f)
        (tmp/'window.hpp').write_text(f"""
constexpr int left_stem={lo},right_stem={hi}, first_grade={a},last_grade={b};
constexpr int max_gap={len(widths)}, secondary_width={widths[0]}, keep_width={widths[1]};
constexpr int band_width[max_gap+1]={{0,21,{','.join(map(str,widths[1:]))}}};
""")
        m.patch(tmp)
        (tmp/'probe.hpp').write_text((here/'a28mixed14.hpp').read_text())
        subprocess.run(['c++','-std=c++20','-O2','-DPI200_WINDOW','-DPI200_EXTENDED',
                        f'-DPI200_CHECK="{tmp}/probe.hpp"','-I',tmp,tmp/'test.cpp',
                        '-o',tmp/'test'],check=True)
        with (tmp/'inputs').open() as f:
            subprocess.run([tmp/'test'],stdin=f,cwd=tmp,check=True)
if __name__=='__main__':
    run()
