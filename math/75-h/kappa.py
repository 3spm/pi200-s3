"""Stable Hopf and Moore tests of the primary kappa product at 34."""
import gzip
import json
from pathlib import Path
import sys
from functools import reduce
from operator import xor

if not __debug__:
    raise RuntimeError("Keep assertions enabled")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent/'32-prime2-dec26-cut37-lemmas'))
from verify_cut37 import RES, Resolution, load_s0

chart = load_s0()
bullets = chart['bullets']


def degree(i):
    b = bullets[i]
    return round(b['x']), round(b['y'])


def mask(indices):
    return sum(1 << i for i in indices)


def bullet(cell, *indices):
    i, = [i for i,b in enumerate(bullets)
          if degree(i) == cell and b['b'] == list(indices)]
    return i


def product(i, factor):
    n,s = degree(i)
    w,r = factor
    assert list(factor) in chart['degs_factors']
    out = 0
    for p in chart['prods'].get(str(i), []):
        if degree(p['p'][0]) == (n+w,s+r):
            assert all(degree(j) == (n+w,s+r) for j in p['p'])
            out ^= reduce(xor, (mask(bullets[j]['b']) for j in p['p']))
    return out


def table(n, s, factor):
    """Recover the product on monomials from products on the staircase."""
    rows = {0: 0}
    for i,b in enumerate(bullets):
        if degree(i) != (n,s):
            continue
        vector = mask(b['b'])
        value = product(i, factor)
        assert vector not in rows
        rows.update({v^vector:r^value for v,r in rows.items()})
    assert set(rows) == set(range(len(rows)))
    return [rows[1 << j] for j in range(len(rows).bit_length()-1)]


def stair(cell, indices, level, image):
    b = bullets[bullet(cell, *indices)]
    assert (b['l'], b['d']) == (level, image)


def main():
    h0, h1, d0 = (0,1), (1,1), (14,4)
    for cell,word,level,image in [
            ((15,1),[7,1],9998,[0]), ((15,2),[0,1,7,1],9997,[0]),
            ((14,3),[0,1,3,2],2,[0]), ((14,4),[8,1],9000,None),
            ((14,5),[0,1,8,1],3,[0]), ((14,6),[0,2,8,1],3,[0])]:
        i, = [i for i in range(len(bullets)) if degree(i) == cell]
        assert chart['basis'][i] == word
        stair(cell,[0],level,image)
    assert all(degree(i)[1] <= 6 for i in range(len(bullets)) if degree(i)[0] == 14)
    print('PASS h4, h0 h4 and kappa in the stable chart')
    S = Resolution(RES/'lin38.res', lo=195, hi=196)
    assert [sum(S.d[y].get(x,0) << i for i,y in enumerate(S.rows[196,34]))
            for x in S.rows[195,33]] == [0,0,8,0,0]
    assert table(195,33,h1) == [0,0,0,0,8]
    assert table(195,33,d0) == [0,0,8,16,96]
    assert table(196,28,d0)[4] == 0
    assert table(196,27,h0).count(16) and set(table(196,27,h0)) == {0,16}
    print('PASS stable products on the leading symbol and the fifth source')

    v = 210,35
    assert table(*v,h0) == [32,0,0,0,0,0,64,128,128]
    for args in [([1],9998,[4]), ([2],9998,[3]), ([3],2,[3]),
                 ([4],2,[2]), ([5],9996,None), ([7,8],9997,[1,2]),
                 ([0,6],9997,None), ([6],9998,[6]), ([8],9998,None)]:
        stair(v,*args)
    assert table(209,36,h0) == [0,0,0,0,0,32,64,0]
    assert table(210,34,h0) == [64,128,256,0]
    stair((210,34), [3],9998,[3])
    print('PASS the stable second image from ker h0 misses monomial 5')

    assert table(209,35,h1) == [0,0,192,0,0]
    assert table(211,33,h0) == [32,0,0,0]
    assert table(211,34,h0) == [32,0,0,0,0,64]
    assert table(210,36,h0) == [0,0,0,0,0,4,8,8]
    stair((211,35), [5,6],9997,None)
    stair((211,35), [6],9998,[2,3])
    for args in [([1],9998,[3]), ([2],9998,[4]), ([3],2,[1]), ([4],2,[2])]:
        stair((211,34),*args)
    # z_7 and z_8 contribute to the unknown column through their sum.
    for a in range(2):
        for b in range(2):
            for c in range(2):
                hz = (a << 5) ^ (b << 6) ^ (c << 7)
                hhz = (a << 2) ^ ((b^c) << 3)
                for unknown in (0,32,64,96):
                    dz = (a^b)*64 ^ c*unknown
                    if dz != 96:
                        continue
                    if hz in (0,192):
                        assert hz == 192 and unknown == 32
                    if hhz == 12:
                        assert hz == 160 and unknown == 32
    print('PASS Moore conditions on a third incoming and a relative half')

    primary = here.parent/'41-incoming37/primary.json.gz'
    rows = json.loads(gzip.decompress(primary.read_bytes()))
    for cell,dim in [((214,36),9),((214,37),8),((214,38),7),((201,34),6)]:
        cols = [t for n,g,i,t in rows if (n,g) == cell]
        assert len(cols) == dim and all(d != 1 for t in cols for d,j,m in t)
    print('PASS primary doubling into U(214,36..38) and U(201,34) vanishes')


if __name__ == '__main__':
    main()
