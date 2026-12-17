"""Small binary matrices. Columns are integer masks, with coordinate zero first."""
from dataclasses import dataclass


def bits(mask):
    while mask:
        yield (mask & -mask).bit_length() - 1
        mask &= mask - 1


def units(size):
    return [1 << i for i in range(size)]


def apply(columns, mask):
    value = 0
    for i in bits(mask):
        value ^= columns[i]
    return value


def compose(left, right):
    return [apply(left, x) for x in right]


def rows(columns, height):
    output = [0] * height
    for j, col in enumerate(columns):
        for i in bits(col):
            output[i] |= 1 << j
    return output


def dot(x, y):
    return (x & y).bit_count() & 1


class Solver:
    """Low-pivot elimination tracking input combinations."""
    def __init__(self, columns=()):
        self.pivots = {}
        self.kernel = []
        self.original = []
        for x in columns:
            self.append(x)

    def split(self, x):
        value = 0
        while x:
            record = self.pivots.get(x & -x)
            if record is None:
                break
            vector, change = record
            x ^= vector
            value ^= change
        return value, x

    def append(self, x):
        value, remainder = self.split(x)
        value ^= 1 << len(self.original)
        self.original.append(x)
        if remainder:
            self.pivots[remainder & -remainder] = remainder, value
        else:
            self.kernel.append(value)
        return bool(remainder)

    def coordinates(self, x):
        value, remainder = self.split(x)
        if remainder:
            raise ValueError(f'{x} outside span of {self.original}')
        return value

    def contains(self, x):
        return self.split(x)[1] == 0

    def __len__(self):
        return len(self.pivots)


def basis(columns):
    span = Solver()
    return [col for col in columns if span.append(col)]


def rank(columns):
    pivots = {}
    for x in columns:
        while x:
            p = x & -x
            if p not in pivots:
                pivots[p] = x
                break
            x ^= pivots[p]
    return len(pivots)


def kernel(columns):
    return Solver(columns).kernel


def complement(boundaries, cycles):
    span = Solver(boundaries)
    return [c for c in cycles if span.append(c)]


def intersection(left, right):
    return basis(apply(left, k & ((1 << len(left)) - 1)) for k in kernel(left + right))


def annihilator(columns, dimension):
    return kernel(rows(columns, dimension))


@dataclass
class Quotient:
    """Represent a vector space of cycles modulo boundaries in ambient masks."""
    boundaries: list
    reps: list

    def __post_init__(self):
        self.solver = Solver(self.boundaries + self.reps)
        assert not self.solver.kernel

    @classmethod
    def from_spaces(cls, boundaries, cycles):
        boundaries = basis(boundaries)
        cycles = list(cycles)
        reps = complement(boundaries, cycles)
        assert len(boundaries) + len(reps) == rank(cycles)
        return cls(boundaries, reps)

    def project(self, x):
        return self.solver.coordinates(x) >> len(self.boundaries)

    def lift(self, x):
        return apply(self.reps, x)

    def __len__(self):
        return len(self.reps)


def homology(dim, outgoing, incoming):
    assert len(outgoing) == dim
    assert not any(compose(outgoing, incoming))
    return Quotient.from_spaces(incoming, kernel(outgoing))


def induce(source, target, columns):
    assert not any(target.project(apply(columns, x)) for x in source.boundaries)
    return [target.project(apply(columns, x)) for x in source.reps]
