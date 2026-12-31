"""Compare the fourth tests at 138 and 157 using a common cone and g_2."""
from collections import defaultdict, Counter
from pathlib import Path
from tempfile import TemporaryDirectory
import runpy
import sys

if not __debug__:
    raise RuntimeError('Keep assertions enabled')
here = Path(__file__).resolve().parent


def high():
    low = runpy.run_path(str(here.parent / '73-doubles/low.py'))
    run = low['base']['run']

    def check(src, original, **kw):
        assert original.name == 'low.hpp'
        path = src.parent / 'image.hpp'
        path.write_text('#define TEST_G2_IMAGE\n' + (here/'d138.hpp').read_text())
        run(src, path, **kw)

    low['base']['run'] = check
    low['main']()


def small(directory):
    setup = runpy.run_path(str(here/'a28translate19.py'))
    v = setup['primary']
    st = v.stems = (101,174)
    gr = v.grades = (4,19)
    widths = (24,22,20,18,16,14,12,10,8,6,4,2)
    alg = v.Algebra(27)
    cols = [[n,s,i,sorted(r) if s > gr[0] else []]
            for n,s,i,r in v.recover(directory,alg,first=gr[0]-1,last=gr[1],
                                     limit=27,bottom=st[0]) if n <= st[1]]
    assert len(cols) == 1889
    with TemporaryDirectory() as tmp:
        p = Path(tmp)
        setup['source'](p)
        with (p/'in').open('w') as f:
            setup['driver']['tables'](f,alg)
            v.primary(f,cols,alg,limit=27)
        setup['driver']['run'](p/'in',here/'d138.hpp',stems=st,grades=gr,
                               widths=widths,max_gap=len(widths),limit=27,
                               extended=True,charts=False)


def products(directory):
    path = here.parent / '60-products15/verify.py'
    code = path.read_text().split('def test_products(')[0]
    assert code.count('limit = 84') == 1
    ns = {'__file__':str(path)}
    exec(compile(code.replace('limit = 84','limit = 50'),str(path),'exec'),ns)
    groups = ns['groups']
    for s in range(1,17):
        for n,j,row in ns['read'](directory,s):
            assert j == len(groups[n,s])
            groups[n,s].append((n,s,j))
            ns['raw'][n,s,j] = row
    chart = ns['load_s0']()
    assert [(i,b['l']) for i,b in enumerate(chart['bullets'])
            if (round(b['x']),round(b['y']))==(44,4)] == [(241,9000)]
    dims = Counter(tuple(map(int,row.split()[:2])) for row in
                   (ns['root']/'data/resolutions/lin45.ids').read_text().splitlines())
    bits, basis = ns['bits'], ns['basis']
    offsets, matrices = ns['offsets'], ns['matrices']
    column, multiply, act = ns['column'], ns['multiply'], ns['act']

    # Lift either a one-cell input or the bottom of a cone of eta.
    # The second component in the latter calculation is shifted by two.
    def lift(n,s,mask,cone=False):
        assert mask and mask < 1 << len(groups[n,s])
        shifts = (0,2) if cone else (0,)
        entries, values = {}, defaultdict(int)
        for x in groups[n,s]:
            entries[x,0] = (mask >> x[2]) & 1
        births = defaultdict(list)
        for t in range(49):
            size = len(basis[t])
            offsets[0,t] = [(0,0,(1<<size)-1)]
            ker = [1<<i for i in range(size)] if t else []
            for r in range(1,min(4,t+1)+1):
                if r <= t:
                    solve, ker, first = ns['extend'](t,r,births[r],ker)
                    assert len(matrices[r,t])-first == dims[t-r,r]
                for w in shifts:
                    for y in groups[n+t-r+w,s+r]:
                        rhs = 0
                        for x,d,v in column(y):
                            u = entries.get((x,w),0)
                            if u:
                                rhs ^= multiply(r-1,t-d,d,v,u)
                            bottom = entries.get((x,0),0)
                            if not (w and bottom):
                                continue
                            # Cartan. Exactly one Sq in the word takes
                            # the bottom of the cone to its top by Sq^2.
                            for j in bits(v):
                                word = basis[d][j]
                                for i,a in enumerate(word):
                                    if a < 2:
                                        continue
                                    z, degree = bottom,t-d+2
                                    for b in reversed(word[:i]+(a-2,)+word[i+1:]):
                                        if b:
                                            z = act(r-1,degree,b,z)
                                            degree += b
                                    rhs ^= z
                        if t < r:
                            assert rhs == 0
                            continue
                        residual,u = solve(rhs)
                        assert not residual
                        if u:
                            entries[y,w] = u
                        if (t,r)==(48,4) and u >> first:
                            assert u >> first == 1
                            values[w] |= 1 << y[2]
        return tuple(values[w] for w in shifts)

    assert lift(122,8,1) == (5,)
    assert lift(120,10,1) == (1,)
    assert lift(121,12,5,True) == (2,11)
    assert len(groups[123,12]) == 5
    assert [lift(123,12,1<<j)[0] for j in range(5)] == [3,8,2,8,0]
    print('PASS g_2 primary products, including the Cartan contribution')


if __name__=='__main__':
    if len(sys.argv)==1:
        high()
    else:
        source = Path(sys.argv[1])
        if 'small' not in sys.argv:
            products(source)
        if 'products' not in sys.argv:
            small(source)
