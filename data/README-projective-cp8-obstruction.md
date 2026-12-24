# The complex-projective second obstruction through CP8 is one bit

**754 candidate pairs remain.** This is a finite-stage reduction in
the order-four test, not the construction of an actual map. In the
169-fold suspension of CP8, the complex-projective filtration-11
bottom symbol crosses the second Adams differential **if and only
if one coefficient p is zero**. The calculation has not fixed p.

Use the same ordinary tower and secondary comparison as the
[full projective audit](README-projective-complexification.md).
Labels below are (absolute degree, decimal mask, projective cell index).
The compact width-26 matrix is included alongside this note.

## Matrix and naturality

The two filtration-11 source symbols on CP8 are z=(171,1,2)
and w=(183,1,14). In degree one lower and filtration 13 there
are 14 target labels. Reducing 26,646 secondary equations gives

    d2(z) = p · (184,16,16) + l · ((172,1,4) + (172,2,4)).

In the solver's coordinates p is the single entry
((151,11,2),(152,9,0)); these are minimized relative resolution
labels, not degrees of an ordinary sphere map.

The lower term is zero in the actual comparison. The [real-projective
finite-stage calculation](https://github.com/3spm/pi200-s3/blob/13a79fb/bounds_20261220/proofs/degrees/four.md)
proves the second differential of the pure top z on RP15 vanishes.
The explicit primary map from complexification of RP15 into CP7
sends the restriction of z to that same pure top and is injective
on the filtration-13 obstruction space (rank 11 of 11). Thus the
restriction of d2(z) to CP7 is zero. In that restriction the two
labels with degree 172 stay independent, proving l=0.

## The optional degree-183 correction cannot cancel p

Three rows of the width-26 matrix suffice. Write r and t for the w
coefficients of (184,8,16) and (170,8,2) respectively. The matrix
identifies its (184,16,16) coefficient with r+t. Both lower
diagnostics vanish on z. Consequently, for a candidate z+c·w,
vanishing of the first two diagnostic rows gives c·r=c·t=0.
The third row is then p+c·(r+t)=p. Conversely when p=0 the
pure z is a second cycle.

In particular, the earlier shared detector (184,4,16) is zero
in this strengthened local computation. It should not be used
as the degree-185 obstruction. The remaining target (184,16,16)
is not seen by the full real pullback in the earlier audit.
This explains why the two projective routes cannot simply be
treated as equivalent at this step. Higher cells and higher
differentials are not settled here.

To replay the rank test directly, run
`python3 -B data/replay-cp8-obstruction.py`.
To rebuild the compact matrix and both primary comparison maps,
run that script with `--rebuild` from the root of the pinned
[full-source tree](https://github.com/3spm/pi200-s3/tree/13a79fb)
(the script itself can be passed by absolute path). This uses
Python and a C++17 compiler.
