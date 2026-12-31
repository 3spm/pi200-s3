"""The initial compatibility class of the shifted image. Run at the root."""
from c20cone import *
import c20cone

from milnor import sub,bits
from collections import defaultdict
shifts=[(0,0,0),(0,2,0),(1,-2,-2),(0,2,-1),(1,0,-2),(1,-6,-2)]
A,B,U,X,W,Z=range(6)
pairs=[(A,B),(B,U),(B,X),(X,W)]
def build(file,lo=191,hi=199,a=19,b=25,M=7):
 tmpdir=file.parent
 alg=Algebra(M+6)
 with TemporaryDirectory()as tmp:
    src=Path(tmp)/'ordinary';v23.upper.resolution(src)
    rows=[v23.rows(f)for f in [src,v23.data/'lin38.res']]
    import gzip,json
    hh,ids,cts=rows[1]; ii={v:j for j,v in enumerate(ids)}
    later={}
    for serial,k,n,s,i,col in json.load(gzip.open(math/'75-h'/'lin-e.json.gz')):
       if n<=198:continue
       v=(n,s,i);later[v]=col
       ii[v]=len(ids);ids.append(v)
    for (n,s,i),col in later.items():
       cts[n,s,i]={ii[n+1-d,s-1,j]:m for d,j,m in col if s>17}
    assert a>=19 and b<=26
 def pos(c,n,s,i):
    r,x,y=shifts[c]
    return (c,n-x,s-y,i)
 def fresh(c,n,s,i):
    return lo<=n<=hi and a<=s<=b
 cells=[];cols=defaultdict(list)
 for c,(r,x,y)in enumerate(shifts):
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
            for q,e,mon in [(c,0,[0]),(U,2,[2]),(Z,4,[4]),(Z,6,[6,128])]:
                if e==2 and c!=W or e==4 and c!=U or e==6 and c!=W:continue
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
        with (tmpdir/f'cone{num}.out').open()as file:
            for line in file:
                nn,ss,i,d,k,q,*labels=map(int,line.split())
                n,s=nn-x,ss-y
                if n+d>cap or n<lo or n+d>hi or not a<=s<b or d>M:continue
                w=(c,n,s,i);v=(p,n-1+d,s+1,k)
                if v[1]<lo:continue
                if labels:print(index[w],index[v],q,len(labels),*labels,file=out)
                pp+=1
        print(-1,file=out)
        expected=sum(len(alg.base[k])for (d,n,s,i)in index if d==c and s<b for (e,m,w,j)in index if e==p and w==s+1 and 0<=(k:=m+1-n)<=M and n+k<=min(hi,cap))
        print(num,pp,expected,flush=True)
        assert pp==expected
def code(r):
 s=j34.comparison().replace('ceilingN=200; ceilingS=34','ceilingN=201; ceilingS=26')
 if r:
    s=s.replace('N=3+2*K','N=1').replace('c==0','c==3')
    s=s[:s.index('    auto& x=Q[0]')]+'    B.feed(V{Q[qloc[2][6][0]].ptr[0]},true);\n'+s[s.index('    for(int i:ordered)for(int d=1;'):]
    s=s.replace('allowed(d,n+x.s-1-K)','allowed(d,max(0,n-4))')
    s=s.replace('allowed(e,z.n+z.s-K)','allowed(e,z.n+z.s-1)').replace('allowed(e,p.n+p.s-K)','allowed(e,p.n+p.s-1)')
 end=205 if r else 201
 s=s.replace('ceilingN=201;',f'ceilingN={end};')
 tail=c20cone.dump(1).replace('s=19;s<=26','s=17;s<=26').replace('n=191;n<=203',f'n=187;n<={end}').replace('n+d<=203',f'n+d<={end}')
 return s[:s.index('    dump(argv[4]);')]+tail

def replay():
 with TemporaryDirectory() as td:
    t=Path(td)
    src,alg=t/'res',t/'alg'
    v23.upper.resolution(src)
    v23.table(alg,12)
    for k,c in enumerate([c20cone.jcode(),c20cone.fcode(),code(True),code(False)]):
        exe=v23.build(c,t)
        with (t/f'cone{k}.out').open('w') as fp:
            args=[exe,alg,src]
            if k:args += [src if k==2 else v23.data/'lin38.res',t/'unused',str(int(k==1))]
            subprocess.run(args,stdout=fp,check=True)
    build(t/'input',193,202,19,25,6)
    exe=t/'check'
    subprocess.run(['c++','-std=c++20','-O2','-DPI200_EXTENDED','-I',math/'33-secondary',
                    here/'c20shift.cpp','-o',exe],check=True)
    with (t/'input').open()as fp:subprocess.run([exe],stdin=fp,check=True)
if __name__=='__main__':replay()
