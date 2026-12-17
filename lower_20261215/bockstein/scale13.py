"""Recompute both cone products for the second degree-61 input."""
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from detection import verify as check_base
from primary import Chart, here
from verify_matrices import apply, comp, prods

if not __debug__:
    raise SystemExit("Run with assertions enabled.")


def pairings():
    exe = here/'prod_W'
    if not exe.exists():
        subprocess.run(['sh', 'detect_W.sh'], cwd=here, check=True, stdout=subprocess.DEVNULL)
    tables = {}
    with TemporaryDirectory() as folder:
        for name in ('nu', 'W'):
            out = Path(folder)/name
            env = dict(os.environ, CONE='4')
            env.pop('BOTTOM', None)
            env.pop('ADD_ETA', None)
            if name == 'W':
                env['ADD_ETA'] = '1'
            subprocess.run(
                [str(exe), str(here/'../../work/wide'), str(out),
                 '69', '3', '13', '13', '131', '200'],
                check=True, env=env, input=b'131 10 1\n131 10 2\n131 10 3\n',
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            matrix = [prods(out, 131, 10, x, 69, 3) for x in (1, 2, 3)]
            assert matrix == [[1, 0], [0, 0], [1, 0]], matrix
            tables[name] = matrix
    return tables


def verify():
    old = check_base()
    assert old['detected_mask'] == 3 and old['output_by_pinch'] == {'h_1^2 h_6': 0, 'h_2 h_5^2': 3}
    u = Chart(3, 13, here/'../../work/wide')

    def d(n, f):
        return len(u.row(n, f))

    first = {n: next(f for f in range(14) if d(n, f))
             for n in (61, 62, 68, 69, 131, 132, 133, 135, 199, 200, 201)}
    assert first == {61: 7, 62: 7, 68: 8, 69: 8, 131: 9, 132: 9, 133: 11,
                     135: 10, 199: 12, 200: 11, 201: 12}
    assert d(61, 8) == d(62, 7) == d(68, 9) == d(69, 8) == 1
    assert d(62, 8) == d(69, 9) == d(68, 10) == d(100, 9) == 0
    assert u.op(61, 8, 8) == [1] and u.op(68, 9, 64) == [1]
    assert d(131, 10) == d(135, 10) == 2 and d(200, 13) == 6
    assert u.op(131, 10, 2) == u.op(131, 10, 4) == [0, 0]

    # Every ambiguity in the left lift is an image of one of the top-cell groups.
    tops = {
        'h_2 h_5^2': comp(u.op(169, 12, 32), comp(u.op(138, 11, 32), u.op(135, 10, 4))),
        'h_1^2 h_6': comp(u.op(137, 12, 64), comp(u.op(136, 11, 2), u.op(135, 10, 2))),
    }
    assert list(tops.values()) == [[0, 0], [0, 0]]

    # The right kernel comes from a coextension of h_1 followed by h_1 h_6.
    tail = comp(u.op(137, 12, 64), u.op(136, 11, 2))
    assert tail == [0, 0, 0, 0]
    tables = pairings()

    # The actual doubles factor through precomposition with eta in degree 199.
    doubles = u.op(199, 12, 2)
    assert doubles == [32, 0]
    assert all(apply(doubles, x) & 1 == 0 for x in range(4))
    assert all(d(201, f) == 0 for f in range(12))
    return {
        'first_filtration': first,
        'sigma_61_8_then_Sq64': [u.op(61, 8, 8), u.op(68, 9, 64)],
        'raw_matrices_by_bottom_masks_1_2_3': tables,
        'U135_10_top_corrections': tops,
        'h1_h6_on_U136_11': tail,
        'by_pinch_for_bottom_1_or_3': {'h_1^2 h_6': 0, 'h_2 h_5^2': 1},
        'U201_through_filtration_11': [d(201, f) for f in range(12)],
        'U199_12_eta': doubles,
        'conditional_on_the_input_and_compatible_extensions': {
            'old_detection': [12, 3], 'new_detection': [13, 1],
            'new_independent_residues': 1
        },
    }


if __name__ == '__main__':
    print(json.dumps(verify(), indent=2))
