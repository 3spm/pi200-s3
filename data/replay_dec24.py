#!/usr/bin/env python3
"""Verify exact conditional exclusions; no geometric premise is asserted.

From repository root: python3 -B data/replay_dec24.py
Each certificate is a nonnegative integer row combination. A negative
right-hand side with nonnegative left-hand coefficients rules out the
candidate because the underlying rank variables are nonnegative.

The two events tested together are (1) an incoming hit on Y20[4],
which charges y20, and (2) p2409 nonzero, which charges I15 and i18.
At least one unit among y20 and I15 gives 17 exclusions regardless
of which unit is present. If both tested events occur, the full
ledger excludes 39 pairs, two more than its two published slope
bounds alone. If y20 and I15 are both zero, the ledger instead
excludes 21 low-a pairs. These exclusions do not overlap the
17 excluded by the opposite branch. None of these computations
changes the unconditional 754-pair candidate table.

This checks the numerical consequences, not the geometric inputs
or the comparison checks in math/07-prime2-dec24-checkpoint.md.
"""
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
import runpy

assert __debug__, 'Run with assertions enabled.'
data = Path(__file__).resolve().parent
model = runpy.run_path(str(data / 'baseline_787/bounds.py'))
base = model['restrictions']()
model['extra'](base, 'filtration 37 split rank at least one', -1, (-1, ['a37']))

def fingerprint(obj):
    payload = json.dumps(obj, ensure_ascii=True, separators=(',', ':'), sort_keys=True)
    return hashlib.sha256(payload.encode()).hexdigest()

rows = list(base.values())
assert fingerprint(list(base.items())) == '64ebf8fd14d83506fc69a9cc592a0f33c7e3922e998a677b59c0c6c9e7f35033'

with (data / 'baseline_754/allowed.csv').open(newline='') as stream:
    pairs = [tuple(map(int, r[:2])) for r in list(csv.reader(stream))[1:]]
assert len(pairs) == len(set(pairs)) == 754
assert fingerprint(pairs) == '52b225b87656069655e03037d561ba179399cc7ec0f2970f3a0f82cc4b52f909'

A, B = model['objective'](1, 0), model['objective'](0, 1)
def neg(row):
    return {name: -weight for name, weight in row.items()}

BRANCHES = {
    'one loss': [(-1, {'y20': -1, 'I15': -1})],
    'two losses and X18': [(-1, {'y20': -1}), (-1, {'I15': -1}), (-1, {'i18': -1})],
    'both absent': [(0, {'y20': 1}), (0, {'I15': 1})],
}
# Each row-index/weight list applies unchanged to multiple candidate pairs.
CERTIFICATES = {
    'one loss': [
        [(0, 1), (2, 1), (4, 1), (6, 1), (8, 1), (10, 1), (12, 1), (14, 1), (16, 1), (18, 1), (20, 1), (22, 1), (24, 1), (26, 1), (28, 1), (30, 1), (32, 1), (34, 1), (36, 1), (38, 1), (40, 1), (42, 1), (44, 1), (46, 1), (48, 1), (50, 1), (118, 1), (363, 1), (364, 1), (372, 1), (374, 1), (376, 2)],
        [(0, 1), (2, 1), (4, 1), (6, 1), (8, 1), (10, 1), (12, 1), (14, 1), (16, 1), (18, 1), (20, 1), (22, 1), (24, 1), (26, 1), (28, 1), (30, 1), (32, 1), (34, 1), (36, 1), (38, 1), (40, 1), (42, 1), (44, 1), (46, 1), (48, 1), (50, 1), (125, 1), (363, 1), (364, 1), (372, 1), (374, 1), (376, 2)],
    ],
    'two losses and X18': [
        [(0, 1), (2, 1), (4, 1), (6, 1), (8, 1), (10, 1), (12, 1), (14, 1), (16, 1), (18, 1), (20, 1), (22, 1), (24, 1), (26, 1), (28, 1), (30, 1), (32, 1), (34, 1), (36, 1), (38, 1), (40, 1), (42, 1), (44, 1), (46, 1), (48, 1), (50, 1), (76, 1), (82, 1), (360, 1), (361, 1), (362, 1), (363, 1), (370, 1), (374, 1), (376, 1)],
        [(0, 1), (2, 1), (4, 1), (6, 1), (8, 1), (10, 1), (12, 1), (14, 1), (16, 1), (18, 1), (20, 1), (22, 1), (24, 1), (26, 1), (28, 1), (30, 1), (32, 1), (34, 1), (36, 1), (38, 1), (40, 1), (42, 1), (44, 1), (46, 1), (48, 1), (50, 1), (118, 1), (363, 1), (364, 1), (372, 1), (373, 1), (376, 1), (378, 2)],
        [(0, 1), (2, 1), (4, 1), (6, 1), (8, 1), (10, 1), (12, 1), (14, 1), (16, 1), (18, 1), (20, 1), (22, 1), (24, 1), (26, 1), (28, 1), (30, 1), (32, 1), (34, 1), (36, 1), (38, 1), (40, 1), (42, 1), (44, 1), (46, 1), (48, 1), (50, 1), (119, 1), (363, 1), (364, 1), (372, 1), (373, 1), (376, 1), (378, 2)],
        [(0, 1), (2, 1), (4, 1), (6, 1), (8, 1), (10, 1), (12, 1), (14, 1), (16, 1), (18, 1), (20, 1), (22, 1), (24, 1), (26, 1), (28, 1), (30, 1), (32, 1), (34, 1), (36, 1), (38, 1), (40, 1), (42, 1), (44, 1), (46, 1), (48, 1), (50, 1), (121, 1), (363, 1), (364, 1), (372, 1), (373, 1), (376, 1), (378, 2)],
        [(0, 1), (2, 1), (4, 1), (6, 1), (8, 1), (10, 1), (12, 1), (14, 1), (16, 1), (18, 1), (20, 1), (22, 1), (24, 1), (26, 1), (28, 1), (30, 1), (32, 1), (34, 1), (36, 1), (38, 1), (40, 1), (42, 1), (44, 1), (46, 1), (48, 1), (50, 1), (124, 1), (363, 1), (364, 1), (372, 1), (373, 1), (376, 1), (378, 2)],
        [(0, 1), (2, 1), (4, 1), (6, 1), (8, 1), (10, 1), (12, 1), (14, 2), (16, 2), (18, 2), (20, 2), (22, 2), (24, 2), (26, 2), (28, 2), (30, 1), (32, 1), (34, 2), (36, 2), (38, 1), (40, 2), (42, 2), (44, 2), (46, 1), (48, 1), (50, 2), (75, 1), (77, 1), (88, 1), (90, 1), (92, 1), (94, 1), (96, 1), (98, 1), (100, 1), (102, 1), (104, 1), (106, 1), (125, 1), (345, 1), (355, 1), (358, 1), (361, 1), (362, 1), (363, 1), (364, 1), (371, 1), (373, 1), (374, 1), (376, 1), (378, 3)],
        [(0, 1), (2, 1), (4, 1), (6, 1), (8, 1), (10, 1), (12, 1), (14, 2), (16, 2), (18, 2), (20, 2), (22, 2), (24, 2), (26, 2), (28, 2), (30, 1), (32, 1), (34, 2), (36, 2), (38, 1), (40, 2), (42, 2), (44, 2), (46, 1), (48, 1), (50, 2), (75, 1), (77, 1), (88, 1), (90, 1), (92, 1), (94, 1), (98, 1), (100, 1), (102, 1), (104, 1), (122, 1), (345, 1), (355, 1), (358, 1), (360, 1), (361, 1), (362, 1), (363, 2), (364, 1), (371, 1), (373, 1), (374, 1), (376, 1), (378, 3)],
    ],
    'both absent': [
        [(7, 1), (64, 1), (65, 1), (73, 1), (350, 1), (371, 1), (373, 1), (374, 1), (376, 1)],
        [(64, 1), (65, 1), (68, 1), (349, 1), (371, 1), (373, 1), (374, 1)],
    ],
}

def proves_impossible(full, weights):
    formula = Counter()
    rhs = 0
    previous = -1
    for i, w in weights:
        assert type(i) is int and previous < i < len(full)
        assert type(w) is int and w > 0
        previous = i
        bound, row = full[i]
        rhs += w * bound
        for name, coefficient in row.items():
            formula[name] += w * coefficient
    assert all(v >= 0 for v in formula.values())
    return rhs < 0

cuts = {}
for label, added in BRANCHES.items():
    out = set()
    for a, b in pairs:
        full = rows + added + [(a-1, A), (1-a, neg(A)), (b, B), (-b, neg(B))]
        if any(proves_impossible(full, w) for w in CERTIFICATES[label]):
            out.add((a,b))
    cuts[label] = out
    print(f'{label}: {len(out)} certified exclusions; {len(pairs)-len(out)} remain')

assert cuts['one loss'] == {(a,b) for a,b in pairs if a+2*b == 59}
simple_duals = {(a,b) for a,b in pairs if a+2*b >= 58 or a+b >= 57}
assert cuts['two losses and X18'] == simple_duals | {(17,20), (14,21)}
assert len(cuts['two losses and X18']) == 39
assert cuts['both absent'] == {(4,b) for b in range(20)} | {(5,0)}
assert not (cuts['one loss'] & cuts['both absent'])
print('No unconditional exclusion from this case split.')
