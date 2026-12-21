"""Coordinate maps for the Adams tower with a mod-two Moore space in the source."""
from functools import cache
from binary import Solver, apply, basis, bits, compose, homology, induce, kernel, units, Quotient


def matrix_sum(matrices, height):
    result = [0] * height
    for vector in matrices:
        for i, entry in enumerate(vector):
            result[i] ^= entry
    return result


def combination(columns, x, height):
    return matrix_sum((columns[i] for i in bits(x)), height)


def left_compose(linear, symbolic):
    result = [0] * len(linear)
    for m, row in enumerate(linear):
        for i in bits(row):
            result[m] ^= symbolic[i]
    return result


def evaluate(matrix, point):
    return [sum(((point & e).bit_count() & 1) << j for j,e in enumerate(col))
            for col in matrix]


def symbols(matrix):
    value = 0
    for column in matrix:
        for e in column:
            value |= e
    return value & ~1


class Moore:
    def __init__(self, data):
        self.data = data

    @cache
    def bottom(self, n, s):
        return kernel(self.data.h[n,s])

    @cache
    def top(self, n, s):
        dim = self.data.dim[n+1,s]
        if dim == 0:
            return Quotient([], [])
        return Quotient.from_spaces(self.data.h[n+1,s-1], units(dim))

    @cache
    def k(self, n, s):
        return self.bottom(n,s) + [0] * len(self.top(n,s))

    @cache
    def j(self, n, s):
        """Collapse from ordinary U(n,s) to the top of M(n-1,s)."""
        top = self.top(n-1,s)
        count = len(self.bottom(n-1,s))
        return [top.project(x) << count for x in units(self.data.dim[n,s])]

    @cache
    def beta(self, n, s):
        return compose(self.j(n,s), self.k(n,s))

    @cache
    def differential(self, n, s):
        """Affine Moore d2 entries in a fixed basis. Bit 0 is the constant."""
        target = n-1, s+2
        target_top = self.top(*target)
        target_bottom = Solver(self.bottom(*target))
        bottom_dimension = self.data.dim[target]
        top_dimension = self.data.dim[n,s+2]
        # These linear coordinate extensions are only used on genuine bottom cycles.
        bottom_duals = [[] for _ in self.bottom(*target)]
        for i in range(bottom_dimension):
            # Eliminate all pivot entries, leaving a linear projection onto the kernel.
            v, coef = 1 << i, 0
            for bit, (p, combination_mask) in sorted(target_bottom.pivots.items()):
                if v & bit:
                    v ^= p
                    coef ^= combination_mask
            for idx in bits(coef):
                bottom_duals[idx].append(i)
        from binary import rows
        bottom_tests = [sum(1 << i for i in test) for test in bottom_duals]
        top_tests = rows([target_top.project(e) for e in units(top_dimension)], len(target_top))
        d = self.data.m[n,s,0]
        t = self.data.m[n,s,1]
        d_top = self.data.m[n+1,s,0]
        out = []
        for x in self.bottom(n,s):
            dx = combination(d, x, bottom_dimension)
            tx = combination(t, x, top_dimension)
            out.append(left_compose(bottom_tests, dx) + left_compose(top_tests, tx))
        for y in self.top(n,s).reps:
            dy = combination(d_top, y, top_dimension)
            out.append([0] * len(bottom_tests) + left_compose(top_tests, dy))
        return out

    def at(self, point):
        return Page3(self, point)


class Page3:
    def __init__(self, moore, point):
        self.moore = moore
        self.data = moore.data
        self.point = point
        assert point & 1

    @cache
    def d2(self, n, s):
        return evaluate(self.moore.differential(n,s), self.point)

    @cache
    def ordinary(self, n, s):
        return self.data.columns(n, s, 0, self.point)

    @cache
    def space(self, n, s):
        return homology(len(self.moore.k(n,s)), self.d2(n,s), self.d2(n+1,s-2))

    @cache
    def u(self, n, s):
        return homology(self.data.dim[n,s], self.ordinary(n,s), self.ordinary(n+1,s-2))

    @cache
    def k(self, n, s):
        return induce(self.space(n,s), self.u(n,s), self.moore.k(n,s))

    @cache
    def j(self, n, s):
        return induce(self.u(n,s), self.space(n-1,s), self.moore.j(n,s))

    @cache
    def beta(self, n, s):
        b = induce(self.space(n,s), self.space(n-1,s), self.moore.beta(n,s))
        assert compose(self.j(n,s), self.k(n,s)) == b
        return b
