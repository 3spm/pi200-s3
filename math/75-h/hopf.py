"""Check the projection of five-sphere sources in grade 25."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import subprocess
import gzip
import json

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here = Path(__file__).resolve().parent
math = here.parent
sys.path[:0] = [str(math/'74-theory'), str(math/'41-incoming37')]
import j34
from j34 import upper
import stable


def primary():
    root = upper.comparison.data
    with TemporaryDirectory() as td:
        src,alg,cc,exe,out = (Path(td)/n for n in ('res','alg','main.cc','check','out'))
        dim = upper.resolution(src)
        upper.comparison.powers(alg,upper.Algebra(12))

        def build(text, *args):
            cc.write_text(text)
            subprocess.run(['c++','-std=c++17','-O2','-I',root/'baer',cc,'-o',exe],check=True)
            subprocess.run([exe,alg,src,*args],check=True)

        J = (math/'73-doubles/left.cc').read_text().split('    expect(198,28,1,4,8);')[0]
        J = J.replace('top=202, grade=34','top=200, grade=28')
        build(J + """
    expect(198,25,32,0);
    for(I b:{4,16,32}) expect(199,26,b,0);
    for(I b:{1,2,4,8,16}) expect(199,27,b,b==4?8:0,b==4?0:14);
    expect(200,23,1,0,8);
    expect(200,23,8,0);
    expect(200,24,2,8,4);
    cout<<"PASS primary left products, including all Y27 columns"<<endl;
}
""")
        assert dim[199,27]==5 and dim[201,26]==2
        H = j34.comparison().replace('ceilingN=200; ceilingS=34','ceilingN=201; ceilingS=26')
        build(H,root/'lin38.res',out,'1')
        col = upper.comparison.read(out)
        assert all(col[200,21,i,3]==0 for i in range(6))
        assert [col[200,23,i,2]^col[200,23,i,3] for i in range(4)] == [0]*4
        assert all(col[201,25,i,0]^col[201,25,i,2]==0 for i in range(5))
        assert all(col[201,25,i,5]==0 for i in range(5))
        assert all(col[201,26,i,j]==0 for i in range(4) for j in range(2))
        print('PASS stabilized Hopf map on X21[8], X23[12] and both units of Z26',flush=True)


def ordinary():
    path = math/'44-doubling'
    rows = json.loads(gzip.decompress((path/'primary28.json.gz').read_bytes()))
    def eta(n,s,k):
        return sum(1<<i for m,t,i,terms in rows if (m,t)==(n+1,s+1)
                   and any(d==2 and j==k and v&1 for d,j,v in terms))
    assert eta(198,25,5)==16
    assert [eta(200,22,i) for i in range(4)]==[0,16,0,32]
    assert [eta(199,27,i) for i in range(5)]==[0,0,8,0,0]
    parts = (path/'ordinary28.txt').read_text().splitlines()
    split = parts.index('-1')
    second = {tuple(r[:3]):r[3:] for r in (list(map(int,line.split())) for line in parts[:split])}
    third = {tuple(r[:3]):r[3:] for r in (list(map(int,line.split()))
             for line in parts[split+1:parts.index('-1',split+1)])}
    def d2(n,s,values):
        for i,x in enumerate(values):
            assert second[n,s,i]==([1,0,x] if x else [0])
    assert second[198,25,5]==[0]
    d2(200,23,[0]*5)
    d2(200,24,[0,16,0,0,0,0])
    d2(201,24,[0]*4)
    d2(201,25,[0,32,0,0,40,0])
    d2(201,26,[2,0])
    assert third[200,23,1]==[1,0,4,1,16]
    assert third[201,24,8]==[1,0,1,2,32,40]
    for i in [1,4]:
        assert third[201,25,i]==[1,0,1,1,2]
    assert third[201,25,8]==[1,0,8,1,2]
    assert third[201,25,32]==[0,1,2]
    print('PASS ordinary right products and chart columns',flush=True)


def signed():
    stable.stems=(183,198)
    stable.grades=(20,30)
    widths=(12,11,9)
    with TemporaryDirectory() as td:
        path=Path(td)/'input'
        with path.open('w')as f:
            stable.tables(f,stable.Algebra(22))
            stable.primary(f,stable.Resolution(stable.res/'lin38.res'))
        stable.run(path,here/'hopf.hpp',stems=stable.stems,grades=stable.grades,
                   widths=widths,max_gap=len(widths),extended=True)


if __name__=='__main__':
    ordinary()
    primary()
    signed()
