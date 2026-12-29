"""Primary five-sphere source test in filtration 23."""
import gzip
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent/'74-theory'))
import j34
upper = j34.upper
data = upper.comparison.data


def rows(path):
    labels, columns = [], {}
    with path.open() as f:
        header = tuple(map(int, next(f).split()))
        for line in f:
            n,s,i,r,*a = map(int, line.split())
            assert len(a)==2*r and (n,s,i) not in columns
            labels.append((n,s,i))
            columns[n,s,i] = dict(zip(a[::2],a[1::2]))
            assert len(columns[n,s,i])==r
    assert len(labels)==header[-1]
    return header, labels, columns


def products(src):
    def col(path,n,s,m):
        _, labels, columns = rows(path)
        inputs = sorted(i for t,j,i in labels if (t,j)==(n,s))
        vectors = [0]*len(inputs)
        for (t,j,i), r in columns.items():
            if (t,j)!=(m,s+1):
                continue
            for k,a in r.items():
                p,q,u = labels[k]
                if (p,q)==(n,s) and a&1:
                    vectors[u] ^= 1<<i
        return vectors

    assert col(src,198,23,199)[2]==16
    assert col(src,196,23,199)[0]==24
    for n in (193,195):
        v = col(data/'lin38.res',n,22,196)
        assert v and not any(v)
    print("PASS right products in degrees 199 and 196",flush=True)


def raw():
    second,third = {},{}
    current = second
    for row in (here.parent/'44-doubling'/'ordinary28.txt').read_text().splitlines():
        if row=='-1':
            current = third
            continue
        n,s,i,*r = map(int,row.split())
        current[n,s,i] = r
    assert second[200,22,1]==[1,0,4]
    assert [second[199,24,i] for i in range(5)]==[[0],[1,0,12],[0],[0],[0]]
    for b in [4,8,16]:
        assert third[199,24,b]==[0,0]
    print("PASS d2 X22[2] and Y24 second and third columns",flush=True)


def widen(src,dst):
    # Only use the new degrees in square equations whose entire
    # intervening resolution lies in these primary files.
    header,labels,columns = rows(src)
    index = {k:i for i,k in enumerate(labels)}
    for name in ('45-no15/primary','44-doubling/primary28','49-targets/primary'):
        raw = json.loads(gzip.decompress((here.parent/(name+'.json.gz')).read_bytes()))
        for n,s,i,r in raw:
            if (n,s,i) not in index:
                continue
            a = columns[n,s,i]
            for d,j,z in r:
                if not 12<d<=16:
                    continue
                k = index[n+1-d,s-1,j]
                assert k<index[n,s,i] and a.get(k,z)==z
                a[k] = z
    with dst.open('w') as f:
        print(*header,file=f)
        for key in labels:
            a = columns[key]
            print(*key,len(a),*(x for pair in a.items() for x in pair),file=f)


def build(code,tmp):
    cc,exe = tmp/'main.cc',tmp/'check'
    cc.write_text(code)
    subprocess.run(['c++','-std=c++17','-O2','-I',data/'baer',cc,'-o',exe],check=True)
    return exe


def table(alg,width):
    old = upper.comparison.width
    try:
        upper.comparison.width = width
        upper.comparison.powers(alg,upper.Algebra(width))
    finally:
        upper.comparison.width = old


def left(src,tmp):
    wide,alg = tmp/'wide',tmp/'alg'
    widen(src,wide)
    table(alg,16)
    c = (here.parent/'73-doubles'/'left.cc').read_text().split('    expect(198,28')[0]
    def edit(a,b):
        nonlocal c
        assert c.count(a)==1
        c = c.replace(a,b)
    edit('top=202, grade=34','top=203, grade=36')
    edit('M==12','M==16')
    edit('for(int d=1;d<M;++d)block(i,d);',
         'for(int d=1;d<M;++d)if(d<12||(G[i].n-d-1>=183 && G[i].s>=11))block(i,d);')
    edit('d++)squares(i,d);','d++)if(d<=12 || (n-d>=183 && s>=12))squares(i,d);')
    c += """
    expect(196,23,1,0);
    expect(198,23,4,0);
    expect(200,22,2,0);
}
"""
    subprocess.run([build(c,tmp),alg,wide],check=True)
    print("PASS three left products vanish",flush=True)


def hopf(src,tmp):
    alg,out = tmp/'alg',tmp/'out'
    table(alg,12)
    c = j34.comparison().replace('ceilingN=200; ceilingS=34','ceilingN=201; ceilingS=35')
    subprocess.run([build(c,tmp),alg,src,data/'lin38.res',out,'1'],check=True)
    a = upper.comparison.read(out)
    assert all(a[201,24,i,j]==0 for i in range(4) for j in range(4))
    print("PASS stable H of Z24 vanishes",flush=True)


def main():
    with TemporaryDirectory() as td:
        tmp = Path(td)
        src = tmp/'res'
        dim = upper.resolution(src)
        assert dim[201,24]==dim[198,23]==4 and dim[199,24]==5
        products(src)
        raw()
        left(src,tmp)
        hopf(src,tmp)


if __name__=='__main__':
    main()
