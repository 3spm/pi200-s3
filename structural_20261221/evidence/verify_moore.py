"""Check the low-degree Moore E2 rows used in filtration.md in the lambda algebra."""
from functools import lru_cache
from math import comb


def admissible(stem, length, cap):
    if not length:
        if not stem:
            yield ()
        return
    for first in range(min(cap, stem) + 1):
        for rest in admissible(stem - first, length - 1, first * 2):
            yield (first,) + rest


@lru_cache(maxsize=1024)
def normalize(word):
    for j, (a, b) in enumerate(zip(word, word[1:])):
        if b <= 2*a:
            continue
        n = b - 2*a - 1
        out = set()
        for k in range((n + 1)//2):
            if comb(n - k - 1, k) % 2:
                out ^= normalize(word[:j] + (a + n - k, 2*a + 1 + k) + word[j+2:])
        return frozenset(out)
    return frozenset([word])


def differential(tag, word):
    out = set()
    if tag:
        out.update((0, w) for w in normalize((0,) + word))
    for j, a in enumerate(word):
        for k in range(1, a//2 + 1):
            if comb(a - k, k) % 2:
                for w in normalize(word[:j] + (a - k, k - 1) + word[j+1:]):
                    elem = tag, w
                    if elem in out:
                        out.remove(elem)
                    else:
                        out.add(elem)
    return out


def basis(stem, f):
    for tag in (0, 1):
        for w in admissible(stem - tag, f, stem - tag):
            yield tag, w


@lru_cache(maxsize=None)
def sizes(stem, f):
    if f < 0:
        return 0, 0
    dest = {w: j for j, w in enumerate(basis(stem - 1, f + 1))}
    pivots = {}
    dim = 0
    for elem in basis(stem, f):
        dim += 1
        d = differential(*elem)
        dd = set()
        for e in d:
            dd ^= differential(*e)
        assert not dd, (stem, f, elem, d, dd)
        x = sum(1 << dest[e] for e in d)
        while x:
            k = x.bit_length() - 1
            if k in pivots:
                x ^= pivots[k]
            else:
                pivots[k] = x
                break
    return dim, len(pivots)


def e2(stem, f):
    n, out = sizes(stem, f)
    return n - out - sizes(stem + 1, f - 1)[1]


for n, expected in [(8, {2: 1, 3: 1, 4: 1}), (12, {7: 1})]:
    # A(0)-freeness forces f <= n. Two extra zero rows give cross-checks.
    row = [e2(n, f) for f in range(n + 3)]
    print(f'Moore E2 stem {n}, filtrations 0 to {n + 2}', row)
    assert {f: d for f, d in enumerate(row) if d} == expected
assert 14 + 23*8 == 198 and 16 + 23*8 == 200
assert 7 + 23*4 == 99
for d in [12, 196]:
    assert (3**(d//2) - 1) % 16 == 8
print('Degree and filtration checks passed.')
