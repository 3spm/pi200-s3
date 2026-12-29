"""Recompute the stable Moore obstruction spaces in two primary bases."""
import io
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from collections import defaultdict

if not __debug__:
    raise RuntimeError("Use assertions")
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here.parent / '41-incoming37'))
import stable as st

st.stems = (157, 198)
st.grades = (10, 23)
widths = (16, 15, 13, 11, 9, 7, 5)


def change(edges, replacements):
    """Replace one basis vector by its sum with another, on both ends."""
    for stem, grade, unit, summand in replacements:
        assert unit.bit_count() == summand.bit_count() == 1 and unit != summand
        a, b = unit.bit_length() - 1, summand.bit_length() - 1
        result = defaultdict(int, edges)
        for (n, t, i, m, j), coefficient in edges.items():
            if (n, t, i) == (stem, grade, b):
                result[n, t, a, m, j] ^= coefficient
            if (m, t+1, j) == (stem, grade, a):
                result[n, t, i, m, b] ^= coefficient
        edges = {key: value for key, value in result.items() if value}
    return edges


def inputs():
    tables, primary = io.StringIO(), io.StringIO()
    st.tables(tables, st.Algebra(22))
    st.primary(primary, st.Resolution(st.res / 'q198.res'))
    yield tables.getvalue() + primary.getvalue()

    # st.primary already limits both ends to the requested window.
    rows = iter(primary.getvalue().splitlines())
    cells = [next(rows) for _ in range(int(next(rows)))]
    edges = {}
    for _ in range(int(next(rows))):
        *key, coefficient = map(int, next(rows).split())
        assert len(key) == 5 and tuple(key) not in edges
        edges[tuple(key)] = coefficient
    assert list(rows) == ['-1 -1']
    replacements = [(196, 16, 128, 16), (195, 20, 8, 1), (195, 20, 16, 1),
                    (195, 19, 1, 2), (195, 19, 1, 4)]
    changed = change(edges, replacements)
    assert change(changed, reversed(replacements)) == edges

    # Keep the column order of the second signed computation.
    out = io.StringIO()
    print(len(cells), *cells, len(changed), sep='\n', file=out)
    for key in sorted(changed, key=lambda z: (z[1], z[3], z[4], z[0], z[2])):
        print(*key, changed[key], file=out)
    print(-1, -1, file=out)
    yield tables.getvalue() + out.getvalue()


def main():
    with TemporaryDirectory() as folder:
        path = Path(folder) / 'primary'
        for gap, data in zip((7, 5), inputs(), strict=True):
            path.write_text(data)
            st.run(path, here / 'parity.hpp', stems=st.stems, grades=st.grades,
                   widths=widths[:gap], max_gap=gap, extended=True)
    print('PASS d4 on M(196,15) is parity. Test 25 annihilates all sources from 16 onwards.')


if __name__ == '__main__':
    main()
