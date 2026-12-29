"""Verify the four primary J calculations for the grade 15 representative."""
from pathlib import Path
from tempfile import TemporaryDirectory
import gzip
import json
import subprocess
import sys

if not __debug__:
    raise RuntimeError('Keep assertions enabled')
math = Path('math').resolve()
sys.path.insert(0, str(math/'75-h'))
import v23


def initial(src, wide):
    # Widen the ordinary matrix on the strip of §71. A degree-d
    # comparison square at (n,s) uses only layers s-2 through s and
    # only degrees n-d through n. Require this whole rectangle.
    header, labels, columns = v23.rows(src)
    index = {k: i for i, k in enumerate(labels)}
    raw = json.loads(gzip.decompress((math/'71-unit2/primary.json.gz').read_bytes()))
    strip = {key for key in labels if 130 <= key[0] <= 199 and 9 <= key[1] <= 16}
    seen = set()
    for n, s, i, terms in raw:
        key = n, s, i
        if key not in strip:
            continue
        assert key not in seen
        seen.add(key)
        if s == 9:
            continue
        expected = {index[n+1-d, s-1, j]: a for d, j, a in terms
                    if d <= 21 and n+1-d >= 130}
        assert all(k < index[key] for k in expected)
        old = columns[key]
        assert {k: a for k, a in expected.items() if n+1-labels[k][0] <= 12} == {
            k: a for k, a in old.items() if labels[k][0] >= 130}
        old.update(expected)
    assert seen == strip
    with wide.open('w') as f:
        print(*header, file=f)
        for key in labels:
            col = columns[key]
            print(*key, len(col), *(x for pair in col.items() for x in pair), file=f)


def check(src, tmp, early):
    wide, alg = tmp/'wide', tmp/'alg'
    width, bottom, first, grade = (21, 130, 11, 15) if early else (16, 183, 12, 27)
    (initial if early else v23.widen)(src, wide)
    v23.table(alg, width)
    code = (math/'73-doubles/left.cc').read_text().split('    expect(198,28,1,4,8);')[0]

    def replace(x, y):
        nonlocal code
        assert code.count(x) == 1
        code = code.replace(x, y)

    replace('top=202, grade=34', f'top=198, grade={grade}')
    replace('M==12', f'M=={width}')
    replace('for(int d=1;d<M;++d)block(i,d);',
            f'for(int d=1;d<M;++d)if(d<12||(G[i].n-d-1>={bottom}&&G[i].s>={first-1}))block(i,d);')
    replace('d++)squares(i,d);', f'd++)if(d<=12||(n-d>={bottom}&&s>={first}))squares(i,d);')
    if early:
        code += """
    assert(loc[15][199].size()==9);
    expect(198,14,4,128);
    cout<<"PASS J T14[4] = Y15[128]"<<endl;
}
"""
    else:
        code += """
    for(I b:{1,2})expect(194,20,b,0);
    assert(loc[24][195].size()==5 && loc[27][197].size()==4);
    for(I b:{1,2,4,8,16})expect(195,24,b,0);
    for(I b:{1,2,4,8})expect(197,27,b,b==2?16:0);
    cout<<"PASS J on the two product sources and the last remainder"<<endl;
}
"""
    subprocess.run([v23.build(code, tmp), alg, wide], check=True)


if __name__ == '__main__':
    with TemporaryDirectory() as d:
        folder = Path(d)
        res = folder/'source'
        v23.upper.resolution(res)
        check(res, folder, True)
        check(res, folder, False)
