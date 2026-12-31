"""The two left actions on the primary class at 19 and R at 20."""
import gzip
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

import v23

math = Path(__file__).resolve().parent.parent


def prepare(folder):
    low, mid, src = [folder/v for v in ('low','mid','src')]
    v23.upper.resolution(low)
    v23.widen(low,mid)
    header, ids, cols = v23.rows(mid)
    assert header[:4] == (0,37,3,209)
    idx = {g:k for k,g in enumerate(ids)}
    # 33 provides all the higher stems, also checking the overlap.
    for n,s,i,v in json.loads(gzip.decompress((math/'33-secondary/primary214.json.gz').read_bytes())):
        g = n,s,i
        w = {idx[n+1-d,s-1,j]:m for d,j,m in v if d<=16}
        if g in idx:
            assert cols[g] == w
            continue
        assert 209<n<=214 and s<=37
        idx[g] = len(ids)
        ids.append(g)
        cols[g] = w
    with src.open('w') as f:
        print(0,37,3,214,len(ids),file=f)
        for g in ids:
            v = cols[g]
            print(*g,len(v),*(p for t in v.items() for p in t),file=f)
    return src


def edit(text,a,b):
    assert text.count(a)==1
    return text.replace(a,b)


def run(folder):
    src = prepare(folder)
    alg = folder/'alg'
    v23.table(alg,16)
    c = (math/'73-doubles/left.cc').read_text().split('    expect(198,28')[0]
    c = edit(c,'top=202, grade=34','top=213, grade=25')
    c = edit(c,'M==12','M==16')
    c = edit(c,'capblocks=70','capblocks=230')
    c = edit(c,'if(n<3 || x.s<2)return;',
             'if(n<3 || x.s<2 || (d>12 && (n<185 || x.s<12)))return;')
    c += """
    assert(loc[19][200].size()==5 && loc[20][201].size()==6);
    for(I b:{1,2,4,8,16})expect(200,19,b,0);
    cout<<"PASS J on all of X19 is zero"<<endl;
}
"""
    subprocess.run([v23.build(c,folder),alg,src],check=True)
    c = (math/'57-moore/compare.cc').read_text()
    c = edit(c,'if((x.n>=ceilingN',
             'if(d+(x.i>=1000)>12 && (n<186 || x.s<12))return;\n if((x.n>=ceilingN')
    c = edit(c,'x.s>20','x.s>25')
    out = folder/'r'
    subprocess.run([v23.build(c,folder),alg,src,src,'213','25','16','4','1','212',out],check=True)
    rows = v23.upper.comparison.read(out)
    def check(n,s,i,k,val):
        assert {j:r for (a,b,j,l),r in rows.items() if (a,b,l)==(n,s,i) and j<1000} == {
            j:(val>>j)&1 for j in range(k)}
    check(200,19,4,5,23)
    check(202,20,0,6,40)
    print("PASS R X19[16] = Y19[23] and R W20[1] = Z20[40]")


if __name__=='__main__':
    with TemporaryDirectory() as t:
        run(Path(t))
