"""Plan and check the finite image calculation for b. Standard library only.

The checker verifies the linear algebra conditional on the supplied geometric
columns. A missing column is never read as a zero. See README.md for semantics.
"""
import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DIGEST = 'c7ce21502af83485a1acb22c830100cb482dc87b7024e66a0f31c0c75bfd33e5'
TARGETS = {18: 8, 21: 18, 30: 3, 32: 1, 34: 6}
# Retain all five letters for endpoint comparisons. The second is now
# fixed to S, leaving four residual rows with the following birth limits.
LIMITS = {18: (15, 18), 30: (19, 28), 32: (23, 30), 34: (23, 30)}
with (HERE / 'layers.csv').open() as f:
    rows = list(csv.DictReader(f))
Y, X, Z = ([int(row[name]) for row in rows] for name in ('Y199', 'X200', 'Z201'))


def require(condition, msg):
    if not condition:
        raise ValueError(msg)


def bits(x):
    while x:
        yield (x & -x).bit_length() - 1
        x &= x - 1


def evaluate(columns, word):
    value = 0
    for i in bits(word):
        value ^= columns[i]
    return value


class Span:
    """F2 elimination with a preimage in the original input coordinates."""
    def __init__(self, cols=()):
        self.rows = {}
        for i, c in enumerate(cols):
            self.insert(c, 1 << i)

    def reduce(self, v):
        word = 0
        while v and (k := v.bit_length() - 1) in self.rows:
            value, source = self.rows[k]
            v ^= value
            word ^= source
        return v, word

    def insert(self, v, source):
        r, w = self.reduce(v)
        if r:
            self.rows[r.bit_length() - 1] = r, source ^ w
        return r, w

    def dual(self, v, dim):
        """A row annihilating this span, taking v to one if possible."""
        r, _ = self.reduce(v)
        if not r:
            return 0
        # Full normal form is linear. reduce() may stop at a free top bit,
        # so continue below that bit before reading the chosen coordinate.
        k = r.bit_length() - 1
        row = 1 << k
        for j in sorted(self.rows):
            if j > k and (self.rows[j][0] & row).bit_count() % 2:
                row |= 1 << j
        require(row < (1 << dim) and (row & v).bit_count() % 2, 'bad separator')
        return row


def kernel_words(cols):
    """Keep dependent columns as words on old generators, later births first.

    The callers have an elementary associated filtration and generate every
    suffix. These hypotheses are essential for omitting twice the pivot lifts.
    """
    span = Span()
    keep = {}
    for i in reversed(range(len(cols))):
        r, w = span.insert(cols[i], 1 << i)
        if not r:
            keep[i] = w ^ (1 << i)
    return dict(sorted(keep.items()))


def supplement(cols, n):
    span = Span(cols)
    return [i for i in range(n) if span.insert(1 << i, 0)[0]]


def trace(live, words):
    """Each survivor keeps its first label. Bits here index the old list."""
    return {live[i]: [live[j] for j in bits(w)] for i, w in words.items()}


def birth(label):
    return int(label.split('.')[0])


def arrivals(s, indices):
    return [f'{s}.{i}' for i in indices]


def propagate(tags, words):
    return [evaluate(tags, w) for w in words.values()]


def coset_test(labels, tags, columns, dim):
    """Certify whether the grade-15 bit is attained after this lift."""
    start = next((j for j, k in enumerate(labels) if birth(k) >= 15), len(labels))
    p = sum((v & 1) << j for j, v in enumerate(tags[start:]))
    if not p:
        return {'previously_lost': True}
    cols = columns[start:]
    rows = [sum(((v >> i) & 1) << j for j, v in enumerate(cols)) for i in range(dim)]
    span = Span(rows)
    r, lam = span.reduce(p)
    if not r:
        require(evaluate(rows, lam) == p, 'invalid grade-15 loss row')
        return {'loss_row': lam}
    v = span.dual(p, len(cols)) << start
    require(evaluate(columns, v) == 0 and evaluate(tags, v) & 1, 'invalid grade-15 word')
    return {'lift_word': [labels[j] for j in bits(v)]}


def one_line(cols, dim, mask, active, residuals):
    """Record the quotient test, its witnesses and the next kernel basis."""
    span = Span(cols)
    row = span.dual(mask, dim)
    if not row:
        require(not residuals, 'a hit target needs an empty residual list')
        return active, {'state': 'I', 'incoming_word': span.reduce(mask)[1]}
    require(len(residuals) == len(active), 'missing double tests')
    out, proofs = [], []
    pivot = None
    for word, v in zip(active, residuals):
        bit = (v & row).bit_count() % 2
        r, w = span.reduce(v ^ (mask if bit else 0))
        require(not r, 'residual outside the incoming image plus the predicted line')
        proofs.append([bit, w])
        if bit and pivot is None:
            pivot = word
        else:
            out.append(word ^ pivot if bit else word)
    return out, {'state': 'C' if pivot is not None else 'S', 'dual': row,
                 'pivot': pivot, 'bit_and_incoming_word': proofs}


def verify_layers(path):
    if path.is_dir():
        path = path / 'bounds_20261220/source/bockstein_20261214/left/full21.res'
    require(hashlib.sha256(path.read_bytes()).hexdigest() == DIGEST, 'unexpected resolution hash')
    with path.open() as f:
        require(list(map(int, next(f).split())) == [0, 46, 3, 204, 13670], 'header')
        cells = Counter()
        for line in f:
            n, s, i = map(int, line.split()[:3])
            require(cells[n, s] == i, 'unexpected basis order')
            cells[n, s] += 1
    for n, layer in zip((199, 200, 201), (Y, X, Z)):
        require(layer == [cells[n, s] for s in range(37)], f'wrong dimensions in {n}')


def branches():
    possibilities = runpy.run_path(str(HERE.parent / '75-h/w.py'))['possibilities']
    rows = list(possibilities(details=True))
    require(len(rows) == 105, 'unexpected number of refined witnesses')
    sigs = set()
    for pair, _, _, _, _, _, state, u, _, _ in rows:
        require(state[1] == 'S' and u == int(state[0] == 'S'), 'violates theta = 0')
        require(state[2] != 'C' or state[0] == 'I', 'violates c30 <= i18')
        sigs.add((*pair, state))
    require(len(sigs) == 93, 'unexpected number of pair/state choices')
    with (ROOT / 'data/allowed.csv').open() as f:
        allowed = {(int(r['a']), int(r['b'])) for r in csv.DictReader(f)}
    require({(a, b) for a, b, st in sigs} == allowed, 'integer projections disagree')
    return sigs


def plan():
    require([int(row['grade']) for row in rows] == list(range(37)), 'wrong grade order')
    require([sum(X[:s+1]) for s in (15, 19, 23, 34, 35)] == [25, 46, 65, 125, 132],
            'wrong degree-200 prefixes')
    print('Input bounds before removing dependent generators')
    for name, target, source, last in [('D', X, Z, 34), ('O', Y, X, 36)]:
        raw = sum(target[s]*sum(source[:s]) for s in range(11, last+1))
        free = sum(target[s]*sum(source[:s-1]) for s in range(11, last+1))
        print(name, 'through', last, 'bits <=', raw, 'excluding adjacent zeros <=', free)
    print('grade mask Xdim Dcols<= source_end tests<=')
    for t, limit in LIMITS.items():
        print(t, TARGETS[t], X[t], sum(Z[:t]), *limit)
    print('Grade 21 is fixed to S by i21 = c21 = 0')
    print('Total tests <=', sum(n for _, n in LIMITS.values()),
          'residual bits <=', sum(X[t]*n for t, (_, n) in LIMITS.items()))
    sigs = branches()
    for label, states in [('all', 'ICS'), ('hit', 'I'), ('unhit', 'CS'), ('double', 'C')]:
        pairs = {(a, b) for a, b, st in sigs if st[0] in states}
        print(label, 'at 18:', len(pairs), 'pairs,', sum(b == 0 for a, b in pairs), 'with b=0')


class OpenRow(Exception):
    def __init__(self, request):
        self.request = request


def read_row(data, section, s, inputs, dim, adjacent=False):
    # The minimal tower has d1=0 on the new vertical units.
    key = str(s)
    default = [0 if adjacent and birth(k) == s-1 else None for k in inputs]
    values = data[section].get(key, default)
    name = f'{section}[{s}]'
    require(type(values) is list and len(values) == len(inputs),
            f'{name} needs {len(inputs)} columns')
    for j, (v, d) in enumerate(zip(values, default)):
        if v is not None:
            require(type(v) is int and 0 <= v < (1 << dim), f'{name}[{j}] invalid mask')
            require(d is None or v == d, f'{name}[{j}] violates d1=0')
    if None in values:
        raise OpenRow({'section': section, 'grade': s, 'output_dimension': dim,
                       'inputs': inputs, 'columns': values})
    return values


def check(data, history):
    keys = {'D': range(11, 35), 'O': range(11, 37), 'R': TARGETS}
    require(type(data) is dict and set(data) == set(keys), 'expected D, O, R objects')
    for name, grades in keys.items():
        require(type(data[name]) is dict and set(data[name]) <= set(map(str, grades)),
                f'unrecognized grades in {name}')
    z, x, tags = [], [], []
    incoming, length, died = {}, 0, None
    # One label per surviving birth. z is allowed to have relations among
    # its vertical units. The list x is independent on each associated grade
    # through 34. Units at 35 are only needed to correct the last obstruction.
    for s in range(11, 37):
        step = {'grade': s}
        history.append(step)
        if s <= 34:
            cols = read_row(data, 'D', s, z, X[s], True)
            incoming[s] = cols
            keep = kernel_words(cols)
            step['D_rank'] = len(z) - len(keep)
            if s < 34:
                step['lift201'] = trace(z, keep)
                z = list(step['lift201']) + arrivals(s, range(Z[s]))
            if s <= 20:
                expected = {16: 1, 17: 2, 19: 3, 20: 1}.get(s, 0)
                if s == 18:
                    hit = int(not Span(cols).reduce(8)[0])
                    expected = hit
                require(step['D_rank'] == expected, f'D rank at {s} contradicts section 74')
        cols = read_row(data, 'O', s, x, Y[s], True)
        if s >= 16:
            step['coset'] = coset_test(x, tags, cols, Y[s])
        keep = kernel_words(cols)
        old_rank = step['O_rank'] = len(x) - len(keep)
        step['lift200'] = trace(x, keep)
        tags = propagate(tags, keep)
        x = list(step['lift200'])
        if s <= 34:
            units = supplement(incoming[s], X[s])
            length += X[s] - step['D_rank'] - old_rank
        elif s == 35:
            units = list(range(X[s]))
            length -= old_rank
        else:
            units = []
            length -= old_rank  # O36 on vertical X35 is zero
        step['vertical200'] = units
        x += arrivals(s, units)
        tags += [(1 << j) if s == 15 else 0 for j in units]
        if s <= 34:
            require(length == len(x), 'length recursion')
        if s == 20:
            require(length == 33-hit, 'inconsistent length through 20')
        if s == 27:
            require(sum(birth(k) <= 20 for k in x) == 28-hit, 'inconsistent length of J')
        if s >= 15:
            suffix = [(k, v) for k, v in zip(x, tags) if birth(k) == 15]
            step['X15_projections'] = dict(suffix)
            if s >= 18:
                # Bits 1 and 64 agree. Bit 128 is absent in the third kernel.
                require(all(not (v & 128) and (v & 65) in (0, 65) for k, v in suffix),
                        'outside the grade-15 kernel')
                if s <= 27:
                    require(len(suffix) == 7, 'all seven directions lift through 27')
            if died is None and not any(v & 1 for k, v in suffix):
                died = s
                step['first_loss_of_coset'] = True
                require('loss_row' in step['coset'], 'loss has no certificate')
            if died is None and s >= 16:
                require('lift_word' in step['coset'], 'survival has no certificate')
    final = [k for k in x if birth(k) <= 34]
    projected = {k: v for k, v in zip(x, tags) if birth(k) == 15}
    require(len(final) == length, 'image length mismatch')
    history.append({'image_length': length, 'ordered_labels': final,
                    'grade15_first_loss': died, 'hit18': hit})
    active, end, state = [], 0, ''
    for t, mask in TARGETS.items():
        if t == 21:
            # The marked comparison rules out a new pivot here. Keep
            # every active word for grade 30. Audit any older table
            # that already supplies the former grade-21 residuals.
            require(Span(incoming[t]).reduce(mask)[0], 'incoming line at 21 contradicts i21 = 0')
            if '21' in data['R'] and data['R']['21'] != []:
                values = read_row(data, 'R', t, active, X[t])
                _, result = one_line(incoming[t], X[t], mask, active, values)
                require(result['state'] == 'S', 'double at 21 contradicts theta = 0')
                history.append({'target': t, 'words': active.copy(), **result})
            else:
                history.append({'target': t, 'words': [], 'state': 'S', 'fixed': True})
            state += 'S'
            continue
        last, bound = LIMITS[t]
        active += [1 << j for j, k in enumerate(final) if end < birth(k) <= last]
        end = last
        require(len(active) <= bound, f'too many inputs at {t}')
        required = active if Span(incoming[t]).reduce(mask)[0] else []
        values = read_row(data, 'R', t, required, X[t])
        if t == 18:
            for w, v in zip(required, values):
                k = final[w.bit_length()-1]
                if k in projected:
                    require(v == 8*(projected[k] & 1), 'grade-15 double contradicts section 58')
        active, result = one_line(incoming[t], X[t], mask, active, values)
        state += result['state']
        history.append({'target': t, 'words': required, **result})
        if t == 18 and died is None and not hit:
            require(state == 'C', 'the surviving grade-15 family forces a double')
    b = state.count('C')
    a = 1 + length - 2*b
    require((a, b, state) in branches(), 'inconsistent with the endpoint enumeration')
    return {'conditional_on_geometric_inputs': True, 'b': b, 'a': a,
            'image_length': length, 'state': state, 'grade15_first_loss': died}


def unique_object(pairs):
    require(len(pairs) == len(dict(pairs)), 'duplicate JSON key')
    return dict(pairs)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--verify-archive', type=Path, help='archive root or full21.res')
    action = p.add_mutually_exclusive_group()
    action.add_argument('--plan', action='store_true', help='print the workload')
    action.add_argument('--next', type=Path, help='show first unfinished row')
    action.add_argument('--check', type=Path, help='require complete table')
    p.add_argument('--trace', action='store_true', help='include kernel words and witnesses')
    args = p.parse_args()
    try:
        if args.verify_archive:
            verify_layers(args.verify_archive)
            print('PASS layers.csv agrees with the archived resolution')
        path = args.check or args.next
        if not path:
            plan()
            return
        history = []
        data = json.loads(path.read_text(), object_pairs_hook=unique_object)
        try:
            result = check(data, history)
        except OpenRow as exc:
            if args.check:
                p.error(f"incomplete {exc.request['section']} row at {exc.request['grade']}")
            result = {'open': exc.request}
        if args.trace:
            result['trace'] = history
        print(json.dumps(result, indent=2))
    except (ValueError, OSError) as e:
        p.error(str(e))


if __name__ == '__main__':
    main()
