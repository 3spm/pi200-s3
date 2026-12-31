"""Stable Hopf comparison on Z20 through operation degree 21."""
import gzip
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
math=Path.cwd()/'math'
sys.path.insert(0,str(math/'75-h'))
import v23
import j34
from j34 import upper

width=21


def widen(src,dst):
    hdr,labels,cols=v23.rows(src)
    index={x:i for i,x in enumerate(labels)}
    missing={x for x in labels if 173<=x[0]<=208 and 10<=x[1]<=26}
    for name in ('71-unit2/primary','70-grade21/primary'):
        for n,s,i,r in json.loads(gzip.decompress((math/(name+'.json.gz')).read_bytes())):
            key=n,s,i
            if key not in missing:
                continue
            missing.remove(key)
            expected={index[n+1-d,s-1,j]:z for d,j,z in r if d<=width and n+1-d>=173}
            have=cols[key]
            assert {j:z for j,z in expected.items() if n+1-labels[j][0]<=12}=={
                j:z for j,z in have.items() if labels[j][0]>=173}
            have.update(expected)
    assert not missing
    with dst.open('w') as f:
        print(*hdr,file=f)
        for x in labels:
            a=cols[x]
            print(*x,len(a),*(u for q in a.items() for u in q),file=f)


def comparison():
    code=j34.comparison()
    def change(before,after):
        nonlocal code
        assert code.count(before)==1
        code=code.replace(before,after)
    change('ceilingN=200; ceilingS=34','ceilingN=203; ceilingS=23')
    change('M==12','M==21')
    change('for(int d=1;d<=M;++d)feed(i,d);',
           'for(int d=1;d<=M;++d)if((Q[i].n-N<=198||Q[i].s-K>=18)'
           '&&(d<=12||(Q[i].s>=12&&Q[i].n+1-d>=180)))feed(i,d);')
    change('for(int i:ordered)block(i,d);',
           'for(int i:ordered){if(d<12||Q[i].n-d>=180)block(i,d);}')
    return code


def main():
    with TemporaryDirectory() as directory:
        t=Path(directory)
        src,alg,wide,out=(t/name for name in ('res','alg','wide','out'))
        stable=upper.comparison.data/'lin38.res'
        d=upper.resolution(src)
        widen(src,wide)
        v23.table(alg,width)
        exe=v23.build(comparison(),t)
        subprocess.run([exe,alg,wide,stable,out,'1'],check=True)
        c=upper.comparison.read(out)
        assert d[201,20]==6
        assert all(c[201,20,j,i]==int(j==4 and i in (0,2,4))
                   for i in range(6) for j in range(7))
        assert all(c[201,19,j,i]==int(j==3 and i in (1,2))
                   for i in range(5) for j in range(4))
        print('PASS stable Hopf columns on Z19 and Z20')


if __name__=='__main__':
    main()
