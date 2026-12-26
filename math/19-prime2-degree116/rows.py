"""Check the 37 identities against the saved triangular equations."""
from functools import cache
from pathlib import Path
import gzip
import json

if not __debug__:
    raise ValueError("Enable assertions.")


def check(name, expected):
    path = Path(__file__).with_name(name + '.proof.gz')
    data = json.loads(gzip.decompress(path.read_bytes()))

    def key(x):
        return tuple(x) if x is not None else None

    rows = {key(r[-1]): list(map(key, r[:-1])) for r in data['rows']}
    assert (len(data['tests']), len(rows)) == expected
    assert len(rows) == len(data['rows']) and None not in rows

    @cache
    def value(k):
        if k not in rows:
            return frozenset([k])
        v = set()
        for a in rows[k]:
            v.symmetric_difference_update(value(a))
        return frozenset(v)

    for terms, bit in data['tests']:
        v = set()
        for term in terms:
            v.symmetric_difference_update(value(key(term)))
        assert v == ({None} if bit else set())
    print(name, len(data['tests']), 'identities from', len(rows), 'equations')


if __name__ == '__main__':
    check('ordinary', (12, 83))
    check('cone1', (10, 152))
    check('cone2', (9, 57))
    check('cone4', (5, 87))
    check('six', (1, 431))
