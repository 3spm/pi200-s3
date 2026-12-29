"""Mixed equations for a potential C[20,33] obstruction. Run from repository root."""
from collections import defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory
import gzip
import json
import runpy
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")

here = Path(__file__).resolve().parent
root = Path.cwd()
math = root/'math'
sys.path[:0] = [str(math/'75-h'), str(root/'data/resolutions/secondary')]
import v23
from milnor import Algebra, bits
A = Algebra(6)


def left(tmp):
    src,wide,alg,out = [tmp/p for p in ('res','wide','alg','out')]
    v23.upper.resolution(src)
    v23.widen(src,wide)
    v23.table(alg,16)
    c = (math/'73-doubles'/'left.cc').read_text().split('    expect(198,28')[0]
    def edit(a,b):
        nonlocal c
        assert c.count(a)==1
        c = c.replace(a,b)
    edit('top=202, grade=34','top=203, grade=36')
    edit('M==12','M==16')
    edit('for(int d=1;d<M;++d)block(i,d);',
         'for(int d=1;d<M;++d)if(d<12||(G[i].n-d-1>=183 && G[i].s>=11))block(i,d);')
    edit('d++)squares(i,d);','d++)if(d<=12 || (n-d>=183 && s>=12))squares(i,d);')
    c += r"""
    for(int s=20;s<=23;s++)for(int n=197;n<=202;n++)
        for(int d=0;n+1+d<=203;d++)
            for(int x:loc[s][n])for(int y:loc[s+1][n+1+d])for(int k=0;k<dim[d];k++){
                auto& w=systemJ.W;
                w.bit(G[y].ptr[d]+dim[d]*G[x].i+k);
                cout<<n<<" "<<s<<" "<<(1u<<G[x].i)<<" "<<n+d+1<<" "<<s+1<<" "<<(1u<<G[y].i)<<" "<<k;
                while(w.b4[0]){
                    I p=w.top();
                    if(!p||!systemJ.piv.at(p)){cout<<" "<<p;w.bit(p);continue;}
                    auto row=systemJ.get(systemJ.piv[p]);
                    for(I j=1;j<=*row;++j)w.bit(row[j]);
                }
                cout<<"\n";
            }
}
"""
    with out.open('w') as f:
        subprocess.run([v23.build(c,tmp),alg,wide],stdout=f,check=True)
    print("PASS primary J equations",flush=True)
    return parse(out,'F')


def parse(file,label):
    data={}
    for line in file.read_text().splitlines():
        n,s,b,m,t,c,k,*v = map(int,line.split())
        x,y = (n,s,b),(m,t,c)
        assert (x,y,k) not in data
        data[x,y,k] = frozenset((label,j) if j else () for j in v)
    return data


def ordinary(tmp):
    m=runpy.run_path(str(math/'60-incoming32'/'replay.py'))
    src=math/'44-doubling'/'primary28.json.gz'
    raw=json.loads(gzip.decompress(src.read_bytes()))
    out = tmp/'ord'
    header = tmp/'at20.hpp'
    header.write_text('constexpr auto output_path='+json.dumps(str(out))+';\n'+(here/'at20.hpp').read_text())
    count=sum(1 for n,s,*_ in raw if 188<=n<=208 and 18<=s<=26)
    assert count==771
    m['check'](header,(188,208),(18,26),(14,13,11),'44-doubling','28',count)
    return parse(out,'V')


U=defaultdict(dict)
D=defaultdict(dict)
cells=defaultdict(list)
for n,s,i,col in json.loads(gzip.decompress((math/'44-doubling'/'primary28.json.gz').read_bytes())):
    if not (197<=n<=203 and 20<=s<=24): continue
    y=n,s,1<<i
    cells[n,s].append(y)
    for d,j,a in col:
        if n+1-d>=197 and s>20:
            x=n+1-d,s-1,1<<j
            U[x][y]=D[y][x]=a


ZERO=frozenset()
ONE=frozenset([()])
T=(198,21,1)
P=(198,20,1)
W=(202,24,64)
X=(200,23,16)
Z=(201,23,32)
Y=(199,22,16)
TY=(200,22,8)
B=(201,22,16)
I=[(199,21,b) for b in (2,4,8,16)]
Q=[(x,W,3) for x in I[:3]]+[(I[3],W,1),(T,W,1),(P,Z,3)]


def ops(F,x,y):
    d=y[0]-1-x[0]
    if y[1]!=x[1]+1 or d<0: return []
    return [(k,F[x,y,k])for k in range(len(A.base[d])) if F[x,y,k]]


def check_primary(F):
    for n,s in [(199,21),(199,22)]:
        for x in cells[n,s]:
            for y in cells[n+1,s+1]:
                if s==21 or y==X:
                    assert F[x,y,0]==(ONE if x==Y else ZERO)
                    assert U[x].get(y,0)==int(x==Y)
    print("PASS initial and correction columns for J and e",flush=True)


def theta(F,x,y,mask):
    # Enumerate all three-step primary paths and assert every participating coefficient.
    paths={}
    for a,k in U[x].items():
        for b,r in U[a].items():
            for i,p in ops(F,b,y):
                assert p==ONE
                paths['UUF',a,b]=(k,r,1<<i)
        for b,r in D[y].items():
            for i,p in ops(F,a,b):
                assert p==ONE
                paths['UFU',a,b]=(k,1<<i,r)
    for a,r in D[y].items():
        for b,k in D[a].items():
            for i,p in ops(F,x,b):
                assert p==ONE
                paths['FUU',b,a]=(1<<i,k,r)
    if x!=T:
        assert not paths
        return 0
    assert paths=={
        ('UUF',Y,X):(1,1,1),
        ('UUF',TY,X):(3,1,1),
        ('UFU',Y,X):(1,1,1),
        ('FUU',Y,X):(1,1,1)}
    # Two mixed paths give the same Sq^2. A possible carry is invisible.
    assert mask==1 and y==W
    a,b,c=[A.base[d][0]for d in (1,2,3)]
    assert A.obstruction(c,[(-1,b)])&1==0
    sec=A.secprod([(b,b),(a,c),(a,A.base[3][1])],4)
    assert A.obstruction(a,sec)==1
    return 1


def dot(x,m):
    return (x&m).bit_count()%2


def mixed(F,V,x,y,mask):
    n,s,b=x
    m,t,c=y
    assert t==s+3
    # Formal G arrows are specified by source, target and operation index.
    g=set()
    for z,v in U[x].items():
        e=m-1-z[0]
        if e>=0:
            for j in range(len(A.base[e])):
                if dot(A.mulvec(1<<j,v,e,m-n-e),mask):
                    g.symmetric_difference_update([(z,y,j)])
    for z,v in D[y].items():
        e=z[0]-1-n
        if e>=0:
            for j in range(len(A.base[e])):
                if dot(A.mulvec(v,1<<j,m-n-e,e),mask):
                    g.symmetric_difference_update([(x,z,j)])

    # Group each ordinary secondary arrow by its primary coefficient.
    ordinary=defaultdict(frozenset)
    for j in range(n-1,m):
        d=j+1-n
        e=m-1-j
        for z in cells[j,s+2]:
            for k,f in ops(F,z,y):
                for i in range(len(A.base[d])):
                    if dot(A.mulvec(1<<k,1<<i,e,d),mask):
                        ordinary[x,z,i]^=f
        for z in cells[j+2,s+1]:
            for i,f in ops(F,x,z):
                for k in range(len(A.base[e])):
                    if dot(A.mulvec(1<<k,1<<i,e,d),mask):
                        ordinary[z,y,k]^=f
    v=ZERO
    for key,f in ordinary.items():
        if f:
            assert V[key] in (ONE,ZERO),(key,V[key])
            if V[key]==ONE:
                v^=f
    return g,v,theta(F,x,y,mask)


def identity(F,V):
    check_primary(F)
    # A surviving 2-step mixed path to the measured scalar could change
    # its interpretation. Also check the two-arrow eta paths.
    for x in I:
        for z in U[x]:
            assert not ops(F,z,X)
            assert X not in U[z]
        for z in D[X]:
            assert not ops(F,x,z)
    rows=[mixed(F,V,*t)for t in Q]
    h=(I[3],Z,0)
    g=(B,W,0)
    expected=[{(x,X,0)}for x in I[:3]]+[{(I[3],X,0),g,h},{g},{h}]
    assert [s for s,v,t in rows]==expected
    u=ZERO
    for b in (1,2,4):
        u^=F[T,(203,22,b),0]
    assert [v for s,v,t in rows]==[ONE,ZERO,ONE,u,u^ONE,ZERO]
    assert [t for s,v,t in rows]==[0,0,0,0,1,0]
    print("PASS mixed secondary J on Y21[2,4,8,16], X23[16] test = 1,0,1,0",flush=True)


if __name__=='__main__':
    with TemporaryDirectory() as td:
        tmp=Path(td)
        identity(left(tmp),ordinary(tmp))
