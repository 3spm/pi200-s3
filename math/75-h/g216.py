"""Verify the two terminal coordinates of a double in stem 216."""
import gzip
import json
from collections import defaultdict
from tempfile import TemporaryDirectory
import g212 as g

if not __debug__:
    raise RuntimeError('Keep assertions enabled.')


def load():
    S = g.load()
    A = g.st.Algebra(22)
    extra = json.loads(gzip.decompress((g.here / 'lin-219.gz').read_bytes()))
    assert len(extra) == 222
    previous = -1
    for serial, k, n, s, j, col in extra:
        assert previous < serial and 217 <= n <= 219 and 27 <= s <= 38
        previous = serial
        x = n, s, j
        assert len(S.rows[n, s]) == j and x not in S.d
        assert sum(len(S.rows[m, s]) for m in range(n + 1)) == k
        assert col == sorted(col) and (s > 27 or not col)
        S.rows[n, s].append(x)
        S.d[x] = {(n + 1 - d, s - 1, i): a for d, i, a in col}
        assert len(S.d[x]) == len(col)
        for d, i, a in col:
            assert 1 <= d <= 21 and 0 < a < 1 << len(A.base[d])
            assert (n + 1 - d, s - 1, i) in S.d
    for _, _, n, s, j, _ in extra:
        if s <= 28:
            continue
        v = defaultdict(int)
        for z, a in S.d[n, s, j].items():
            for h, b in S.d[z].items():
                if n + 2 - h[0] <= 22:
                    v[h] ^= A.mulvec(a, b, n + 1 - z[0], z[0] + 1 - h[0])
        assert not any(v.values())
    p = g.st.Product.__new__(g.st.Product)
    p.M, p.A = S, g.st.Algebra(21)
    p.S = g.st.Resolution(g.st.res / 'lin38.res', hi=20)
    for n, s, col in [(196,25,[1,0,0,0]), (197,27,[0,1,2,0,0,0]),
                      (195,34,[1,4])]:
        assert [p.multiply(n, s, 1 << i, 20, 4)
                for i in range(len(S.rows[n,s]))] == col
    print('PASS 222 additional Lin rows, indices and primary square', flush=True)
    return S


def run(header='g216.hpp'):
    d = g.load_s0()
    def loc(j):
        q = d['bullets'][j]
        return round(q['x']), round(q['y'])
    for i, j, r in [(19514,19800,2), (19515,19801,2), (19287,19802,3)]:
        assert loc(i) == (216, 34-r) and loc(j) == (215, 34)
        assert {'i':i, 'j':[j], 'r':r} in d['diffs']
    for i, j, r in [(18687,18983,2), (18478,18984,3)]:
        assert loc(i) == (217, 30-r) and loc(j) == (216,30)
        assert {'i':i, 'j':[j], 'r':r} in d['diffs']
    print('PASS two independent second images and the third arrow', flush=True)
    e = g.base.e
    e.load = load
    e.stems = (189, 219)
    e.grades = (27, 38)
    e.widths = (19, 18, 16, 14, 12, 10, 9, 8, 7, 6, 5)
    with TemporaryDirectory() as td:
        tmp = g.Path(td)
        g.base.source(tmp)
        p = tmp / 'tower.hpp'
        s = p.read_text()
        key = 'group[m][s+g]) visit(x,y);'
        assert s.count(key) == 1
        p.write_text(s.replace(key, 'group[m][s+g]) if(m+(g-1)/2<=219) visit(x,y);'))
        e.st.run.__globals__['source'] = tmp
        e.run(g.here / header)


if __name__ == '__main__':
    run()
