"""Check chart products and the change-free rank argument for kappa bar-kappa."""
from collections import defaultdict
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent
sys.path[:0] = [str(here.parent/'41-incoming37'),
                str(here.parent/'32-prime2-dec26-cut37-lemmas')]
import stable as st
from verify_cut37 import load_s0


def main():
    data = load_s0()
    cells = data['bullets']
    loc = {i: tuple(round(c[j]) for j in ('x','y')) for i,c in enumerate(cells)}
    groups = defaultdict(list)
    for i,u in loc.items():
        groups[u].append(i)

    def group(n,s,first,levels):
        indices = list(range(first,first+len(levels)))
        assert groups[n,s] == indices
        assert [cells[i]['l'] for i in indices] == levels
        # Independence is checked on the monomial basis, not the Lin one.
        span = {0}
        for i in indices:
            mask = sum(1 << j for j in cells[i]['b'])
            assert 0 < mask < (1 << len(indices)) and mask not in span
            span |= {v ^ mask for v in span}

    def prod(i,w,r,*js):
        assert [w,r] in data['degs_factors']
        n,s = loc[i]
        products = [p['p'] for p in data['prods'].get(str(i),[])
                    if p['p'] and loc[p['p'][0]] == (n+w,s+r)]
        assert products == ([list(js)] if js else [])
        assert all(loc[j] == (n+w,s+r) for j in js)

    def diff(i,r,*js):
        assert {'i':i, 'r':r, 'j':list(js)} in data['diffs']
        n,s = loc[i]
        assert all(loc[j] == (n-1,s+r) for j in js)

    group(174,26,9687,[2,9994,9996,9998,9998,9998])
    group(195,28,13852,[2,9993,9998,9998])
    group(194,30,14033,[2,2,3,9978,9996,9998,9998,9998,9998])
    prod(9688,1,1)
    prod(9688,20,4,14035,14036)
    diff(13854,2,14033)
    diff(13855,2,14034)
    p = st.Product.__new__(st.Product)
    p.S = p.M = st.Resolution(st.res/'lin38.res')
    p.A = st.Algebra(21)
    assert len(p.S.rows[20,4]) == 1
    assert [p.multiply(174,26,1 << j,20,4)
            for j in range(len(p.S.rows[174,26]))] == [2,4,4,8,32,0]
    # Necessary conditions for a lift through 34 from moore.md.
    for v in range(64):
        if v & ~(2|4|8|32) or v & 2 or bool(v&4) != bool(v&32):
            continue
        if v not in (0,8):
            assert v & 4
    print("PASS g on 9688 is outside the second image and forces the eta test")

    group(175,28,10177,[2,2,3,9997,9998])
    group(175,29,10364,[2,2,9000,9000,9997])
    group(175,30,10568,[9998])
    group(174,31,10569,[3])
    group(174,32,10742,[2,3,9998,9998])
    diff(10037,2,10177)
    diff(10038,2,10178)
    diff(9840,3,10178,10179)
    diff(10181,2,10369)
    diff(10180,3,10569)
    diff(10175,2,10364)
    diff(10176,2,10364,10365)
    diff(10368,3,10743)
    diff(10568,2,10742)
    assert loc[7777] == (161,25) and cells[7777]['l'] == 9000
    prod(7777,14,4,10366)
    prod(10366,20,4,14821)
    diff(14600,2,14821)
    print("PASS eta corrections through 32 and kappa on 7777")

    prod(10366,3,1)
    prod(10367,3,1,11085)
    group(178,30,11084,[2,9000,9997,9998])
    group(179,28,10879,[9996,9997,9998])
    group(179,27,10721,[2,9943,9996,9998])
    group(179,26,10559,[9000,9998])
    group(179,25,10350,[9000])
    diff(10881,2,11084)
    diff(10724,2,10882)
    diff(10560,2,10725)
    print("PASS nu on 10367 survives all arrivals from grades 25 and later")

    group(176,21,9184,[9996,9997,9998,9998])
    prod(9184,20,4)
    prod(9185,20,4)
    diff(9186,2,9345)
    diff(9187,2,9346)
    group(162,16,6826,[2,9991,9997])
    for i in (6826,6827,6828):
        prod(i,14,4)
    group(162,15,6677,[2,3,9998])
    diff(6555,2,6677)
    diff(6449,3,6678)
    diff(6679,2,6829)
    print("PASS no incoming through length 8 on 10366 or length 10 on 7777")

    def strip(n,lo,hi,expected):
        assert [(s,i,cells[i]['l']) for s in range(lo,hi+1)
                for i in groups[n,s]] == expected
    strip(21,5,40,[(5,78,9000)])
    prod(42,7,1)
    strip(35,0,6,[(5,162,9000)])
    strip(37,0,7,[(3,161,9000),(5,182,9000),(6,192,4),
                  (7,204,3),(7,205,4)])
    strip(42,0,7,[(6,242,9000),(7,252,9000)])
    strip(37,9,40,[(9,227,2),(10,234,2),(11,246,9998),
                   (12,253,9998),(13,262,4)])
    for i,r,j in [(215,2,227),(226,2,234),(246,2,254),(253,2,263),
                  (233,4,262)]:
        diff(i,r,j)
    for n,lo in [(21,5),(37,9)]:
        assert not any(loc[i][0] == n and loc[i][1] > 40 for i in loc)
    print("PASS the tail tests for 2, eta squared, nu and sigma")


if __name__ == '__main__':
    main()
