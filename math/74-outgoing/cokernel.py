"""Check the two abstract towers of cokernel.md with elements as binary masks."""
from itertools import combinations_with_replacement

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def group(i):
    return range(4 if i == 20 else 2 if 13 <= i < 27 else 1)


def double(cyclic, i, x):
    return 2 * x % 4 if cyclic and i == 20 else 0


def restrict(i, j, x):
    assert i <= j and x in group(j)
    for t in range(j, i, -1):
        if t == 21:
            x *= 2
        elif t == 20:
            x %= 2
        elif t == 13:
            x = 0
        assert x in group(t - 1)
    return x


def image(i, j, cyclic, kind="ordinary"):
    sources = group(j)
    if kind == "kernel":
        sources = [x for x in sources if not double(cyclic, j, x)]
    result = {restrict(i, j, x) for x in sources}
    if kind == "quotient" and cyclic and i == 20:
        return {x % 2 for x in result}
    return result


def double_size(i, j, cyclic):
    subgroup = image(i, j, cyclic)
    doubles = {double(cyclic, i, x) for x in group(i)}
    return len(doubles) // len(doubles & subgroup)


for i, j in combinations_with_replacement(range(12, 28), 2):
    rank = int(13 <= i <= j < 21) + int(20 <= i <= j < 27)
    for cyclic in (False, True):
        assert len(image(i, j, cyclic)) == 2 ** rank
        for x in group(j):
            assert double(cyclic, i, restrict(i, j, x)) == restrict(i, j, double(cyclic, j, x))
        assert double_size(i, j, cyclic) == 1 + int(cyclic and (i, j) == (20, 27))
        assert len(image(i, j, cyclic, "kernel")) == 2 ** (
            int(13 <= i <= j < 21 - cyclic) + int(20 <= i <= j < 27))
        assert len(image(i, j, cyclic, "quotient")) == 2 ** (
            int(13 <= i <= j < 21) + int(20 + cyclic <= i <= j < 27))
print("PASS ordinary lengths, shorter cokernels, distinct doubling ranks and both Moore tests")


def stage(i):
    return range(1 if i < 13 else 2 if i < 19 else 4 if i == 19 else
                 8 if i == 20 else 4 if i < 27 else 2)


def twice(i, x):
    return (2 * x) % 4 if i in (19, 20) else 0


def project(i, j, x, eps):
    for t in range(j, i, -1):
        if t == 27:
            x *= 1 + 2 * eps
        elif t == 21:
            x *= 2
        elif t == 20:
            x %= 4
        elif t == 19:
            x %= 2
        elif t == 13:
            x = 0
        assert x in stage(t - 1)
    return x


for i, j in combinations_with_replacement(range(12, 28), 2):
    sizes = []
    for eps in (0, 1):
        doubles = {twice(i, x) for x in stage(i)}
        proj = {x: project(i, j, x, eps) for x in stage(j)}
        assert all(twice(i, y) == proj[twice(j, x)] for x, y in proj.items())
        ordinary = set(proj.values())
        torsion = {y for x, y in proj.items() if not twice(j, x)}
        reduced = {y & ~2 if i in (19, 20) else y for y in ordinary}
        sizes.append((len(ordinary), len(torsion), len(reduced)))
        assert len(doubles) // len(doubles & ordinary) == 1 + int(eps and (i, j) == (20, 27))
    assert sizes[0][:2] == sizes[1][:2]
    assert sizes[0][2] + int((i, j) == (20, 27)) == sizes[1][2]
print("PASS identical ordinary and torsion image lengths, identical shorter reductions, distinct cokernels")
