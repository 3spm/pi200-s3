"""Exhaust filtered exponent-four abelian groups of order at most 16.

For each strict chain with elementary quotients, reconstruct a filtered cyclic
basis by independent subgroup enumeration and compare all interval formulas.
Only the algebraic statement in section 1 of structure.md is tested here.
"""
from itertools import product
from collections import Counter
from functools import lru_cache

def log2(n):
    assert n and n & (n-1) == 0
    return n.bit_length()-1

def check(a, b):
    mods = [2]*a + [4]*b
    A = frozenset(product(*(range(m) for m in mods)))
    zero = frozenset({(0,)*len(mods)})
    @lru_cache(None)
    def add(x,y):
        return tuple((u+v) % m for u,v,m in zip(x,y,mods))
    @lru_cache(None)
    def extend(H,x):
        return H | frozenset(add(x,h) for h in H) if x not in H else H
    @lru_cache(None)
    def double(H):
        return frozenset(add(x,x) for x in H)
    D = double(A)
    K = frozenset(x for x in A if add(x,x) in zero)
    @lru_cache(None)
    def next_subgroups(H):
        seen = {double(H)}
        newly = list(seen)
        while newly:
            V = newly.pop()
            for x in H-V:
                U = extend(V,x)
                if U not in seen:
                    seen.add(U)
                    newly.append(U)
        return seen-{H}
    def chains(t):
        if t[-1] == zero:
            yield t
        else:
            for H in next_subgroups(t[-1]):
                yield from chains(t+(H,))
    count = intervals = 0
    for F in chains((A,)):
        count += 1
        l = len(F)-1
        def rho(s,t):
            return log2(len(double(F[s]))) - log2(len(double(F[s]) & F[t]))
        def qdim(s):
            return log2(len(K & F[s])) - log2(len(D & F[s]))
        singles = Counter({s: qdim(s)-qdim(s+1) for s in range(l)})
        pairs = Counter({(s,t): rho(s,t+1)-rho(s,t)-rho(s+1,t+1)+rho(s+1,t)
                         for s,t in product(range(l), repeat=2)})
        assert all(v >= 0 for v in singles.values())
        assert all(v == 0 if t <= s else v >= 0 for (s,t),v in pairs.items())
        assert sum(singles.values()) == a and sum(pairs.values()) == b
        # Recover an actual doubly adapted basis without using predicted ranks.
        W = zero
        generators = []
        for s in reversed(range(l)):
            for t in reversed(range(l)):
                for d in sorted(double(F[s]) & F[t]):
                    if d in W:
                        continue
                    W = extend(W,d)
                    x = next(x for x in F[s] if add(x,x)==d)
                    generators.append((s,t,x))
        assert W == D
        assert Counter((s,t) for s,t,x in generators)==pairs
        extras = []
        for s in reversed(range(l)):
            for x in sorted(K & F[s]):
                if x not in W:
                    W = extend(W,x)
                    extras.append((s,x))
        assert W == K and Counter(s for s,x in extras)==singles
        for i in range(l+1):
            H = zero
            for s,t,x in generators:
                if i <= t:
                    H = extend(H,add(x,x))
                if i <= s:
                    H = extend(H,x)
            for s,x in extras:
                if i <= s:
                    H = extend(H,x)
            assert H == F[i]
            for j in range(i+1,l+1):
                intervals += 1
                # Count cosets of F[j] hit by 2 F[i] directly.
                cosets = {frozenset(add(d,y) for y in F[j]) for d in double(F[i])}
                assert log2(len(cosets)) == rho(i,j)
                assert rho(i,j)==sum(v for (s,t),v in pairs.items() if i<=s<t<j)
    return count,intervals

if __name__=='__main__':
    assert __debug__, "Run without Python's -O flag."
    total = [0,0]
    for width in range(5):
        for b in range(width//2+1):
            a = width-2*b
            totals = check(a,b)
            print(f"C2^{a} + C4^{b}   {totals[0]} chains   {totals[1]} intervals")
            total = [x+y for x,y in zip(total,totals)]
    print('Verified',total[0],'filtered groups and',total[1],'intervals')
