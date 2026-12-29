"""Check the common annihilator on primary J and R data."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess
import sys

import flags as F

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

sys.path.insert(0, str(F.math / '60-targets15'))
import upper


# Each list entry gives the output stem and filtration, and test bits.
missing = [(199, 21, 10), (199, 32, 2), (200, 21, 2), (200, 30, 1), (200, 34, 2)]


def check_r():
    dimensions, entries = upper.compare()
    for n, s, mask in missing:
        inputs = {(199, 21): [18, 8], (200, 30): [4, 16]}.get((n, s))
        if inputs is None:
            inputs = [1 << i for i in range(dimensions[n+1, s])]
        assert all(0 < u < 1 << dimensions[n+1, s] for u in inputs)
        assert mask < 1 << dimensions[n, s]
        for u in inputs:
            for j in range(dimensions[n, s]):
                if mask >> j & 1:
                    z = 0
                    for i in range(dimensions[n+1, s]):
                        if u >> i & 1:
                            z ^= entries[n+1, s, j, i]
                    assert z == 0
    # The fifth independent coordinate obtained by adjoining R.
    assert entries[200, 30, 0, 0] ^ entries[200, 30, 0, 1] == 1
    print('PASS six annihilators on the stated R inputs and fifth coordinate on R(X30[3])')


def check_j():
    # Reuse the full equation system of section 73, changing only its
    # final list of tests. The free mask skips the complementary bits.
    source = (F.math / '73-doubles/left.cc').read_text()
    head, tail = source.split('    expect(198,28,1,4,8);')
    assert 'squares(i,d)' in head and 'squares(i,d)' not in tail
    for n, s, test in missing:
        head += f"""
    for (int k : loc[{s-1}][{n-1}])
        expect({n-1}, {s-1}, I(1) << G[k].i, 0,
               ((I(1) << loc[{s}][{n}].size())-1) ^ {test});"""
    with TemporaryDirectory() as tmp:
        src, alg, exe, cc = (Path(tmp) / n for n in ('res', 'tables', 'left', 'left.cc'))
        cc.write_text(head + '\n}\n')
        upper.resolution(src, None)
        upper.comparison.powers(alg, upper.Algebra(12))
        subprocess.run(['c++', '-std=c++17', '-O3', '-I', upper.comparison.data / 'baer',
                        cc, '-o', exe], check=True)
        subprocess.run([exe, alg, src], check=True)
    print('PASS six annihilators on all J inputs')


if __name__ == '__main__':
    check_r()
    check_j()
