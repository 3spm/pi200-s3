"""Necessary naturality of third differentials under restriction and collapse."""
import json
from collections import Counter
from functools import cache
from binary import Solver, annihilator, apply, basis, bits, compose, dot, intersection, kernel, rank, units
from family import Affine, chart_rows, constrained, promoted
from inputs import CERT


def row_at(chart, n, s):
    return chart.get(f'{n},{s}')


def chart_value(row, x, test):
    """Return an affine entry if the source is covered and the target test descends."""
    u, remainder = Solver(row['source_cycles']).split(x)
    if remainder:
        return None
    h, remainder = Solver(row['quotient_tests']).split(test)
    if remainder:
        return None
    p = 0
    for i in bits(u):
        for j in bits(h):
            p ^= int(row['columns_hex'][i][j],16)
    return p


def flag_equations(p, chart, n, s):
    # Work with raw d2 representatives to retain boundaries in both flags.
    row = row_at(chart,n,s)
    if not row:
        return
    target = n-1,s+3
    domain = row['source_cycles']
    tests = row['quotient_tests']
    for tag, space in [('j',lambda t:kernel(p.j(*t))),('k',lambda t:basis(p.k(*t)))]:
        u = p.u(n,s)
        v = p.u(*target)
        a = compose(u.reps,space((n,s))) + u.boundaries
        b = compose(v.reps,space(target)) + v.boundaries
        for x in intersection(domain,a):
            for h in intersection(tests,annihilator(b,row['target_dimension'])):
                eq = chart_value(row,x,h)
                assert eq is not None
                yield eq, (tag,n,s,x,h)


def analyze():
    model, constraints = constrained()
    p = model.at(1)
    chart = chart_rows()
    sys, point = promoted()
    counters = Counter()
    addition = Affine()
    new = []
    for n in range(196,203):
        for s in range(12,30):
            for eq, tag in flag_equations(p,chart,n,s):
                counters[tag[0]] += 1
                row = sys.reduce(eq)
                if dot(eq,point):
                    counters['point_fail'] += 1
                    print('failure',tag)
                if row:
                    try:
                        if addition.add(row):
                            new.append([list(tag),hex(row)])
                    except ValueError:
                        print('obstruction',tag)
                        break
    print('checks',dict(counters),'new',len(new),'at the chosen d2 point')
    (CERT/'flags_at_secondary_point.json').write_text(json.dumps(
        dict(selected_raw_secondary_point=hex(constraints.extend()),checks=counters,new=new),indent=2)+'\n')


if __name__ == '__main__':
    analyze()
