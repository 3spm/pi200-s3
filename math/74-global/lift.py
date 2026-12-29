"""A simultaneous lift for the projection to the stable Moore spectrum."""
from functools import reduce
from operator import xor
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Use assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / '60-targets15'))
import upper
sys.path.insert(0, str(here.parent / '57-moore'))
from replay import ordinary
import stable as st


def comparison(path):
    # In mode 6 the first blocks are the scalar, Sq1 and Sq2 terms in
    # this order, each of dimension one per pair of generators.
    source = st.res / 'baer'
    code = (source / 'compare.cc').read_text()
    for before, after in [
        ('if(!d)name.emplace_back(i,z);', 'if(d<=2)name.emplace_back(i,z);'),
        (' reserveEdge();\n forbidden', ' units=name.size()-1;\n reserveEdge();\n forbidden'),
        ('<<z.i;', '<<z.i<<" "<<x.n-z.n;')]:
        assert code.count(before) == 1
        code = code.replace(before, after)
    (path / 'read.cc').write_text(code)
    upper.resolution(path / 'src')
    upper.comparison.powers(path / 'alg', upper.Algebra(12))
    subprocess.run(['c++', '-std=c++17', '-O3', '-I', source, path / 'read.cc',
                    '-o', path / 'read'], check=True)
    subprocess.run([path / 'read', path / 'alg', path / 'src', st.res / 'q198.res',
                    '202', '23', '12', '6', '0', '80', path / 'out'], check=True)
    check_comparison(path / 'out')


def check_comparison(path):
    forms, cols, free = {0: 1}, {}, 0
    for line in path.read_text().splitlines():
        v,n,s,j,i,k,*row = map(int, line.split())
        if row:
            assert row.pop() == v
            forms[v] = reduce(xor, (forms[a] for a in row), 0)
        else:
            free += 1
            forms[v] = 1 << free
        cols[n,s,j,i,k] = forms[v]

    def check(n, s, mask, k, size, value, allowed=0):
        assert {j for a,b,j,i,e in cols if (a,b,e)==(n+k,s,k)} == set(range(size))
        for j in range(size):
            result = reduce(xor, (cols[n+k,s,j,i,k] for i in range(mask.bit_length())
                                  if mask>>i & 1), 0)
            if not (allowed>>j & 1):
                assert result == (value>>j & 1)
    check(198,14,16,0,10,0,512)
    check(198,14,16,1,7,0,32)
    check(199,16,64,0,11,0)
    check(198,16,128,0,7,0)
    check(198,16,128,2,5,0)
    assert {i for n,s,j,i,k in cols if (n,s,k)==(200,16,0)} == set(range(4))
    for i in range(4):
        check(200,16,1<<i,0,5,0)
    for mask in (12,20,24):
        check(199,21,mask,0,5,0 if mask==20 else 20)
    print('PASS primary comparisons on the cone, eta product and target', flush=True)


def ordinary_check():
    driver = ordinary.__globals__
    old = driver['run']
    def run(*args, **kwargs):
        return old(*args, **kwargs, stage_equations=here.parent / '67-chi/refine.hpp')
    driver['run'] = run
    try:
        ordinary(here / 'lift.hpp', widths=(22,21,19,17,15))
    finally:
        driver['run'] = old


def moore(path):
    def labels(name, n, s, index):
        for row in (st.res / name).read_text().splitlines():
            a,b,i,k,t=map(int,row.split())
            if (a,b,i)==(n,s,index):
                return k,t
        raise AssertionError((name,n,s,index))
    assert labels('q198.ids',194,16,10) == (1,labels('lin38.ids',193,16,6)[1])
    st.stems, st.grades = (157,198), (10,23)
    with path.open('w') as f:
        st.tables(f,st.Algebra(22))
        st.primary(f,st.Resolution(st.res / 'q198.res'))
    st.run(path,here / 'lift.hpp',stems=st.stems,grades=st.grades,
           widths=(16,15,13,11,9,7,5),max_gap=7,extended=True)


if __name__ == '__main__':
    with TemporaryDirectory() as tmp:
        comparison(Path(tmp))
        moore(Path(tmp) / 'moore')
    ordinary_check()
