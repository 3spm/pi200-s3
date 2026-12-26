"""Small finite-source checks using the archived diagonal tensor routines.

Set the import path to the resolve24 directory and select the ordinary
window on triad before constructing a Source. Run each Signed calculation
before constructing the next Source because triad uses a global algebra.
"""
from collections import Counter
from functools import cache
import gzip
import json
import subprocess
import triad as m

if not __debug__:
    raise ValueError("Enable assertions.")


class Source:
    """triad uses cell 4 as its lowest reference cell. Shift the base back."""
    def __init__(self, cells, edges, width, lo, hi, first=7, last=19, limit=21):
        assert width + max(cells) - min(cells) <= limit
        self.shift = 4 - min(cells)
        self.width = m.width = width
        self.last = m.last = last
        m.first = first
        m.lo, m.hi = lo-self.shift, hi-self.shift
        m.degrees = tuple(i+self.shift for i in cells)
        m.edges = {(i+self.shift, j+self.shift) for i, j in edges}
        for f in m.sq, m.act, m.cartan, m.rawcoeff:
            f.cache_clear()
        m.A = m.Algebra(width)
        m.A.mulvec = cache(m.A.mulvec)
        for u in m.degrees:
            for v in m.degrees:
                for a in range(1, v-u):
                    b = v-u-a
                    if a < 2*b:
                        rhs = m.xor(m.act(m.words(a+b)[i], u)
                                    for i in m.bits(m.normal((a, b))))
                        assert m.act((a, b), u) == rhs
        self.K = m.Cone(m.degrees)

    def project(self, n, s, z):
        return self.K.project(n-self.shift, s, {i+self.shift: v for i, v in z.items()})

    def dim(self, n, s):
        return self.K.dim(n-self.shift, s)

    def basis(self, n, s):
        for j in range(self.dim(n, s)):
            z = self.K.unpack(n-self.shift, s, 1 << j)
            yield {i-self.shift: v for i, v in z.items()}

    def boundaries(self, n, s):
        for x in self.K.raw[n+1-self.shift, s-1]:
            r = Counter()
            for y in self.K.raw[n-self.shift, s]:
                if x in self.K.scalar[y]:
                    r[-y[2]-self.shift] ^= 1 << y[3]
            yield (-x[2]-self.shift, 1 << x[3]), r

    def differential(self, n, s, z):
        r = Counter()
        for (u, a), col in self.boundaries(n-1, s+1):
            if a & z.get(u, 0):
                for i, y in col.items():
                    r[i] ^= y
        return {i: y for i, y in r.items() if y}

    def functional(self, n, s, h):
        def dot(z):
            return sum((b & z.get(i, 0)).bit_count() for i, b in h.items()) % 2
        assert not any(dot(v) for _, v in self.boundaries(n, s))
        return sum(dot(v) << j for j, v in enumerate(self.basis(n, s)))

    def write(self, path):
        self.K.write(path)
        rows = path.read_text().splitlines()
        a, b, l, h, count = map(int, rows[0].split())
        rows[0] = f"{a} {b} {l+self.shift} {h+self.shift} {count}"
        for i in range(1, len(rows)):
            n, tail = rows[i].split(' ', 1)
            rows[i] = f"{int(n)+self.shift} {tail}"
        path.write_text('\n'.join(rows)+'\n')


class Signed:
    def __init__(self, case, Q, proofs, work):
        self.work = work
        self.case = case
        self.Q = Q
        self.tests = []
        res = work / (case+'.res')
        rows = work / (case+'.json')
        Q.write(res)
        home = proofs / 'low'
        with (work / (case+'.log')).open('w') as log:
            subprocess.run([work / 'batch', home / 'power28.alg', res, rows,
                            str(Q.width), '3', '6', '0', '180', str(Q.last), '0'],
                           stderr=log, check=True)
        self.R = m.Rows(Q, rows)

    def test(self, n, s, x, functional, bit):
        a = self.Q.project(n, s, x)
        terms = [(n, s, i, j) for i in m.bits(a) for j in m.bits(functional)]
        if not terms:
            assert bit == 0
            return
        self.R.prove(terms, bit)
        self.tests.append((terms, bit))

    def column(self, n, s, x, y):
        v = self.Q.project(n-1, s+2, y)
        for j in range(self.Q.dim(n-1, s+2)):
            self.test(n, s, x, 1 << j, (v >> j) & 1)

    def save(self):
        self.R.display()
        rows = [self.R.p[k] for k in sorted(self.R.used)]
        data = json.dumps(dict(tests=self.tests, rows=rows), separators=(',', ':')).encode()
        (self.work / (self.case+'.proof.gz')).write_bytes(gzip.compress(data, mtime=0))
