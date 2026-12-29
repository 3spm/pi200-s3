"""Check the sphere coefficient alpha and a third Moore boundary."""
from io import StringIO
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError('Keep assertions enabled')
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / '41-incoming37'))
import stable

stable.stems = (132, 198)
stable.grades = (3, 25)
widths = (16, 15, 13, 11, 9, 7, 5)


def check_labels():
    def labels(name):
        for line in (stable.res / name).read_text().splitlines():
            yield tuple(map(int, line.split()))

    sphere = {(n, s, key): 1 << i
              for n, s, i, _, key in labels('lin38.ids')}
    moore = {(n, s, 1 << i): (cell, sphere[n - cell, s, key])
             for n, s, i, cell, key in labels('q198.ids')
             if (n, s) in ((197, 12), (196, 15))}
    assert moore[197, 12, 1] == (0, 4)
    assert moore[197, 12, 8] == (1, 16)
    assert [moore[196, 15, 1 << i] for i in range(5)] == [
        (0, 1), (0, 4), (1, 4), (1, 8), (1, 128)]


def write_input(path):
    data = StringIO()
    stable.primary(data, stable.Resolution(stable.res / 'lin38.res'))
    lines = data.getvalue().splitlines()
    j = 1 + int(lines[0])
    assert len(lines) == j + 2 + int(lines[j])
    assert lines[-1] == '-1 -1'

    # Sort the primary entries by grade, target, and source for a
    # reproducible elimination order. The cell labels stay fixed.
    def key(line):
        n, s, i, m, k, _ = map(int, line.split())
        return s, m, k, n, i

    lines[j + 1:-1] = sorted(lines[j + 1:-1], key=key)
    with path.open('w') as stream:
        stable.tables(stream, stable.Algebra(22))
        stream.write('\n'.join(lines) + '\n')


if __name__ == '__main__':
    check_labels()
    with TemporaryDirectory() as temp:
        path = Path(temp) / 'input'
        write_input(path)
        stable.run(path, here / 'alpha.hpp', stems=stable.stems,
                   grades=stable.grades, widths=widths, max_gap=len(widths),
                   extended=True)
