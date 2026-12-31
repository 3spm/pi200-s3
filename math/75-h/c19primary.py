"""Finite and stable primary tests on a five-sphere source at 19."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
import subprocess

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
math=Path.cwd()/'math'
sys.path.insert(0,str(math/'75-h'))
import v23
import j34
from j34 import upper


def columns(file,n,s,m):
    _,labels,a=v23.rows(file)
    inp=[x for x in labels if x[:2]==(n,s)]
    out=[x for x in labels if x[:2]==(m,s+1)]
    assert inp and out
    return [sum((a[y].get(labels.index(x),0)&1)<<y[2] for y in out) for x in inp]


def main():
    with TemporaryDirectory() as td:
        t=Path(td)
        src,alg,out=(t/name for name in ('res','alg','out'))
        d=upper.resolution(src)
        upper.comparison.powers(alg,upper.Algebra(12))
        stable=upper.comparison.data/'lin38.res'
        assert columns(src,198,19,199)[2]==4
        assert columns(src,199,19,199)[4]==4
        assert not any(columns(stable,195,20,196))
        assert columns(stable,196,20,196)==[4,0,8,16,0]
        raw={}
        for line in (math/'44-doubling'/'ordinary28.txt').read_text().splitlines():
            if line=='-1': break
            n,s,i,*r=map(int,line.split())
            raw[n,s,i]=r
        assert raw[198,19,2]==[0] and raw[200,18,2]==[1,0,1]
        print('PASS ordinary and stable early operations and d2',flush=True)

        code=(math/'73-doubles'/'left.cc').read_text().split('    expect(198,28')[0]
        code=code.replace('top=202, grade=34','top=203, grade=22')
        code+="""
            expect(200,18,4,0);
            expect(199,19,16,0);
        }"""
        subprocess.run([v23.build(code,t),alg,src],check=True)
        print('PASS J on X18[4], Y19[16]',flush=True)

        code=j34.comparison().replace('ceilingN=200; ceilingS=34','ceilingN=201; ceilingS=25')
        exe=v23.build(code,t)
        subprocess.run([exe,alg,src,stable,out,'0'],check=True)
        c=upper.comparison.read(out)
        assert d[198,19]==6 and all(c[198,19,j,2]==0 for j in range(3))
        assert d[199,19]==5 and all(c[199,19,j,4]==0 for j in range(7))
        assert d[199,21]==5 and all(c[199,21,j,i]==0 for i in range(5) for j in (2,4))
        subprocess.run([exe,alg,src,stable,out,'1'],check=True)
        c=upper.comparison.read(out)
        assert d[201,20]==6
        for j in range(6):
            assert c[201,20,j,0]^c[201,20,j,1]^c[201,20,j,2]==0
            assert c[201,20,j,3]==c[201,20,j,5]==0
        print('PASS stabilizations and the three Hopf images')


if __name__=='__main__':
    main()
