"""Joint rank bounds and ordinary columns used at grade 22."""
import sys
from pathlib import Path


def add(rows, model):
    extra, ends = (model[k] for k in ('extra', 'ends'))
    x = ends(21) + ['i21']
    extra(rows, 'nu test at 22', 1, x, (-1, ['I12', 'I13']))
    extra(rows, 'nu and R from grade 13', -2, x, (-1, ['a13', 'I12', 'I13']))
    extra(rows, 'nu and R to grade 14', -1, x, ['z12'], (-1, ['a14', 'I12', 'I13', 'I14']))
    extra(rows, 'nu and R from 13 and 14', -4, x, ['z12'], (-1, ['a13', 'a14', 'I12', 'I13', 'I14']))


def columns(chart):
    # The three eventual corrections to a sigma product.
    assert chart.sig(196, 20) == [0, 0, 0]
    for x in (1, 2, 4):
        assert chart.hidden(196, 20, 8, x) == {}
    assert chart.sig(196, 21) == [0, 16]
    assert chart.nu(200, 21) == [24, 16, 0, 0, 0, 0]
    assert chart.d(201, 19) == [0]*5
    assert not chart.equal3(201, 18)
    print('PASS hidden sigma columns through 22 and the nu comparison at 21')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit('Run python3 -B math/47-nu22/verify.py ARCHIVE')
    sys.path.insert(0, str(Path(sys.argv[1]).resolve() / 'bounds_20261220/proofs'))
    import chartcalc
    columns(chartcalc)
