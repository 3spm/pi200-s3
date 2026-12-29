"""Necessary equations on primary comparisons of unstable sphere resolutions."""
from collections import defaultdict
from functools import cache
from itertools import groupby

from lower import primary
from primary214 import bits, count, read, words

width = 9
algebra = primary.Algebra(width)


def excess(x):
    return sum((x >> j) & 63 for j in range(0, x.bit_length(), 6))


@cache
def encode(d, size, value):
    if d > width:
        # Only retained at powers of two. The first bit reads Sq^d.
        assert not d & (d-1) and size == count(d,d)
        return value & 1
    result = 0
    for j in bits(value):
        result ^= algebra.sq(words(d)[size-1-j])
    return result


class Resolution:
    """Store ordinary operations through width, then just indecomposables."""

    def __init__(self, path, m, top, last):
        self.m, self.top, self.last = m, top, last
        self.cells = defaultdict(list)
        self.cells[m,0].append((m,0,0))
        self.diff = {(m,0,0): []}
        for s in range(1,last+1):
            for n, rows in groupby(read(path,s), lambda v: v[0]):
                if n > top:
                    break
                offsets = []
                start, bound = 0, (n+s)//2
                for a in range(m,n+1):
                    old = self.cells.get((a,s-1))
                    if not old:
                        continue
                    d = n+1-a
                    size = count(d,bound)
                    if d <= width or (not d & (d-1) and d <= bound):
                        mask = (1 << size)-1 if d <= width else 1
                        offsets.extend((p,d,size,start+j*size,mask) for j,p in enumerate(old))
                    start += len(old)*size
                for _,i,row in rows:
                    assert not (row >> start)
                    q = (n,s,i)
                    assert len(self.cells[n,s]) == i
                    self.cells[n,s].append(q)
                    self.diff[q] = [(p,d,encode(d,size,value)) for p,d,size,k,mask in offsets
                                    if (value := (row >> k) & mask)]

    def square(self, n, s, d):
        assert not d & (d-1) and n+s >= d
        assert n+d-1 <= self.top and s+1 <= self.last
        result = [0]*len(self.cells[n,s])
        for q in self.cells[n+d-1,s+1]:
            for p,k,v in self.diff[q]:
                if k == d and v & 1:
                    result[p[2]] |= 1 << q[2]
        return result


@cache
def entries(d, value, e, reverse, variable_degree, result_degree):
    """Pairs of Milnor indices in the map entry and its product."""
    if d > width:
        assert e == 0 and value == 1
        return [(0,0)] if d <= result_degree else []
    pairs = []
    for i, b in enumerate(algebra.base[e]):
        if excess(b) > variable_degree:
            continue
        op = (algebra.mulvec(1 << i,value,e,d) if reverse else
              algebra.mulvec(value,1 << i,d,e))
        for k in bits(op):
            if excess(algebra.base[e+d][k]) <= result_degree:
                pairs.append((i,k))
    return pairs


class Equations:
    def __init__(self):
        self.pivots = {}

    def add(self, row):
        while row:
            k = max(row)
            assert k, "Inconsistent chain equations"
            if k not in self.pivots:
                self.pivots[k] = row
                return
            row ^= self.pivots[k]

    def forced(self, row):
        while row and (k := max(row)):
            assert k in self.pivots, "Undetermined coefficient"
            row ^= self.pivots[k]
        return int(bool(row))


class Comparison:
    """Dual chain map with unshifted input coordinates and shifted output."""

    def __init__(self, src, dst, nmax, fmax, dn, ds, seed=1, band=width):
        assert nmax <= src.top and fmax <= src.last
        assert nmax+dn <= dst.top and fmax+ds <= dst.last
        self.src, self.dst, self.shift = src,dst,(dn,ds)
        self.nmax, self.fmax = nmax, fmax
        self.eq = eq = Equations()
        loops = int(ds == -1)
        assert 6 <= band <= width
        assert dn+ds >= -loops
        shifted = {(a-dn,s-ds,i): col for (a,s,i),col in dst.diff.items()
                   if src.m <= a-dn <= nmax and 0 <= s-ds <= fmax}
        order = sorted(shifted)
        self.labels = labels = {}
        total = 1
        for group in ([0], range(1,band)):
            for q in order:
                n,s,_ = q
                for e in group:
                    labels[q,e] = total
                    total += len(src.cells[n-e,s])*len(algebra.base[e])
        if loops:
            # Lift the top square before looping. For S^7, Sq^7 = Sq^3 Sq^4.
            assert src.m in (4,7) and dst.m-dn == 2*src.m-1
            q = (dst.m-dn,1,0)
            assert q in shifted
            e0 = src.m-4
            for e in range(band):
                for p in src.cells[q[0]-e,1]:
                    for j in range(len(algebra.base[e])):
                        var = labels[q,e] + p[2]*len(algebra.base[e]) + j
                        eq.add({0,var} if e == e0 and j == 0 else {var})
        else:
            bottom = [q for q in order if q[:2] == (src.m,0)]
            assert 0 < seed < 1 << len(bottom)
            for q in bottom:
                x = labels[q,0]
                eq.add({0,x} if seed >> q[2] & 1 else {x})

        for q in order:
            n,s,_ = q
            if not s:
                continue
            rows = defaultdict(set)
            for (a,t,i),d,v in shifted[q]:
                p = (a-dn,t-ds,i)
                if p not in shifted:
                    continue
                if d > band:
                    if d & (d-1) or not v & 1:
                        continue
                    v = 1
                for e in range(max(1,band+1-d)):
                    for z in src.cells[p[0]-e,s-1]:
                        deg = z[0]+z[1]-loops
                        k = labels[p,e] + z[2]*len(algebra.base[e])
                        for j,b in entries(d,v,e,False,min(deg,width),deg):
                            rows[z,b] ^= {k+j}
            for e in range(band):
                for p in src.cells[n-e,s]:
                    k = labels[q,e] + p[2]*len(algebra.base[e])
                    deg = p[0]+p[1]-loops
                    for z,d,v in src.diff[p]:
                        if e+d > band:
                            if e or d & (d-1) or not v & 1:
                                continue
                            v = 1
                        for j,b in entries(d,v,e,True,min(deg,width),z[0]+z[1]-loops):
                            rows[z,b] ^= {k+j}
            for row in rows.values():
                eq.add(row)

    def scalar(self, n, s, mask):
        assert n <= self.nmax and s <= self.fmax
        assert 0 <= mask < 1 << len(self.src.cells[n,s])
        dn,ds = self.shift
        value = 0
        for _,_,i in self.dst.cells[n+dn,s+ds]:
            k = self.labels[(n,s,i),0]
            value |= self.eq.forced({k+j for j in bits(mask)}) << i
        return value

    def columns(self, n, s):
        return [self.scalar(n,s,1 << i) for _,_,i in self.src.cells[n,s]]
