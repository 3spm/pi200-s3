# The CP8 bit is one; the real route passes through RP19

**754 candidate pairs remain.** The filtration-11 complex-projective
criterion for an order-four class is blocked at the second Adams
differential. Its real-projective counterpart clears that differential
through RP19. Higher differentials and the rest of RP31 remain open.
Both statements use the project's existing tower and secondary
comparisons.

## Two columns on CP9

Use the 169-fold suspension. In filtration 11 the CP9 source
has z=(171,1,2) and w=(187,1,18), with labels
(absolute degree, decimal mask, projective cell index). Rebuilding
the width-26 secondary system and reducing to its scalar rows
gives 27,400 retained relations and these columns:

    d2(z) = (184,16,16) + q · ((172,1,4) + (172,2,4)),
    d2(w) =              r · ((172,1,4) + (172,2,4)).

The coefficient of (184,16,16) is the **constant 1**, not a free
parameter, and w is zero on that target. The matrix and the raw
finite-source reconstruction are included.

Under restriction to CP8, z is the pure bottom symbol, w is zero,
and the three target labels in this display restrict to the same
three labels. The earlier [CP8 calculation](README-projective-cp8-obstruction.md)
proves that the two 172 coordinates of the pure bottom's d2 are
zero. The two coordinates still designate independent classes on
CP8, so naturality gives q=r=0. It also determines the former
CP8 obstruction bit: p=1. No filtration-11 class on CP8 with the
required leading bottom symbol can pass d2, even using the
optional degree-183 correction. In particular, no actual map
on CP15 realizes that specific order-four criterion.

## The real restriction erases this obstruction

The complexification RP19 → CP9 takes a real line to its complex
span. On the primary cochain complexes the induced map keeps
the matching even cells. The recorded map descends through the
scalar cancellations: z pulls back to the pure degree-171
symbol (with zero degree-170 coefficient), while the fixed
target (184,16,16) pulls back to zero. Therefore the pure
degree-171 symbol *is* a second cycle on RP19. This advances
the separate real criterion past the previous RP15 result,
but does not assert that an actual RP19 or RP31 map exists.

Run `python3 -B data/replay-cp9-rp19-obstruction.py` to replay
the implications from the compact matrices. Run the same script
with `--rebuild` from the root of the
[pinned full-source tree](https://github.com/3spm/pi200-s3/tree/13a79fb)
(with the script itself passed by absolute path) to rebuild
both calculations with Python and a C++17 compiler.
