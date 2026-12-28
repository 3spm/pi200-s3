"""Elementary changes of basis in an ordinary signed window over F_2."""
from collections import defaultdict


def bits(mask):
    while mask:
        yield (mask & -mask).bit_length() - 1
        mask &= mask - 1


def change(columns, chart, *changes):
    """Replace a unit by a mask containing that unit, in the order given.

    A change is (stem, filtration, unit, mask). Units are powers of two.
    The coordinate transformation is its own inverse. Primary matrices
    have inputs on the right. Apply the inverse on their outputs and
    the forward transformation on their inputs. A chart may be partial.
    """
    for a, b, unit, mask in changes:
        assert unit > 0 and unit == unit & -unit and mask > 0 and mask & unit
        rest = mask ^ unit
        idx = unit.bit_length() - 1

        def convert(n, s, x):
            return x ^ rest if (n, s) == (a, b) and x & unit else x

        primary = {}
        for n, s, i, terms in columns:
            row = defaultdict(int)
            for d, j, value in terms:
                row[d, j] ^= value
                if (n + 1 - d, s - 1) == (a, b) and (rest >> j) & 1:
                    row[d, idx] ^= value
            primary[n, s, i] = row
        for j in bits(rest):
            for key, value in primary[a, b, idx].items():
                primary[a, b, j][key] ^= value
        columns = [[n, s, i, [[d, j, v] for (d, j), v in sorted(row.items()) if v]]
                   for (n, s, i), row in primary.items()]

        if chart.split() == ['-1', '-1']:
            continue
        second, third, end = chart.split('-1\n')
        assert not end.strip()
        # The second chart is indexed by individual basis vectors.
        rows = {}
        for line in second.splitlines():
            n, s, i, length, *terms = map(int, line.split())
            assert len(terms) == 2 * length
            row = defaultdict(int)
            for t, y in zip(terms[::2], terms[1::2]):
                row[t] ^= convert(n - 1, s + 2, y)
            assert (n, s, i) not in rows
            rows[n, s, i] = row
        key = a, b, idx
        if key in rows:
            if any((a, b, j) not in rows for j in bits(rest)):
                del rows[key]
            else:
                for j in bits(rest):
                    for t, y in rows[a, b, j].items():
                        rows[key][t] ^= y
        out = []
        for (n, s, i), row in rows.items():
            terms = [v for t, y in sorted(row.items()) if y for v in (t, y)]
            out.append((n, s, i, len(terms) // 2, *terms))
        out.append((-1,))
        # A third chart row records an input, its image, and a basis
        # of allowed changes to that image by earlier boundaries.
        for line in third.splitlines():
            n, s, x, length, *v = map(int, line.split())
            k = 2 * length
            assert len(v) == k + 1 + v[k]
            for j in [*range(1, k, 2), *range(k + 1, len(v))]:
                v[j] = convert(n - 1, s + 3, v[j])
            out.append((n, s, convert(n, s, x), length, *v))
        out.append((-1,))
        chart = ''.join(' '.join(map(str, row)) + '\n' for row in out)
    return columns, chart
