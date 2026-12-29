"""Stable ninth obstruction in terms of two span-four entries."""
from pathlib import Path
import sys
import estables

if not __debug__:
    raise RuntimeError("Keep assertions enabled")


def chart():
    from verify_cut37 import load_s0
    data = load_s0()
    source, target = 13313, 14785
    for i, row in ((source, (195,25)), (target, (202,26))):
        b = data['bullets'][i]
        assert (round(b['x']), round(b['y'])) == row
    assert b['l'] == 9000
    assert any(r['p'] == [target] for r in data['prods'][str(source)])
    print('PASS permanent cycle 14785 in the h3 image', flush=True)


if __name__ == "__main__":
    sys.path.insert(0, str(estables.here.parent/'32-prime2-dec26-cut37-lemmas'))
    chart()
    estables.run(Path(__file__).with_suffix(".hpp"))
