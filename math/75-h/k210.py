"""Replay the stable kappa and nu tests for the proposed ninth source."""
from tempfile import TemporaryDirectory
import g212 as g

if not __debug__:
    raise RuntimeError('Keep assertions enabled.')


def load():
    S = g.load()
    p = g.st.Product.__new__(g.st.Product)
    p.A = g.st.Algebra(21)
    p.M = S
    p.S = g.st.Resolution(g.st.res/'lin38.res', hi=20)

    def cols(n, s, k=14, r=4):
        return [p.multiply(n, s, 1 << i, k, r, 0) for i in range(len(S.rows[n, s]))]
    assert cols(195, 34) == [2, 4]
    assert cols(196, 25) == [0]*4
    assert cols(196, 26) == [0, 0, 0, 0, 16, 0]
    assert cols(197, 25) == [0, 16, 0, 0, 0, 0]
    assert cols(199, 29) == [0, 0, 8, 0, 32, 0]
    assert cols(199, 31) == [4, 40, 8, 16, 32, 0, 0, 0]
    assert cols(189, 24, 7, 1) == [10, 0, 0, 8, 0, 0]
    assert cols(189, 24, 3, 1) == [1, 0, 0, 0, 0, 0]
    assert cols(192, 25, 19, 3) == [0]*3
    assert cols(195, 34, 15, 2) == [0, 0]
    assert cols(195, 35, 15, 2) == [0]*4
    assert cols(196, 26, 15, 2) == [0]*6
    print('PASS stable products for the two displacements', flush=True)
    return S


def run():
    d = g.load_s0()
    def loc(i):
        b = d['bullets'][i]
        return round(b['x']), round(b['y'])
    assert loc(17761) == (211, 30) and loc(18231) == (210, 33)
    assert {'i':17761, 'r':3, 'j':[18231]} in d['diffs']
    e = g.base.e
    e.load = load
    e.stems = (174, 216)
    e.grades = (23, 38)
    e.widths = tuple(range(19, 7, -1))
    with TemporaryDirectory() as td:
        tmp = g.Path(td)
        g.base.source(tmp)
        e.st.run.__globals__['source'] = tmp
        e.run(g.here/'k210.hpp')


if __name__ == '__main__':
    run()
