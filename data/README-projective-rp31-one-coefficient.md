# One second-differential coefficient remains for the pure RP31 symbol

**754 candidate pairs remain.** The specific pure real-projective
source used in the order-four test has at most one nonzero second
differential on the full RP31. This does not fix the coefficient,
decide the fate of corrected sources, or assert permanence.

The [RP23 calculation](README-projective-rp23.md) gives
the pure complex source z on CP15 the second differential

    (184,16,16) + a·(192,4,24) + b·(192,8,24) + c·(192,16,24).

Here labels are (absolute degree, decimal mask, projective cell
index); these statements use the existing tower and comparison.
The fixed (184,16,16) coefficient comes from the
[CP9 computation](README-projective-cp9-rp19.md) and pulls back to
zero on RP31.

Rebuilding the CP12 equations at width 28 and eliminating to
the scalar rows gives 32,001 retained relations. In the pure
bottom column of its compact matrix, both (192,4,24) and
(192,8,24) vanish. All three cell-24 labels restrict identically
from CP15 to CP12, and z restricts to the pure bottom symbol.
Naturality therefore forces a=b=0 on CP15. The one remaining
cell-24 target (192,16,24) pulls back identically into RP31;
the same primary comparison takes z to the pure real symbol.
So for this particular source on RP31 the remaining d2 is

    c · (192,16,24).

The present calculation does not determine c. If c is zero,
the pure real source is a second cycle on all of RP31. If c is
one, the pure source fails, but this alone does not rule out
adding other real source symbols.

Run `python3 -B data/replay-rp31-one-coefficient.py` to replay
the primary basis and matrix checks from the compact inputs.
With `--rebuild`, run the script by absolute path from the
[pinned full-source tree](https://github.com/3spm/pi200-s3/tree/13a79fb)
to regenerate the width-28 CP12 matrix and both primary maps.
The underlying width-26 CP15 normal form and low-row calculation
are replayed by the separate RP23 script.
