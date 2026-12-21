"""Reduce the Moore coefficient strip under universal linear consequences."""
from binary import bits, dot, annihilator
from relations import raw_constraints
from moore import Moore
from inputs import CERT, ROOT
from source_data import Family
import json


class Affine:
    """XOR-equations in variables 1,2,..., with bit zero a constant one."""
    def __init__(self):
        self.pivots = {}

    def add(self, row):
        while row > 1:
            p = row.bit_length()-1
            if p not in self.pivots:
                self.pivots[p] = row
                return True
            row ^= self.pivots[p]
        if row:
            raise ValueError('Inconsistent affine system')
        return False

    def reduce(self, row):
        remainder = 0
        while row:
            p = row.bit_length()-1
            if p in self.pivots:
                row ^= self.pivots[p]
            else:
                remainder |= 1 << p
                row ^= 1 << p
        return remainder

    def extend(self, free=1):
        assert free & 1
        for i, row in sorted(self.pivots.items()):
            if dot(row, free):
                free ^= 1 << i
        return free

    def homogeneous(self):
        return [hex(x) for _,x in sorted(self.pivots.items())]


def source_constraints(moore):
    out = Affine()
    examples, _ = raw_constraints(moore)
    for polynomial in examples:
        assert all(term.bit_count() <= 1 for term in polynomial)
        out.add(sum(term or 1 for term in polynomial))
    before = len(out.pivots)
    # Archived fixed comparison nu(200,32) followed by the quotient by
    # the stable Moore target d2 image. This is strictly an ordinary input.
    comparison = [96,5,0,4,24,138,8,160,32]
    for test in annihilator([4,64,40], 8):
        for col in moore.data.m[201,30,0]:
            equation = 0
            for v, x in zip(comparison,col,strict=True):
                if dot(v,test):
                    equation ^= x
            out.add(equation)
    return out, before


def restrict(data, constraints):
    for key, mat in data.m.items():
        data.m[key] = [[constraints.reduce(x) for x in col] for col in mat]
    return data


def constrained(file=None):
    data = Family(file) if file else Family()
    constraints, _ = source_constraints(Moore(data))
    return Moore(restrict(data, constraints)), constraints


def chart_rows():
    return json.loads((ROOT/'work/sub60/operations/d3_joint_solution.json').read_text())['rows']


def promoted():
    from inputs import PROMOTED
    folder = ROOT / PROMOTED
    point = json.loads((folder/'point.json').read_text())
    relations = json.loads((folder/'relations.json').read_text())
    system = Affine()
    for eq in relations['all_joint_relations_hex']:
        system.add(int(eq,16))
    assert len(system.pivots) == 431
    p = int(point['assignment_hex'],16)
    assert system.extend(p) == p
    return system, p
