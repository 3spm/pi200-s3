"""Signed Hopf projection and all low calibrations from grades 19 and 20."""
from pathlib import Path
from tempfile import TemporaryDirectory
import gzip
import inspect
import json
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here=Path(__file__).resolve().parent
base=Path.cwd()/'math'/'75-h'
sys.path.insert(0,str(base))
import mixed_low as m

def ordinary(lo,hi,a,b):
    U={}
    for name in ['45-no15/primary','44-doubling/primary28','70-grade21/primary']:
        raw=json.loads(gzip.decompress((base.parent/(name+'.json.gz')).read_bytes()))
        for n,s,i,col in raw:
            if not(lo<=n<=hi and a<=s<=b):continue
            if s==20 and '70-' in name:continue
            if s==18 and a<18 and '44-' in name:continue
            v=sorted((d,j,c)for d,j,c in col if s>a and d<=21 and n+1-d>=lo)
            assert U.setdefault((n,s,i),v)==v
    return [(*k,U[k])for k in sorted(U)]

def chart():
    known={}
    for name in ['45-no15/ordinary','44-doubling/ordinary28','70-grade21/ordinary']:
        for line in (base.parent/(name+'.txt')).read_text().split('\n-1')[0].splitlines():
            n,s,i,r,*terms=map(int,line.split())
            if r and (r!=1 or terms[0]!=0):continue
            assert len(terms)==2*r
            v=terms[1] if r else 0
            assert known.setdefault((n,s,i),v)==v
    return known

def columns(stems,grades,moore=False):
    (lo,hi),(a,b)=stems,grades
    assert not moore and (lo,hi,a,b)==(183,202,17,30)
    U=ordinary(lo,hi,a,b)
    _,ids,L=m.v23.rows(m.v23.data/'lin38.res')
    T=[(n+4,s+3,i,[(n+1-ids[k][0],ids[k][2],x)for k,x in col.items()
                  if ids[k][0]+4>=lo and s+3>a and n+1-ids[k][0]<=21])
       for (n,s,i),col in L.items()if lo<=n+4<=hi and a<=s+3<=b]
    return U,T

def driver(cols):
    text=inspect.getsource(m.build)
    for before,after in [
        ('if moore and (n,s,j,i) not in F:', 'if (n,s,j,i) not in F:'),
        ('    second=[]','''    for (n,s,i),v in supplemental().items():
        if lo<n<=hi and a<=s<=b-2 and (n,s,i) not in known:
            known[n,s,i]={0:v} if v else {}
    second=[]''')]:
        assert text.count(before)==1
        text=text.replace(before,after)
    ns=m.__dict__.copy()
    ns.update(columns=cols,supplemental=chart)
    exec(text,ns)
    return ns['build']

def run(inc,cols,stems,grades,widths):
    with TemporaryDirectory()as td:
        tmp=Path(td)
        F=m.compare(tmp)
        driver(cols)(tmp,stems,grades,widths,F,False)
        m.patch(tmp)
        for name,edits in {
                'test.cpp':[('s.solve(true,l);',''),
                            ('for (int p=0; p<=max_gap-2; ++p) {','for (int p=0; p==0; ++p) {'),
                            ('if (h==1) p=0;','p=0;'),
                            ('for (int p=0; p<=max_gap-g; ++p) stage(g,p);','stage(g,0);')],
                'tower.hpp':[('n<=204 &&','n<=right_stem &&')]}.items():
            p=tmp/name
            text=p.read_text()
            for before,after in edits:
                assert text.count(before)==1
                text=text.replace(before,after)
            p.write_text(text)
        subprocess.run(['c++','-std=c++20','-O3','-DPI200_WINDOW','-DPI200_EXTENDED',
                        f'-DPI200_CHECK="{inc}"','-I',tmp,'-I',base.parent/'66-hidden19',
                        tmp/'test.cpp','-o',tmp/'test'],check=True)
        with (tmp/'inputs').open()as f:
            subprocess.run([tmp/'test'],stdin=f,cwd=tmp,check=True)

if __name__=='__main__':
    run(here/'fz20.hpp',columns,(183,202),(17,30),(17,16,14,12,10,8,6,4))
