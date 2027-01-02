"""Check the endpoint projections from the 49-pair model through the incoming calculation at 18.

Run from the project root. Only --generate uses SciPy. Verification of
both directions is integral and does not use an optimization library.
"""
from collections import defaultdict
from itertools import product
from pathlib import Path
import argparse
import csv
import io
import json
import runpy

if not __debug__:
    raise RuntimeError('Run with assertions enabled')

HERE = Path(__file__).resolve().parent
DATA = HERE.parents[1] / 'data'
bounds = runpy.run_path(str(DATA / 'bounds_current.py'))
model = bounds['model']
grades, edges, cap = (model[key] for key in ('grades', 'edges', 'cap'))
x, starts, ends = (model[key] for key in ('x', 'starts', 'ends'))
targets = (18, 21, 30, 32, 34)
outgoing = {12: 1, 13: 1, 14: 1, 15: 1, 16: 1, 17: 2, 18: 1,
            20: 3, 21: 3, 22: 1, 24: 1, 29: 1, 33: 1}
incoming = {19: 3, 20: 1, 24: 1, 25: 2, 26: 2, 29: 1, 30: 1, 37: 1}
assert sum(outgoing.values()) == 18 and sum(incoming.values()) == 12
assert sum(cap.values()) + 1 == 64


def restrictions():
    # The exact checkpoint before the inversion. Even the extra
    # source exclusions of section 73 are satisfied by every lift below.
    rows = bounds['incoming19_restrictions']()
    assert len(rows) == 513
    model['extra'](rows, 'high halves of section 73', 0,
                   [x(s, t) for s, t in edges if s >= 24 or (s >= 20 and t < 32)])
    return rows


def necessary(rows, generate):
    goals = {}
    limits = {}

    def goal(label, limit, *parts):
        temp = {}
        model['extra'](temp, label, limit, *parts)
        limits[label], goals[label] = temp[label]

    for s, v in outgoing.items():
        goal(f'min z{s}', -v, (-1, [f'z{s}']))
    for s, v in incoming.items():
        goal(f'min i{s}', -v, (-1, [f'i{s}']))
    goal('other incoming', 11, [f'i{s}' for s in grades if s not in targets])
    goal('other doubles', 0, [x(s, t) for s, t in edges if t not in targets])
    for s in targets:
        goal(f'one slot at {s}', 1 + incoming.get(s, 0), [f'i{s}'] + ends(s))
    z = [f'z{s}' for s in grades]
    goal('upper', 22, z, (-1, ['i32', 'i34']))
    goal('upper shared', 22, z + ends(21), (-1, ['i32', 'i34', 'i18']))
    goal('lower first', -19, (-1, z + ['i18'] + ends(18)))
    goal('lower middle', -17, ['i30'] + ends(30), (-1, z))
    file = HERE / 'projection.json'
    if generate:
        certs = bounds['generate_duals'](rows, goals)
        file.write_text(json.dumps(certs, indent=1) + '\n')
    certs = json.loads(file.read_text())
    proved = model['verify'](rows, goals, certs)
    assert all(proved[key] <= v for key, v in limits.items())
    print('PASS', len(goals), 'exact bounds on the projection')


def enumeration():
    """C = double, I = incoming, S = neither, in increasing target order."""
    for w in map(''.join, product('CIS', repeat=5)):
        b, B, S = (w.count(letter) for letter in 'CIS')
        d, k, j, p, q = [int(v == 'I') for v in w]
        c = [int(v == 'C') for v in w]
        least = max(int(w[0] == 'S'), j + c[2])
        most = 4 + p + q - max(0, c[1] - d)
        for U in range(least, most + 1):
            a = 34 - B - U - 2*b
            found = False
            for r in range(1, 4):
                for A in product((0, 1), repeat=4):
                    h, l, m, n = A
                    if r - 1 + sum(A) != U:
                        continue
                    if r + c[1] > 3 + d or l > p or n > q or m < j + c[2]:
                        continue
                    if sum(A) < (w[0] == 'S'):
                        continue
                    found = True
                    slack = [3-r-c[1]+d, 1-h, p-l, 1-m, q-n]
                    assert min(slack) >= 0
                    assert a - 21 == 2*S - (w[1] == 'S') + j + sum(slack)
                    assert a + b - 23 == S + 6 - U
                    assert 38 - a - 3*b == (U-j-c[2]) + 2*B + S - (w[2] == 'S')
                    yield (a, b), (w, r, *A, U, B, S)
            assert found


def witness(signature):
    """A canonical full integer lift, not a purported abutment."""
    w, r, h, l, m, n, U, B, S = signature
    v = defaultdict(int)
    for s, count in outgoing.items():
        v[f'z{s}'] = count
    for s, count in incoming.items():
        v[f'i{s}'] = count
    v.update(I16=2, I17=1, I19=1, y25=1, y26=1, y30=1)
    v['z13'] = r
    v['z15'] += h + l + m + n
    for state, s, t in zip(w, (15, 13 if r < 3 else 14, 14, 16, 19), targets):
        if state == 'I':
            v[f'i{t}'] += 1
        if state == 'C':
            v[x(s, t)] = 1
            for e in (3, 4, 5):
                v[f'e{e}.{t}'] = 1
    for t in grades:
        v[f'a{t}'] = cap[t] - sum(v[k] for k in starts(t) + ends(t) + [f'i{t}', f'z{t}'])
    return v


def verify_witness(rows, pair, signature):
    v = witness(signature)
    assert all(type(t) is int and t >= 0 for t in v.values())
    for name, (c, q) in rows.items():
        assert sum(v[k]*u for k, u in q.items()) <= c, (pair, signature, name)
    assert sum(v[f'a{s}'] for s in grades) + 1 == pair[0]
    assert sum(v[x(s,t)] for s,t in edges) == pair[1]
    assert sum(v[f'z{s}'] for s in grades) == 18 + signature[-3]
    assert sum(v[f'i{s}'] for s in grades) == 12 + signature[-2]
    for state, t in zip(signature[0], targets):
        assert v[f'i{t}'] - incoming.get(t, 0) == (state == 'I')
        assert sum(v[k] for k in ends(t)) == (state == 'C')


def emit(name, lines, generate):
    out = io.StringIO()
    csv.writer(out, lineterminator='\n').writerows(lines)
    file = HERE / name
    if generate:
        file.write_text(out.getvalue())
    assert file.read_text() == out.getvalue()


def summarize(pairs, signatures):
    names = ['r', 'A28', 'A29', 'A30', 'A32', 'U', 'B', 'S']
    table = [['a', 'b', 'states', 'refinements', *[f't{t}' for t in targets], *names]]
    full = [['a', 'b', 'state', *names]]
    for a, b in pairs:
        sigs = signatures[a,b]
        full.extend([a, b, *s] for s in sigs)
        various = list(zip(*[(*w, *numbers) for w, *numbers in sigs]))
        row = [''.join(map(str, sorted(set(col)))) if i < 5 else
               '/'.join(map(str, sorted(set(col)))) for i,col in enumerate(various)]
        table.append([a,b,len({s[0] for s in sigs}),len(sigs),*row])
    return table, full


def main(generate=False):
    rows = restrictions()
    necessary(rows, generate)
    signatures = defaultdict(list)
    for pair, s in enumeration():
        verify_witness(rows, pair, s)
        signatures[pair].append(s)
    pairs = sorted(signatures, key=lambda ab: ab[::-1])
    assert pairs == [(a, b) for b in range(6)
                     for a in range(max(23-b,21), min(33-b,34-2*b,38-3*b)+1)]
    table, full = summarize(pairs, signatures)
    emit('pairs.csv', table, generate)
    emit('signatures.csv', full, generate)
    assert len(full) == 3129 and sum(r[2] for r in table[1:]) == 1134
    print('PASS 49 pairs, 1134 pair/state choices, 3128 checked lifts')

    # Keep the complete checkpoint above for comparison. Impose r <= 2
    # and check every surviving refinement against the strengthened model.
    new_rows = bounds['product_restrictions']()
    assert rows.keys()-new_rows.keys() == {'high halves of section 73'}
    assert new_rows.keys()-rows.keys() == {'common annihilator of the two product images'}
    retained = defaultdict(list)
    for pair, values in signatures.items():
        for s in values:
            if s[1] <= 2:
                verify_witness(new_rows, pair, s)
                retained[pair].append(s)
    assert set(pairs)-set(retained) == {(23,0),(22,1),(21,2)}
    remaining = sorted(retained, key=lambda ab: ab[::-1])
    reduced, filtered = summarize(remaining, retained)
    assert len(filtered) == 2251 and sum(r[2] for r in reduced[1:]) == 945
    emit('products.csv', reduced, generate)
    print('PASS 46 pairs, 945 pair/state choices, 2250 checked lifts after r <= 2')

    # The simultaneous comparison forces r=1, removing the other
    # product rank. Verify both the projected ranges and full lifts.
    final_rows = bounds['rank_one_restrictions']()
    assert len(final_rows) == 515
    assert final_rows.keys()-new_rows.keys() == {'single incoming line at 21'}
    final = defaultdict(list)
    for pair, values in retained.items():
        for sig in values:
            w, r, h, l, m, n, U, B, S = sig
            if r == 1:
                d,k,j,p,q = [int(t=='I') for t in w]
                assert U == h+l+m+n <= 2+p+q
                assert pair[0]-22 == 2*S+d+k+j+(2+p+q-U)
                assert sum(pair)-25 == S+4-U
                verify_witness(final_rows, pair, sig)
                final[pair].append(sig)
    assert set(remaining)-set(final) == {(24,0),(23,1),(22,2),(21,3),(21,4),(21,5)}
    current = sorted(final, key=lambda ab: ab[::-1])
    assert current == [(a,b) for b in range(6)
                       for a in range(max(25-b,22),min(33-b,34-2*b,38-3*b)+1)]
    reduced, filtered = summarize(current, final)
    assert len(filtered) == 1126 and sum(r[2] for r in reduced[1:]) == 702
    emit('remaining.csv', reduced, generate)
    print('PASS 40 pairs, 702 pair/state choices, 1125 checked lifts after r = 1')

    # A29 is a refinement of the grade model. Its second upper bound
    # filters the joint choices without adding an independent grade row.
    late = defaultdict(list)
    for pair, values in final.items():
        for sig in values:
            w, _, _, A29, _, _, U, _, S = sig
            p, q = (int(x == 'I') for x in w[3:])
            if A29 <= q:
                assert U <= 2 + min(p, q) + q
                assert sum(pair) >= 25 + S + 2 - min(p, q) - q
                late[pair].append(sig)
    assert late.keys() == final.keys()
    for pair in current:
        assert {v[0][2:].count('S') for v in late[pair]} == {
            v[0][2:].count('S') for v in final[pair]}
    tightened, rows = summarize(current, late)
    assert len(rows) == 982 and sum(r[2] for r in tightened[1:]) == 648
    emit('late.csv', tightened, generate)
    emit('late_signatures.csv', rows, generate)
    print('PASS 40 pairs, 648 pair/state choices, 981 lifts after A29 <= i34')

    # Section 75 excludes the extra rank at 29. The late refinements
    # are kept above as the input to the historical conditional tests.
    no29 = bounds['no29_restrictions']()
    assert no29.keys()-final_rows.keys() == {'no extra rank at 29'}
    witnesses = defaultdict(list)
    for pair, values in late.items():
        for sig in values:
            w, r, first, A29, third, last, U, _, S = sig
            if A29:
                continue
            assert r == 1 and U == first+third+last <= 2+(w[4]=='I')
            assert sum(pair) >= 26+S
            verify_witness(no29, pair, sig)
            witnesses[pair].append(sig)
    present = sorted(witnesses, key=lambda ab: ab[::-1])
    assert set(current)-set(present) == {(22,3),(23,2),(24,1),(25,0)}
    summary, rows = summarize(present, witnesses)
    assert len(rows) == 838 and sum(r[2] for r in summary[1:]) == 621
    print('PASS 36 pairs, 621 pair/state choices, 837 checked lifts with A29 = 0')

    # Retain the witnesses on the surviving branch before projection.
    both = bounds['current_restrictions']()
    assert both.keys()-no29.keys() == {'no extra rank at 28 or 29'}
    filtered = defaultdict(list)
    for pair in present:
        for sig in witnesses[pair]:
            if sig[2]:
                continue
            verify_witness(both, pair, sig)
            assert sum(pair) >= 27+sig[-1]
            filtered[pair].append(sig)
    present = sorted(filtered, key=lambda ab: ab[::-1])
    summary, rows = summarize(present, filtered)
    assert len(present) == 30 and len(rows) == 406 and sum(r[2] for r in summary[1:]) == 378
    print('PASS 30 pairs, 378 pair/state choices, 405 checked lifts with A28 = A29 = 0')

    # The finite restriction of section 75 is imposed on witnesses.
    both = both.copy()
    model['extra'](both, 'double at 21 requires incoming at 18', 0, ends(21), (-1, ['i18']))
    model['extra'](both, 'zero incoming at 21', 0, ['i21'])
    latest = defaultdict(list)
    for pair in present:
        for sig in filtered[pair]:
            if sig[0][1]=='I' or (sig[0][1]=='C' and sig[0][0]!='I'):
                continue
            verify_witness(both,pair,sig)
            latest[pair].append(sig)
    present = sorted(latest, key=lambda ab: ab[::-1])
    summary, rows = summarize(present, latest)
    assert len(present) == 26 and len(rows) == 184 and sum(r[2] for r in summary[1:]) == 171
    assert present == [(a, b) for b in range(5)
                       for a in range(max(27-b, 28-2*b, 24), min(33-b, 34-2*b, 37-3*b)+1)]
    print('PASS 26 pairs, 171 pair/state choices, 183 checked signatures after c21 <= i18 and i21 = 0')

    # The marked calculation gives theta = 0. Impose c21 = 0 on the
    # integer signatures before refining them by the finite pinch ranks.
    model['extra'](both, 'zero double at 21', 0, ends(21))
    current = defaultdict(list)
    for pair, values in latest.items():
        for sig in values:
            if sig[0][1] == 'S':
                verify_witness(both, pair, sig)
                current[pair].append(sig)
    pairs = sorted(current, key=lambda ab: ab[::-1])
    summary, rows = summarize(pairs, current)
    assert len(pairs) == 22 and len(rows) == 136 and sum(r[2] for r in summary[1:]) == 126
    assert set(present)-set(pairs) == {(24,3), (24,4), (25,2), (26,1)}
    assert pairs == [(a, b) for b in range(5)
                     for a in range(max(28-b, 25), min(33-b, 34-2*b, 37-3*b)+1)]
    print('PASS 22 pairs, 126 pair/state choices, 135 checked signatures with c21 = i21 = 0')

    # At the finer level c18 + c21 + u = 1 - i18. Check the full
    # signatures including A30 and A32 before projecting onto the pairs.
    possibilities = runpy.run_path(str(HERE.parent / '75-h/w.py'))['possibilities']
    prior = list(possibilities(before_theta=True, details=True))
    detailed = list(possibilities(before_b30=True, details=True))
    assert len(prior) == 192 and {row[0] for row in prior} == set(present)
    assert detailed == [row for row in prior
                        if row[6][1] == 'S' and row[7] == int(row[6][0] == 'S')]
    assert len(detailed) == 120 and {row[0] for row in detailed} == set(pairs)
    signatures = {(pair, s[0], s[4], s[5]) for pair in pairs for s in current[pair]}
    refined = {(pair, w, a30, a32) for pair, _, _, _, a30, a32, w, *_ in detailed}
    assert refined <= signatures and len(refined) == 117
    assert len({(pair, w) for pair, w, _, _ in refined}) == 108
    print('PASS 120 refined witnesses, 117 signatures and 108 pair/state choices with u = S18')

    # Impose the new restriction on all signatures, independently of w.py.
    model['extra'](both, 'double at 30 requires incoming at 18', 0, ends(30), (-1, ['i18']))
    latest = defaultdict(list)
    for pair, values in current.items():
        for sig in values:
            if sig[0][2] == 'C' and sig[0][0] != 'I':
                continue
            verify_witness(both, pair, sig)
            latest[pair].append(sig)
    kept = sorted(latest, key=lambda ab: ab[::-1])
    summary, rows = summarize(kept, latest)
    assert len(kept) == 20 and len(rows) == 112 and sum(r[2] for r in summary[1:]) == 102
    assert set(pairs)-set(kept) == {(25,3), (25,4)}
    final = list(possibilities(details=True))
    assert final == [r for r in detailed if r[6][2]!='C' or r[6][0]=='I']
    assert len(final)==105 and {r[0] for r in final}==set(kept)
    coarse = {(pair, s[0], s[4], s[5]) for pair in kept for s in latest[pair]}
    fine = {(pair, w, a30, a32) for pair, _, _, _, a30, a32, w, *_ in final}
    assert fine <= coarse and len(fine)==102
    assert len({(pair,w) for pair,w,_,_ in fine})==93
    print('PASS checkpoint of 20 pairs, 105 refined witnesses, 102 signatures and 93 pair/state choices')
    # Incoming at 18 on Z14[6], see ../75-h/i18.md.
    now = [r for r in final if r[6][0]=='I']
    selected = {(pair,w,a30,a32) for pair,w,a30,a32 in fine if w[0]=='I'}
    assert len(now)==len(selected)==48
    assert {(r[0],r[6],r[4],r[5]) for r in now}==selected
    assert len({(r[0],r[6]) for r in now})==45
    allowed = sorted({r[0] for r in now}, key=lambda ab: ab[::-1])
    assert set(kept)-set(allowed)=={(27,3),(28,3),(30,2),(32,1)}
    with (DATA / 'allowed.csv').open() as f:
        assert allowed == [(int(t['a']), int(t['b'])) for t in csv.DictReader(f)]
    print('PASS 16 pairs, 48 signatures and 45 pair/state choices')


if __name__ == '__main__':
    args = argparse.ArgumentParser()
    args.add_argument('--generate', action='store_true')
    main(args.parse_args().generate)
