"""Replay the primary right-product test for the fourth differential at 164.

Pass a directory with dg1.bin through dg31.bin from the archived
work/src/compact.cpp for the three-sphere, run with arguments 201 31 3 0.
The computation includes the nonzero sigma control on the source.
"""
from collections import Counter
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError('Keep assertions enabled')


def main(directory):
    path = Path(__file__).resolve().parents[1] / '60-products15/verify.py'
    code = path.read_text().split('    assert nonzero ==')[0]
    # Use the resolution and comparison of section 60. Restrict to the
    # two specified input units, omit its h4 control and extend filtration.
    changes = [
        ('limit = 84', 'limit = 54'),
        ('min(7, t)', 'min(16, t)'),
        ('if N == 200:', 'if False:'),
        ('if x not in support[s]:', 'if x not in sources or x not in support[s]:'),
    ]
    for old, new in changes:
        assert code.count(old) == 1
        code = code.replace(old, new)
    sources = {(164, 11, 2), (163, 15, 1)}
    ns = {'__file__': str(path), 'sources': sources}
    exec(compile(code + '    return sorted(nonzero)\n', str(path), 'exec'), ns)
    groups = ns['groups']
    for s in range(1, 32):
        for n, j, row in ns['read'](directory, s):
            assert j == len(groups[n, s])
            groups[n, s].append((n, s, j))
            ns['raw'][n, s, j] = row
    ids = ns['root'] / 'data/resolutions/lin45.ids'
    stable = Counter(tuple(map(int, r.split()[:2])) for r in ids.read_text().splitlines())
    tests = []
    for n, s, j in sorted(sources):
        assert groups[n, s][j] == (n, s, j)
        for w, r in sorted(stable):
            if 0 <= w <= 201-n and 1 <= r <= 16:
                tests.append((n+w, s+r, -1, {(n, s)}))
    assert ns['test_products'](tests) == [((164, 11, 2), (171, 12, 2), 1)]
    print('PASS all tested target products vanish. The source has sigma product 4.')


if __name__ == '__main__':
    main(Path(sys.argv[1]))
