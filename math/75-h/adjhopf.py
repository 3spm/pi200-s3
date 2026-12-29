"""Check the two primary products needed for the obstruction at 29."""
from pathlib import Path
import gzip
import json

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

here = Path(__file__).resolve().parent


def main():
    data = here.parent / "49-targets" / "primary.json.gz"
    cells = json.loads(gzip.decompress(data.read_bytes()))
    for target, degree, expected in [(198, 1, 0), (199, 2, 4)]:
        units = []
        value = 0
        for n, s, i, col in cells:
            if (n, s) != (target, 29):
                continue
            units.append(i)
            for d, j, op in col:
                if d == degree and j == 0:
                    assert op == 1
                    value ^= 1 << i
        assert sorted(units) == list(range(3 if target == 198 else 4))
        assert value == expected
    print("PASS primary double of T28[1] vanishes and e T28[1] is Y29[4]")


if __name__ == "__main__":
    main()
