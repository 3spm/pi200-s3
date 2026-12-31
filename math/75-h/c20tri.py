"""Marked J, stabilized H and one relative nu comparison."""
from pathlib import Path
from collections import Counter,defaultdict
from tempfile import TemporaryDirectory
import gzip
import json
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here=Path(__file__).resolve().parent
math=Path.cwd()/'math'
sys.path.insert(0,str(math/'75-h'))
import mixed_low as m
import estables
import c20cone


def comparisons(tmp):
    c20cone.prepare(tmp)
    def read(k):
        rows={}
        with (tmp/f'cone{k}.out').open()as fp:
            for line in fp:
                n,s,i,d,j,u,*v=map(int,line.split())
                rows[n,s,i,d,j,u]=v
        return rows
    labels=read(0)
    assert labels[199,21,1,3,0,1]==labels[200,21,1,2,0,0]
    assert all(not labels[199,21,i,3,0,1]for i in (2,3,4))
    def scalar(r):
        return {(n,s,j,i):v for (n,s,i,d,j,u),v in r.items() if d==0}
    assert all(k<100000 for r in scalar(labels).values() for k in r)
    return scalar(labels),scalar(read(1))


def ordcols(lo,hi,a,b):
    U={}
    for name in ['45-no15/primary','44-doubling/primary28','70-grade21/primary']:
        raw=json.loads(gzip.decompress((math/(name+'.json.gz')).read_bytes()))
        for n,s,i,col in raw:
            if not(lo<=n<=hi and a<=s<=b):continue
            if s==20 and '70-' in name:continue
            if s==18 and a<18 and '44-' in name:continue
            v=sorted((d,j,c)for d,j,c in col if s>a and d<=21 and n+1-d>=lo)
            assert U.setdefault((n,s,i),v)==v,(n,s,i,name)
    return U
def chart():
    known={}
    for name in ['45-no15/ordinary','44-doubling/ordinary28','70-grade21/ordinary']:
        for line in (math/(name+'.txt')).read_text().split('\n-1')[0].splitlines():
            n,s,i,r,*terms=map(int,line.split())
            if r and (r!=1 or terms[0]!=0):continue
            v=terms[1] if r else 0
            assert known.setdefault((n,s,i),v)==v,(n,s,i)
    return known
def build(tmp,stems,grades,widths):
    (lo,hi),(a,b)=stems,grades
    assert lo>=183 and hi<=205 and a>=20 and b<=33
    A=ordcols(lo,hi,a,b)
    B=ordcols(lo+2,hi+2,a-1,b-1)

    alg=m.ordinary.Algebra(7)
    z,c,p=alg.base[1][0],alg.base[3][0],alg.base[4][1]
    assert alg.mul(c,z)==2 and alg.mul(z,c)==0
    assert alg.obstruction(z,alg.secprod([(c,z)]+[(p,0)]*3,4))==2
    res=estables.load()
    S={(n,s,i): sorted((n+1-p,j,x)for (p,r,j),x in col.items()
                   if p+2>=lo and s+4>a and n+1-p<=21)
       for (n,s,i),col in res.d.items()if lo<=n+2<=hi and a<=s+4<=b}
    blk=[A,B,S]
    sh=[(0,0),(-2,1),(2,4)]
    D=[Counter((n+r,s+t)for n,s,i in L)for L,(r,t) in zip(blk,sh)]
    def offset(k,n,s):return sum(g[n,s] for g in D[:k])
    cells=[];tag={}
    for k,(r,t) in enumerate(sh):
        for (mm,p,j),terms in sorted(blk[k].items()):
            n,s=mm+r,p+t
            i=j+offset(k,n,s)
            assert i<32
            cells.append((n,s,i,[(d,h+offset(k,n+1-d,s-1),x)for d,h,x in terms]))
            tag[n,s,i]=(k,mm,p,j)
    cells.sort(key=lambda t:(t[1],t[0],t[2]))
    print('counts',list(map(len,blk)),len(cells),'tags',len(tag),flush=True)
    assert list(map(len,blk))==[404,424,494]
    known=chart()
    J,F=comparisons(tmp)
    vars={}
    def key(*x):return vars.setdefault(x,100000+len(vars))
    second=[]
    for n,s,i,terms in cells:
        k,mn,p,j=tag[n,s,i]
        if k==2 or n==lo or s>b-2:continue
        col=defaultdict(int)
        for l in (k,k+1):
            for ii in range(D[l][n-1,s+2]):
                mask=1<<(ii+offset(l,n-1,s+2))
                if l==k:
                    v=known.get((mn,p,j))
                    if v is None:
                        col[key('O',mn,p,j,ii)]^=mask
                    elif (v>>ii)&1:col[0]^=mask
                elif not k:
                    for r in J.get((mn,p,ii,j),[key('extra',mn,p,ii,j)]):col[key('J',r)if r else 0]^=mask
                else:
                    if (mn,p,ii,j) not in F:
                        col[key('unknown',mn,p,ii,j)]^=mask
                        continue
                    for r in F[mn,p,ii,j]:
                        col[key('F',r)if r else 0]^=mask
        row=[n,s,i,len(col),*(v for item in col.items()for v in item)]
        second.append(' '.join(map(str,row)))
    print('parameters',Counter(x[0]for x in vars),flush=True)
    m.ordinary.stems,m.ordinary.grades=stems,grades
    with (tmp/'inputs').open('w')as fp:
        alg=m.ordinary.Algebra(22)
        m.tables(fp,alg)
        m.ordinary.primary(fp,cells,alg,charts='\n'.join(second)+'\n-1\n-1\n')
        for n,s,i,terms in cells:print(tag[n,s,i][0],file=fp)
    (tmp/'window.hpp').write_text(f"""
constexpr int left_stem={lo},right_stem={hi}, first_grade={a},last_grade={b};
constexpr int max_gap={len(widths)}, secondary_width={widths[0]}, keep_width={widths[1]};
constexpr int band_width[max_gap+1]={{0,21,{','.join(map(str,widths[1:]))}}};
""")

def run():
    with TemporaryDirectory()as td:
        tmp=Path(td)
        build(tmp,(189,204),(21,27),(14,13,11,9))
        m.patch(tmp)
        edits={
            'test.cpp':[('s.solve(true,l);',''),
                        ('for (int p=0; p<=max_gap-2; ++p) {','for (int p=0; p==0; ++p) {'),
                        ('if (h==1) p=0;','p=0;'),
                        ('for (int p=0; p<=max_gap-g; ++p) stage(g,p);','stage(g,0);')],
            'tower.hpp':[('n<=204 &&','n<=right_stem &&')],
            'secondary.hpp':[
                ('for (int y : P.group[c.n-1][c.s+2]) {',
                 'for (int y : P.group[c.n-1][c.s+2]) if(P.stable[x]<=P.stable[y]) {'),
                ('Id v=P.local(x,y,k);',
                 'if(P.stable[x]+1<P.stable[y]) return Id(0); Id v=P.local(x,y,k);')]}
        for name,changes in edits.items():
            path=tmp/name
            text=path.read_text()
            for before,after in changes:
                assert text.count(before)==1
                text=text.replace(before,after)
            path.write_text(text)
        inc=here/'c20tri.hpp'
        subprocess.run(['c++','-std=c++20','-O3','-DPI200_WINDOW','-DPI200_EXTENDED',
                        f'-DPI200_CHECK="{inc}"','-I',tmp,tmp/'test.cpp','-o',tmp/'test'],check=True)
        with (tmp/'inputs').open()as f:
            subprocess.run([tmp/'test'],stdin=f,cwd=tmp,check=True)
if __name__=='__main__':run()
