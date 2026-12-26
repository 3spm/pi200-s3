"""A fourth cycle in stem 201 mapping to mask 1 of U(200,20)."""
import gzip
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError('Use assertions')
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / '25-prime2-filtration24'))
import fourth as f
from fourth import chart, atom, cells, delta


def columns():
    # The [33] test meets the hypotheses of (4) in the grade-24 proof.
    for i in (0, 2):
        assert not chart.d2(201, 20, 1 << i)
    assert not any(chart.d2(201, 21, x) for x in chart.raw(201, 21))
    for y in cells(201, 21):
        assert delta((201, 20, 0), y) == delta((201, 20, 2), y)
    assert not any(delta(x, y) for x in cells(200, 23) for y in cells(200, 24))
    assert not chart.B(201, 20)
    assert chart.D(201, 20, 5) == {2432: 1, 2442: 1}
    assert [chart.d2(201, 22, x) for x in chart.raw(201, 22)] == [{0: 57}] + [{}] * 4
    assert chart.third(201, 21) == ([1, 2], [{0: 12}, {}], [57])
    assert all((x & 33).bit_count() % 2 == 0 for x in (12, 57))
    assert chart.r(201, 20) == [3, 1, 2, 0, 12, 0]
    assert chart.app(chart.r(201, 20), 5) == 1
    assert chart.D(201, 17, 2) == {2225: 8, 2226: 8, 2229: 8}
    assert not chart.B(201, 17)
    assert chart.third(200, 25) == ([1, 2, 4], [{}, {0: 1}, {}], [])
    assert not any(chart.d2(201, 23, x) for x in chart.raw(201, 23))
    assert chart.third(201, 22) == ([2, 4, 8, 16], [{}, {}, {}, {}], [])


def main():
    columns()
    data = json.loads(gzip.decompress((here / 'rows.json.gz').read_bytes()))
    f.data = data
    f.invoke = f.readV()
    target = f.Z(201, 20, 5, 33)
    assert len(data['five']) == 18
    for *spec, k in data['five']:
        target ^= f.relation(5, False, *spec)[k]
    assert all(a[0] != 7 for m in target for a in m)
    W = f.WSystem()
    for shift, key in enumerate(('smw', 'smh')):
        for row in data[key]:
            if row[0] == 'chart':
                assert not shift
                r = f.sphere(*row[1:])
            else:
                r = f.relation(4, shift, *row[:-1])[row[-1]]
            W.add(r)
    print('Four-grade ranks', len(W.p), len(W.tests.rows))
    assert not W.tests.red(W.sub(atom(3, 2432) ^ atom(3, 2442)))
    assert not W.tests.red(W.sub(target))
    print('p2432 = p2442. Test 33 on d4 U(201,20)[5] is zero.')
    print('R U(201,20)[5] = U(200,20)[1].')


if __name__ == '__main__':
    main()
