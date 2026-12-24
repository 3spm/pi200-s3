# The real-projective symbol passes d2 through RP23

**754 candidate pairs remain.** In the 169-fold suspension of RP23,
the filtration-11 symbol with bottom degree-170 coefficient zero
and top degree-171 coefficient one is a second cycle. This extends
the [RP19 result](README-projective-cp9-rp19.md) by four cells.
It does not give a permanent cycle on RP23 or a map from RP31.

Use the existing tower and secondary comparisons. Rebuild the
secondary system on CP15 at width 26 and project to the scalar
columns: 56,680 relations remain. Use labels
(absolute degree, decimal mask, projective cell index).
On the pure degree-171 source z, only these eight targets
can occur:

    (192,4,24), (192,8,24), (192,16,24),
    (184,8,16), (184,16,16),
    (172,1,4), (172,2,4), (170,8,2).

Restriction to CP9 sends z to z, the first three targets to zero,
and the other five to their exact namesakes. By the
[CP9 calculation](README-projective-cp9-rp19.md), on the actual
comparison the last five are therefore zero except for
(184,16,16), whose coefficient is one. In particular the entire
second differential on CP15 has the form

    d2(z) = (184,16,16) + a·(192,4,24)
                          + b·(192,8,24) + c·(192,16,24).

Complexification of RP23 into CP15 pulls z back to the exact
pure real source. The primary calculation verifies that both
the fixed target and the three cell-24 targets pull back to zero.
Thus the real source has zero second differential through RP23
regardless of the values of a, b and c. The full pullback to RP31
does see the cell-24 labels, so this argument alone does not clear
the next real cell or rule out cancellation by other source symbols.

To replay, run `python3 -B data/replay-rp23-obstruction.py`.
For the secondary solver and both raw primary comparisons, run
that script with `--rebuild` from the root of the
[pinned full-source tree](https://github.com/3spm/pi200-s3/tree/13a79fb)
(with the script itself passed by absolute path). This uses
Python and a C++17 compiler.
