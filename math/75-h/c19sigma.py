"""Compare the two low nulls in the marked sigma calculation."""
from c20shift import *
import c20shift

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

def build(file,lo=188,hi=201,a=17,b=24,M=8):
 tmpdir=file.parent
 alg=Algebra(M+2)
 with TemporaryDirectory()as tmp:
    src=Path(tmp)/'ordinary';v23.upper.resolution(src)
    wide=src
    rows=[v23.rows(f)for f in [wide,v23.data/'lin38.res']]
    import gzip,json
    hh,ids,cts=rows[1]; ii={v:j for j,v in enumerate(ids)}
    later={}
    for serial,k,n,s,i,col in json.load(gzip.open(math/'75-h'/'lin-e.json.gz')):
       if n<=198:continue
       v=(n,s,i);later[v]=col
       ii[v]=len(ids);ids.append(v)
    for n,c in enumerate([5,7,6,4,4],199):
       for j in range(c):
          v=n,16,j
          ii[v]=len(ids);ids.append(v);cts[v]={}
    for (n,s,i),col in later.items():
       cts[n,s,i]={ii[n+1-d,s-1,j]:m for d,j,m in col if n<=203}
    assert a>=17 and b<=26
 def pos(c,n,s,i):
    r,x,y=shifts[c]
    return (c,n-x,s-y,i)
 def fresh(c,n,s,i):
    return lo<=n<=hi and a<=s<=b
 cells=[]
 for c,(r,x,y)in enumerate(shifts):
    if c in (A,Z):continue
    _,ids,cts=rows[r]
    for (n,s,i),col in cts.items():
        v=pos(c,n,s,i)
        if fresh(*v):
            cells.append(v)
 cells.sort();index={v:j for j,v in enumerate(cells)}
 with file.open('w')as out:
    print(lo,hi,a,b,M,file=out)
    print(*map(len,alg.base[:M+1]),file=out)
    for i in range(M+1):
        for j in range(M+1-i):print(*(alg.mul(x,y) for x in alg.base[i]for y in alg.base[j]),file=out)
    print(len(cells),file=out)
    for v in cells:print(*v,file=out)
    for v,j in index.items():
        c,n,s,i=v;r,x,y=shifts[c]
        _,ids,cts=rows[r]
        for p,m in cts[n+x,s+y,i].items():
            h,t,k=ids[p];d=n+x+1-h
            for q,e,mon in [(c,0,[0]),(U,2,[2])]:
                if e and c!=W:continue
                w=pos(q,h,t,k)
                if w not in index or d<e or d-e>M:continue
                assert w[1]+d-e-1==n and w[2]+1==s
                mask=0
                for vv in alg.vec(m,d):
                    for z in mon:
                        f=sub(vv,z)
                        if f>=0:mask^=alg.code(f)
                if mask:print(index[w],j,mask,file=out)
    print(-1,file=out)
    for num,(c,p)in enumerate(pairs):
        _,x,y=shifts[c];pp=0
        cap=[202,201,203,199][num]
        if not num:print(-1,file=out);continue
        left=[180,179,185,185][num]
        with (tmpdir/f'cone{num}.out').open()as file:
            for line in file:
                nn,ss,i,d,k,q,*labels=map(int,line.split())
                n,s=nn-x,ss-y
                if (num==3 and ss<17) or n<left or n+d>cap or n<lo or n+d>hi or not a<=s<b or d>M:continue
                w=(c,n,s,i);v=(p,n-1+d,s+1,k)
                if v[1]<lo:continue
                if labels:print(index[w],index[v],q,len(labels),*labels,file=out)
                pp+=1
        print(-1,file=out)
        expected=sum(len(alg.base[k])for (d,n,s,i)in index if d==c and s<b and n>=left and (num!=3 or s>=18) for (e,m,w,j)in index if e==p and w==s+1 and 0<=(k:=m+1-n)<=M and n+k<=min(hi,cap))
        assert pp==expected,(num,pp,expected)

def cpp():
    source=(here/'c20shift.cpp').read_text().split('int main()')[0]
    # Stabilization in grade 16 is free in this chart.
    assert source.count('u.n+e<=maxc')==1
    source=source.replace('u.n+e<=maxc','(u.n+e<=maxc&&!(c==X&&u.s<18))')
    # Only the scalar part of the last block T is needed.
    assert source.count('if(c==A&&t==W&&f.d>0)')==1
    source=source.replace('if(c==A&&t==W&&f.d>0)','if(c==B&&t==W&&f.d>0)')
    return source+'#include "c19sigma.hpp"\n'


def replay():
    with TemporaryDirectory() as td:
        t=Path(td)
        src,alg=t/'res',t/'alg'
        v23.upper.resolution(src)
        v23.table(alg,12)
        # The check at physical grade 17 also uses F on ordinary
        # grade 17. Include the two earlier grades, the lowest stem
        # and all Milnor coefficients of degree eight in the export.
        assert c20cone.body.count('d<=7')==1
        c20cone.body=c20cone.body.replace('d<=7','d<=8')
        first=c20cone.fcode().replace('s=19;s<=26','s=17;s<=26')
        first=first.replace('n=191;n<=203','n=190;n<=203')
        for k,c in enumerate([first,code(True),code(False)],1):
            exe=v23.build(c,t)
            with (t/f'cone{k}.out').open('w') as fp:
                args=[exe,alg,src,src if k==2 else v23.data/'lin38.res',
                      t/'unused',str(int(k==1))]
                subprocess.run(args,stdout=fp,check=True)
        build(t/'input')
        path,exe=t/'cal.cpp',t/'cal'
        path.write_text(cpp())
        subprocess.run(['c++','-std=c++20','-O1','-DPI200_EXTENDED',
                        '-I',math/'33-secondary','-I',here,path,'-o',exe],check=True)
        with (t/'input').open()as fp:
            subprocess.run([exe],stdin=fp,check=True)


if __name__=='__main__':
    replay()
