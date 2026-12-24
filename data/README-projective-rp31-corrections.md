# Two classes of corrections miss the last RP31 detector

**754 candidate pairs remain.** The [pure RP31 result](README-projective-rp31-one-coefficient.md)
leaves one possible second-differential target, (192,16,24).
Two natural ways to cancel that target do not work. This does
not determine its coefficient on the pure source or exclude
all other corrections. Labels are (absolute degree, decimal
mask, projective cell index). The suspension is 169-fold,
and the existing tower and secondary comparisons are used.

## The paired complex correction has zero second differential

Use CP12/CP9 with complex cells 10, 11 and 12. The width-32
secondary system leaves 9,544 scalar relations. Its degree-191
source column has identically zero second differential.
The quotient comparison pulls this source back to the sum
of the degree-191 and degree-189 sources on CP12.

In the [full CP15 normal form](cp15-width26-obstruction.json)
the corresponding pair of source columns has just one
possible nonzero output after summing, namely (192,16,24).
Both the source sum and this target restrict to their exact
namesakes on CP12. Naturality therefore forces the possible
coefficient of the sum to be zero on CP15 as well. The paired
correction cannot cancel the pure source's last real detector.

## Corrections from the top eight real cells also miss it

Use RP31/RP23. The width-28 secondary system leaves 77,416
scalar relations. Its four filtration-11 columns are in
degrees 200, 196, 194 and 193. In all four columns the target
(192,16,24) has coefficient zero, for every solution of the
retained equations. The primary quotient pullback to RP31
sends all four source labels and all 20 target labels to their
exact namesakes. Thus no combination pulled back from the
top eight real cells changes this target. Corrections involving
earlier real cells have not all been ruled out.

Run `python3 -B data/replay-rp31-corrections.py` to check the
two compact normal forms and primary comparisons.
With `--rebuild`, run the script by absolute path from the root of
the [pinned full-source tree](https://github.com/3spm/pi200-s3/tree/13a79fb)
to regenerate both stunted secondary normal forms and primary maps.
It uses Python and a C++17 compiler.
