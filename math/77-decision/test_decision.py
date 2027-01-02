"""Unit and integration tests. Constructed examples are algebra only."""
import itertools
import json
import unittest

import decision as d


class TestDecision(unittest.TestCase):
    def test_affine_family(self):
        labels = ['13.1', '15.0', '15.2', '16.0']
        tags = [1, 65, 4, 0]
        # The earlier unit must not be used to repair this suffix.
        lost = d.coset_test(labels, tags, [1, 3, 2, 2], 2)
        self.assertEqual(lost, {'loss_row': 1})
        live = d.coset_test(labels, tags, [1, 3, 2, 1], 2)
        self.assertEqual(live, {'lift_word': labels[1:]})
        self.assertEqual(d.coset_test(labels, [1, 0, 4, 0], [0]*4, 2),
                         {'previously_lost': True})

    def test_late_pivots(self):
        # C4 + C2 with chronological generators g, h, 2g. The obstruction
        # sends g and h to 1. Dropping g AND h would lose a lift.
        words = d.kernel_words([1, 1, 0])
        self.assertEqual(words, {0: 3, 2: 4})
        self.assertEqual(d.kernel_words([1, 0, 0]), {1: 2, 2: 4})
        # Exhaustive small example with nontrivial carries in two summands.
        generators = [(1, 0), (0, 1), (2, 0), (0, 2)]
        def elt(w):
            return tuple(sum(generators[j][k] for j in d.bits(w)) % 4 for k in (0, 1))
        for a, b in itertools.product(range(4), repeat=2):
            cols = [a, b, 0, 0]
            keep = d.kernel_words(cols)
            for first in range(5):
                want = {elt(w) for w in range(0, 16, 1 << first) if not d.evaluate(cols, w)}
                got = {(0, 0)}
                for i, w in keep.items():
                    if i >= first:
                        u, v = elt(w)
                        got |= {((x+u) % 4, (y+v) % 4) for x, y in got}
                self.assertEqual(got, want)

    def test_duals(self):
        for cols in itertools.product(range(8), repeat=3):
            span = d.Span(cols)
            image = {d.evaluate(cols, w) for w in range(8)}
            for v in range(8):
                row = span.dual(v, 3)
                if v in image:
                    self.assertEqual(row, 0)
                    self.assertEqual(d.evaluate(cols, span.reduce(v)[1]), v)
                else:
                    self.assertTrue(all((row & y).bit_count() % 2 == 0 for y in image))
                    self.assertEqual((row & v).bit_count() % 2, 1)

    def test_hidden_second_double(self):
        # Two nonzero leading columns may give a new later double on their sum.
        active, info = d.one_line([2], 4, 8, [1, 2, 4], [8, 10, 2])
        self.assertEqual((info['state'], info['pivot'], active), ('C', 1, [3, 4]))
        active, next_info = d.one_line([8, 10], 5, 18, active, [16, 0])
        self.assertEqual((next_info['state'], next_info['pivot'], active), ('C', 3, [4]))
        kept, hit = d.one_line([3, 11], 4, 8, active, [])
        self.assertEqual((hit['state'], kept), ('I', [4]))
        with self.assertRaises(ValueError):
            d.one_line([1], 4, 8, [1], [2])

    def test_seed(self):
        seed = json.loads((d.HERE / 'through17.json').read_text())
        hist = []
        with self.assertRaises(d.OpenRow) as raised:
            d.check(seed, hist)
        q = raised.exception.request
        self.assertEqual((q['section'], q['grade'], len(q['inputs'])), ('D', 18, 25))
        self.assertEqual([k for k, v in zip(q['inputs'], q['columns']) if v is None],
                         ['12.1', '13.0', '13.1', '13.2', '13.3', '14.0', '14.1', '14.2'])
        self.assertEqual(hist[-2]['lift201']['12.1'], ['12.1', '14.3', '15.0'])
        self.assertEqual(hist[-2]['lift201']['13.3'], ['13.3', '14.3', '15.0'])
        self.assertEqual(hist[-2]['X15_projections']['15.0'], 65)
        self.assertEqual(hist[-2]['vertical200'], [0, 1, 2, 4, 5])
        seed['O']['13'][-1] = 1
        with self.assertRaisesRegex(ValueError, 'd1'):
            d.check(seed, [])

    def test_incoming_18(self):
        data = json.loads((d.HERE / 'through17.json').read_text())
        data['D']['18'] = [0]*25
        with self.assertRaisesRegex(ValueError, 'grade 18 must hit unit 8'):
            d.check(data, [])
        data['D']['18'][8] = 8
        with self.assertRaisesRegex(ValueError, 'grade 18 columns must sum to 8'):
            d.check(data, [])

    def test_algebraic_completion(self):
        # Model each possible choice of the pivot on units 2 and 4.
        # Neither value of the degree-164 coefficient is assumed.
        for pivot in (9, 10):
            data = json.loads((d.HERE / 'through17.json').read_text())
            data['D']['18'] = [0]*25
            data['D']['18'][pivot] = 8
            for _ in range(60):
                history = []
                try:
                    out = d.check(data, history)
                    break
                except d.OpenRow as e:
                    q = e.request
                k, s, labels = q['section'], q['grade'], q['inputs']
                cols = [0]*len(labels)
                if k == 'D':
                    rank = {19: 3, 20: 1}.get(s, d.X[s] - int(s in (21, 23, 30, 32, 34)))
                    basis = [1 << j for j in range(d.X[s])]
                    if s in d.TARGETS:
                        basis.remove(1 << (d.TARGETS[s].bit_length()-1))
                    for i in range(rank):
                        cols[i] = basis[i]
                if k == 'O':
                    kill = {18: ['13.3', '15.7'], 19: ['16.0'], 20: ['17.0', '18.0'],
                            21: ['18.1'], 22: ['17.1', '20.1', '20.2', '20.3']}
                    for j, label in enumerate(kill.get(s, [])):
                        cols[labels.index(label)] = 1 << j
                self.assertNotEqual((k, s), ('R', 18))
                data[k][str(s)] = cols
            else:
                self.fail('did not finish mock calculation')
            self.assertEqual((out['a'], out['b']), (33, 0))


if __name__ == '__main__':
    unittest.main()
