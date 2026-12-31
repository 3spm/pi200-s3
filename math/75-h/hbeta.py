"""Verify the mixed projection at S(196,25)[2] from B[22,28]."""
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
base=here if (here/'mixed_low.py').is_file() else here.parents[1]/'parent/ledger/math/75-h'
sys.path.insert(0,str(base))
import mixed_low as m
import estables

def columns(stems,grades,moore=False):
    (lo,hi),(a,b)=stems,grades
    assert not moore and (lo,hi,a,b)==(187,206,20,32)
    def ordinary(src):
        raw=json.loads(gzip.decompress((base.parent/(src+'.json.gz')).read_bytes()))
        return {(n,s,i):sorted((d,j,c)for d,j,c in terms if d<=21 and n+1-d>=lo and s>a)
                for n,s,i,terms in raw if lo<=n<=hi and a<=s<=b}
    U=ordinary('70-grade21/primary')
    assert U==ordinary('44-doubling/primary28')
    S=estables.load()
    T=[(n+4,s+3,i,[(n+1-m,j,z)for (m,t,j),z in d.items()if m+4>=lo and s+3>a and n+1-m<=21])
       for (n,s,i),d in S.d.items()if lo<=n+4<=hi and a<=s+3<=b]
    assert len(U)==1129 and len(T)==1099
    return [(*k,U[k])for k in sorted(U)],T

def driver():
    text=inspect.getsource(m.build)
    for before,after in [
            ("folder='69-incoming' if moore else '45-no15'","folder='70-grade21'"),
            ('if moore and (n,s,j,i) not in F:', 'if (n,s,j,i) not in F:')]:
        assert text.count(before)==1
        text=text.replace(before,after)
    ns=m.__dict__.copy()
    ns['columns']=columns
    exec(text,ns)
    return ns['build']

def run():
    stems,grades=(187,206),(20,32)
    widths=(15,14,12,10,8,6,4,2)
    with TemporaryDirectory()as td:
        tmp=Path(td)
        F=m.compare(tmp)
        driver()(tmp,stems,grades,widths,F,False)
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
        inc=here/'hbeta.hpp'
        subprocess.run(['c++','-std=c++20','-O3','-DPI200_WINDOW','-DPI200_EXTENDED',
                        f'-DPI200_CHECK="{inc}"','-I',tmp,'-I',base.parent/'66-hidden19',
                        tmp/'test.cpp','-o',tmp/'test'],check=True)
        with (tmp/'inputs').open()as f:
            subprocess.run([tmp/'test'],stdin=f,cwd=tmp,check=True)
if __name__=='__main__':run()
