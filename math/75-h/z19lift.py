"""The initial degree-201 symbols and the two obstruction coordinates."""
from pathlib import Path
import h30B
import w23edge

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent


def primary(dim, rows):
    h30B.check(dim, rows)
    assert dim[201, 19] == 5 and dim[201, 18] == 8
    assert [rows[202, 19, j, 2] for j in range(5)] == [0, 1, 1, 0, 0]
    for i in (1, 4, 5, 6, 7):
        assert all(rows[201, 18, j, i] == 0 for j in range(dim[200, 18]))
    print("PASS R W19[4] = Z19[6] and the five zero columns at 18")
    second, third, end = (here.parent/'45-no15/ordinary.txt').read_text().split('-1\n')
    assert not end
    for s, k in ((18, 8), (19, 5)):
        def select(block):
            return [list(map(int, line.split()[2:])) for line in block.splitlines()
                    if line.startswith(f'201 {s} ')]
        assert select(second) == [[i, 0] for i in range(k)]
        expected = [[1 << i, 0, 0] for i in range(k)]
        if s == 19:
            expected[0] = [1, 1, 0, 4, 0]
        assert select(third) == expected
    print("PASS second and third tests in degree 201 at 18 and 19")


def marked(dim, rows):
    # The same two-block construction as at 31, with the earlier primary data.
    text = Path(w23edge.__file__).read_text().split("if __name__")[0]
    for old, new in (
        ('187, 204, 26, 36', '192, 204, 17, 26'),
        ("('44-doubling/primary28'", "('45-no15/primary','44-doubling/primary28'"),
        ("('44-doubling/ordinary28'", "('45-no15/ordinary','44-doubling/ordinary28'"),
        ('len(cells)==2037', 'len(cells)==1106'),
        ('secondary_width=15, keep_width=13', 'secondary_width=12, keep_width=11'),
        ('0,21,13,11,9,7,5', '0,21,11,9,7,5,3'),
        ('w23edge.hpp', 'z19lift.hpp'),
    ):
        assert text.count(old) == 1
        text = text.replace(old, new)
    ns = {'__file__': str(here/'w23edge.py')}
    exec(compile(text, str(here/'w23edge.py'), 'exec'), ns)
    ns['mixed'](dim, rows)


if __name__ == '__main__':
    data = h30B.comparison(32)
    primary(*data)
    marked(*data)
