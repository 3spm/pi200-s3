"""All primary descent and differential-square equations on the retained strip."""
from collections import Counter, defaultdict
from binary import bits, annihilator, rows, units
from moore import Moore, combination, left_compose
from source_data import Family, CERT, LEFT, RIGHT, LOW
import json


def product(a, b):
    """ANF as a set of square-free monomial masks, mask 0 for one."""
    r = set()
    for i in bits(a):
        for j in bits(b):
            r.symmetric_difference_update([((1 << i) | (1 << j)) & ~1])
    return r


def nonlinear_compose(left, right, height):
    for col in right:
        result = [set() for _ in range(height)]
        for entry, factor in zip(col, left, strict=True):
            if not entry:
                continue
            for i, x in enumerate(factor):
                if x:
                    result[i] ^= product(entry, x)
        yield result


def equations(moore):
    data = moore.data
    last = max(s for n,s in data.dim)
    for n in range(LEFT+1, RIGHT+1):
        for s in range(LOW, last-2):
            D = data.m[n,s,0]
            h = data.h[n,s]
            target = rows(data.h[n-1,s+2], data.dim[n-1,s+3])
            E = data.m[n,s+1,0]
            for i, x in enumerate(h):
                p = combination(E, x, len(target))
                q = left_compose(target, D[i])
                for j, (a,b) in enumerate(zip(p,q,strict=True)):
                    yield ('D h + h D',n,s,i,j), product(1, a ^ b)
            if s > last-4 or n <= LEFT+1:
                continue
            for i, col in enumerate(nonlinear_compose(data.m[n-1,s+2,0], D, data.dim[n-2,s+4])):
                for j, entry in enumerate(col):
                    yield ('D^2',n,s,i,j), entry
            if n >= RIGHT:
                continue
            # Include every ordinary + secondary correction, then project the final top
            # by the primary image. This checks the square independently of E2 coordinates.
            f = data.m[n,s,1]
            g = data.m[n-1,s+2,1]
            e = data.m[n,s+2,0]
            dim = data.dim[n-1,s+4]
            tests = annihilator(data.h[n-1,s+3], dim)
            for i, x in enumerate(moore.bottom(n,s)):
                a = combination(D,x,data.dim[n-1,s+2])
                b = combination(f,x,data.dim[n,s+2])
                gb = next(nonlinear_compose(g, [a],dim))
                ea = next(nonlinear_compose(e, [b],dim))
                for j, test in enumerate(tests):
                    pol = set()
                    for t in bits(test):
                        pol ^= gb[t] ^ ea[t]
                    yield ('M^2',n,s,i,j), pol


def value(poly, point):
    return sum((p & point) == p for p in poly) % 2


def support(polynomials):
    out = 0
    for eq in polynomials:
        for monomial in eq:
            out |= monomial
    return out


def raw_constraints(moore, save=False):
    counts = Counter()
    examples = defaultdict(list)
    for tag, poly in equations(moore):
        counts[tag[0]] += 1
        if poly:
            examples[tuple(sorted(poly))].append(tag)
    if save:
        output = {'tested':counts, 'nonzero':len(examples),
                  'parameter_indices':list(bits(support(examples))),
                  'polynomials':[dict(monomials=[hex(x) for x in p], labels=tags) for p,tags in examples.items()]}
        (CERT/'squares.json').write_text(json.dumps(output,indent=2)+'\n')
    return examples, counts


if __name__ == '__main__':
    moore = Moore(Family())
    examples, counts = raw_constraints(moore,save=True)
    print(counts, 'distinct nontrivial equations',len(examples),'symbols',len(list(bits(support(examples)))))
    print('zero point fails',sum(value(p,1) for p in examples))
    for p,tags in list(examples.items())[:30]:
        print(tags[0], [list(bits(x)) for x in p][:10])
