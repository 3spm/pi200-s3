"""Read the mixed Moore and coevaluation columns of §70."""
from pathlib import Path
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Keep assertions enabled")


def comparison(last=30):
    path = Path.cwd()/'math/70-grade21/comparison70.py'
    text = path.read_text().split('    for k, mask in enumerate')[0]
    assert text.count('x.s>30') == 2
    text = text.replace('x.s>30', f'x.s>{last}')
    namespace = {'__file__': str(path)}
    exec(compile(text + '    return dim, rows\n', str(path), 'exec'), namespace)
    with TemporaryDirectory() as tmp:
        return namespace['transfer'](Path(tmp))


def check(dim, rows):
    t = rows[198, 14, 1002, 2]

    def entry(k, n, s, i, j):
        return rows[n, s, 1000*k+j, i]

    def bottom(n, s, i, j):
        return entry(1, n, s, i, j) ^ entry(2, n, s, i, j) ^ ((t ^ 1) if i == j else 0)

    assert dim[200, 19] == 5
    for i in range(dim[200, 30]):
        assert entry(0, 200, 30, i, 0) == int(i == 0)
        assert entry(1, 200, 30, i, 0) == (t if i == 0 else 0)
    for i in range(dim[199, 30]):
        assert bottom(199, 30, i, 0) == 0
    for j in (0, 4):
        for i in range(dim[200, 19]):
            assert bottom(200, 19, i, j) == 0
        for i in range(dim[201, 19]):
            assert entry(0, 201, 19, i, j) == 0
    for i, mask in ((0, 17), (2, 24), (3, 16)):
        for j in range(dim[200, 18]):
            assert entry(0, 201, 18, i, j) == ((mask >> j) & 1)
    for i in range(dim[199, 32]):
        assert bottom(199, 32, i, 1) == 0
    for i in range(dim[200, 32]):
        assert entry(0, 200, 32, i, 1) == 0
    print('PASS coevaluation rows at 32, 30 and 19 and R at 18')


if __name__ == '__main__':
    check(*comparison(32))
