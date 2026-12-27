"""Filtered R tests and integer certificates relative to the degree-73 bounds.

Run python3 -B replay.py ARCHIVE with the extracted archive/pre-simplify.
Only --generate needs SciPy. The chart tests and all dual verification use
exact arithmetic. The historical chart scripts read ARCHIVE from argv[1].
"""
import argparse
import json
from pathlib import Path
import runpy
import sys

HERE = Path(__file__).resolve().parent
DATA = HERE.parents[1] / 'data'
TESTS = (17, 19, 22, 26, 29, 30)
RESERVED = {14: 1, 15: 1, 16: 1, 17: 2, 18: 1, 20: 2, 21: 1, 24: 1}
TAG = 'six ranks on doubles'


def add(rows, model):
    """Adjoin the joint inequality to a copy of the degree-73 system."""
    ends, acc, extra = (model[s] for s in ('ends', 'acc', 'extra'))
    extra(rows, TAG, -3, *[ends(t) for t in TESTS],
          ['i19', 'i22', 'i26', 'i29', 'i30'], (-1, acc('z', 12, 27)))


def add21(rows, model):
    """Include the disjoint primary test at grade 21."""
    ends, acc, extra = (model[s] for s in ('ends', 'acc', 'extra'))
    extra(rows, 'seven ranks on doubles', -1, *[ends(t) for t in (*TESTS, 21)],
          ['i19', 'i21', 'i22', 'i26', 'i29', 'i30'], (-1, acc('z', 12, 27)))


def duals(generate):
    b = runpy.run_path(str(DATA / 'bounds_current.py'))
    model = b['model']
    # Preserve the starting point even when further rows enter the main checker.
    rows = b['four_late_restrictions']()
    for key, val in [('z16', 1), ('i19', 2), ('I16', 2)]:
        model['extra'](rows, 'degree 73 forces ' + key, -val, (-1, [key]))
    add(rows, model)
    goals = {f'{a},3': model['objective'](a, 3) for a in (-1, 1)}
    file = HERE / 'duals.json'
    if generate:
        data = b['generate_duals'](rows, goals)
        file.write_text(json.dumps(data, indent=1) + '\n')
    vals = model['verify'](rows, goals, json.loads(file.read_text()))
    assert vals == {'-1,3': 43, '1,3': 61}
    # The split summand above 37 is outside the model.
    assert (vals['-1,3'] - 1, vals['1,3'] + 1) == (42, 62)
    before = {(a, k) for k in range(19) for a in range(4, 45)
              if a + k <= 44 and a + 2*k <= 46 and a + 3*k <= 64 and 3*k - a <= 44}
    after = {(a, k) for a, k in before if a + 3*k <= 62 and 3*k - a <= 42}
    assert len(before) == 463 and len(after) == 457
    assert before - after == {(4, 16), (5, 16), (7, 17), (8, 17), (12, 17), (10, 18)}
    print('Relative to degree 73, a + 3b <= 62, 3b - a <= 42, 463 -> 457')
    add21(rows, model)
    file = HERE / 'duals21.json'
    if generate:
        data = b['generate_duals'](rows, goals)
        file.write_text(json.dumps(data, indent=1) + '\n')
    vals = model['verify'](rows, goals, json.loads(file.read_text()))
    assert vals == {'-1,3': 42, '1,3': 60}
    final = {(a, k) for a, k in after if a + 3*k <= 61 and 3*k - a <= 41}
    assert len(final) == 453
    assert after - final == {(6, 16), (14, 16), (9, 17), (11, 17)}
    print('Adding grade 21, a + 3b <= 61, 3b - a <= 41, 457 -> 453')


def chart(archive):
    sys.argv = [sys.argv[0], str(archive)]
    sys.path.insert(0, str(archive / 'bounds_20261220/proofs'))
    import chartcalc as c
    # Check d2 into the Y targets for the five tests after 17.
    for t, image in [(19, []), (22, []), (27, []), (29, [8]), (30, [16])]:
        assert c.span(c.d(200, t - 2)) == c.span(image)
    # Incoming d3 at Y19, Y22, Y27, Y29, Y30.
    assert c.equal3(200, 16) == {1: {2330: 8}}
    assert not c.equal3(200, 19)
    assert all(z == 16 for col in c.equal3(200, 24).values() for z in col.values())
    assert not c.equal3(200, 26) and not c.equal3(200, 27)
    # The d3 into X17 and the source of the obstruction through 22.
    assert c.span(c.d(201, 15)) == {0, 10}
    assert c.D(201, 14, 8) == {0: 64, 1251: 4} and c.B(201, 14) == [10]
    assert not c.d2(200, 17, 64) and not c.D(200, 17, 64)
    # Y17 and Y18. The grade-15 comparison proves that the additional
    # line w at Y18 satisfies [70]w = 1. Check disjointness in both grades.
    assert c.r(200, 17) == [11, 4, 0, 4, 12, 4, 8]
    assert 6 not in c.span(c.r(200, 17) + [8])
    assert c.r(200, 18) == [0, 0, 92, 0, 0]
    assert all(h not in c.span([92, w])
               for h in range(128) if c.parity(h, 32) and not c.parity(h, 70)
               for w in range(128) if c.parity(w, 70))
    # R on the remaining chart directions.
    assert c.raw(200, 19) == [1, 2, 4, 8, 16]
    assert not any(c.d(200, 19)) and not c.equal3(200, 19)
    assert c.D(201, 16, 1) == {2330: 2} and c.D(201, 16, 16) == {2424: 4}
    assert c.r(200, 19) == [8, 8, 0, 0, 23]
    assert c.kernel2(200, 22) == [1, 4, 8]
    assert c.equal3(200, 22) == {1: {0: 1, 2355: 2}}
    assert c.equal3(201, 19) == {1: {0: 4}}
    assert c.app(c.r(200, 22), 8) == 16
    assert all(16 not in c.span([w]) for w in range(32) if w & 8)
    assert c.raw(200, 26) == [1, 2, 4, 8]
    assert not any(c.d(200, 26)) and not c.equal3(200, 26)
    assert c.app(c.r(200, 26), 2) == 0
    assert all(not (x & 4) for x in c.r(200, 27))
    assert c.kernel2(200, 29) == [2, 4, 8, 16]
    assert c.equal3(200, 29) == {2: {0: 1}}
    assert c.span(c.d(201, 27)) == {0, 8}
    assert c.equal3(201, 26) == {2: {1938: 16}}
    assert c.app(c.r(200, 29), 4) == 12
    assert c.kernel2(200, 30) == [1, 2, 4, 16, 32, 64]
    assert c.span(c.d(201, 28)) == {0, 64}
    assert c.equal3(201, 27) == {4: {0: 32}, 8: {0: 16}}
    # Only the columns on d2 cycles are needed. Bit 8 is omitted.
    rr = c.R.mat(200, 30)
    assert c.u.fixed([rr[j] for j in [0, 1, 2, 4, 5, 6]]) == [1, 2, 0, 16, 0, 0]
    # A zero class can have a raw boundary as its leading symbol. Test
    # the whole inverse image of the doubles including those directions.
    def dimension(xdir, rdir, yboundary):
        assert len(xdir) == len(rdir) == c.rank(xdir)
        return len(xdir) - c.rank(rdir + yboundary) + c.rank(yboundary)
    caps = [0, dimension([1, 8, 16], [8, 0, 23], [8]), 0, 0,
            dimension([4], [12], [8])]
    for p in (0, 1):
        last = dimension([1 + 2*p, 4], [1 + 2*p, 0], [16])
        assert caps + [last] == [0, 2, 0, 0, 0, 1]
        assert sum(caps) + last + 2 + 1 + 1 - sum(RESERVED.values()) == -3
    print('Ordinary columns and ranks checked for', TESTS)
    # The fourth differential of X17[64] is an eta image. It misses bit 2.
    assert c.app(c.eta(199, 16), 64) == 64
    assert not c.d2(199, 16, 64)
    assert c.D(199, 16, 64) == {1123: 16} and not c.B(199, 16)
    assert not c.app(c.eta(198, 19), 16)
    assert not c.hidden(198, 19, 2, 16)
    assert c.eta(198, 20) == [16, 0]
    assert not any(c.d(200, 19))
    assert c.equal3(200, 18) == {2: {2336: 4, 2337: 16}}
    assert not any(c.d(201, 19)) and not c.equal3(201, 18)
    assert c.d(200, 21) == [0, 1, 0, 0, 1, 0]
    assert c.B(200, 21) == [4]
    assert c.equal3(200, 21) == {
        1: {0: 8}, 4: {2346: 8, 2347: 16},
        8: {2348: 8, 2349: 16}, 32: {2152: 16}}
    assert c.r(200, 21) == [0, 20, 26, 0, 0, 16]
    # Use p2152 = 1. The test on bit 2 vanishes precisely when bit 4 of
    # the input vanishes. Its independence holds for any remaining bits.
    for v in range(16):
        a, b, d, e = [(v >> j) & 1 for j in range(4)]
        cycles = [18, 4 + a + 32*b, 8 + d + 32*e]
        images = [c.app(c.r(200, 21), x) for x in cycles]
        assert dimension(cycles, images, [4, 16]) == 2
    print('Primary test on bit 2 of Y21 verified')


def hidden(archive):
    # This archived checker reads signed mixed equations and returns the
    # checked hidden coefficients, including the test on X26[2].
    base = archive / 'bockstein_20261214'
    sys.path.insert(0, str(base / 'theory_agent'))
    sys.argv = [sys.argv[0]]
    from hidden_certificate import check
    assert check()['26/2/4'] == 1


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('archive', type=Path)
    p.add_argument('--generate', action='store_true')
    opts = p.parse_args()
    duals(opts.generate)
    chart(opts.archive.resolve())
    hidden(opts.archive.resolve())
