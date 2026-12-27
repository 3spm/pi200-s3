"""Regenerate the ordinary affine chart columns for the signed calculation."""
from pathlib import Path
import sys

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Keep assertions enabled")
    archive = Path(sys.argv[1]).resolve()
    assert len(sys.argv) in (2, 6, 8)
    lo, hi, first, last = map(int, sys.argv[2:6]) if len(sys.argv)>2 else (186,211,16,29)
    cutoffs = list(map(int, sys.argv[6:])) if len(sys.argv)>6 else [31,31]
    # The archived chart reads its root from argv[1].
    del sys.argv[2:]
    sys.path.insert(0, str(archive / "bounds_20261220/proofs"))
    import chartcalc as c

    def emit(n, s, x, column, *tail):
        print(n, s, x, len(column), *(v for pair in sorted(column.items()) for v in pair),
              *tail)

    for gap in (2, 3):
        for n in range(lo+1, min(hi+1,207-gap)):
            for s in range(max(first,9+gap), min(last,cutoffs[gap-2])+1-gap):
                if (0, n, s) not in c.t.m or not c.P.dim.get((n, s), 0):
                    continue
                if gap == 2:
                    for i in range(c.P.dim[n, s]):
                        emit(n, s, i, c.d2(n, s, 1 << i))
                else:
                    inputs, values, boundaries = c.third(n, s)
                    for x, column in zip(inputs, values, strict=True):
                        emit(n, s, x, column, len(boundaries), *boundaries)
        print(-1)
