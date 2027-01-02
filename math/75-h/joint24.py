"""The primary column used to remove the obstruction at 22."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path.cwd() / 'math/75-h'))
import h30B


def confirm(dim, rows):
    assert dim[201, 19] == 5 and dim[200, 19] == 5
    assert all(rows[201, 19, j, 0] == 0 for j in range(5))
    print("PASS R Z19[1] = 0")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Keep assertions enabled')
    confirm(*h30B.comparison())
