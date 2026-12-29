"""Use the upper comparison input to evaluate left Hopf multiplication."""
from pathlib import Path
import gzip
import json
import subprocess
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError('Keep assertions enabled')

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / '60-targets15'))
import upper


def main():
    dimensions, entries = upper.compare()
    assert dimensions[200, 21] == 6 and dimensions[199, 21] == 5
    for j in range(5):
        assert entries[200, 21, j, 1] ^ entries[200, 21, j, 4] == (20 >> j & 1)
    src = here.parent / '70-grade21/primary.json.gz'
    raw = json.loads(gzip.decompress(src.read_bytes()))
    assert dimensions[199, 31] == 7 and dimensions[200, 32] == 9
    right = [0] * 7
    for n, s, i, col in raw:
        if (n, s) == (200, 32):
            for degree, j, op in col:
                if degree == 2:
                    assert op == 1
                    right[j] ^= 1 << i
    assert right == [0, 0, 128, 0, 0, 0, 256]
    print('PASS R on X21[18] and right eta at Y31', flush=True)
    with TemporaryDirectory() as tmp:
        src, alg, exe = (Path(tmp) / n for n in ('res', 'tables', 'left'))
        upper.resolution(src, None)
        upper.comparison.powers(alg, upper.Algebra(12))
        subprocess.run(['c++', '-std=c++17', '-O3', '-I', upper.comparison.data / 'baer',
                        here / 'left.cc', '-o', exe], check=True)
        subprocess.run([exe, alg, src], check=True)


if __name__ == '__main__':
    main()
