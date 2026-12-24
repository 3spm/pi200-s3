# The order-four candidate passes d2 on an entire actual source

The 2-primary candidate count remains 754. This result replaces a
purely formal short source by an actual projective source and checks
its entire second Adams differential, not merely a prefix.

Use $X=\Sigma^{105}(\mathbb{CP}^{47}/\mathbb{CP}^{23})$ and its
standard apex attachment in degree 201 from $\mathbb{CP}^{48}$.
Its source cells have dimensions 153,155,...,199. The pure
filtration-11 bottom cochain with ordinary degree-153 mask 6
is an $E_2$ cocycle and the apex action gives ordinary degree-200
mask 2, the project’s order-four detector.
The secondary elimination at operation width 18 on the full
stunted complex leaves **zero** in all 34 target coordinates for
that cochain; its compact source coordinate is (199,11,11).
Thus this candidate is a $d_2$-cycle on the full space.
This does not decide its third or later differentials, yield a map
to $S^3$, or exclude any pair.

There are analogous primary detectors on the actual spaces
$\Sigma^{105}(\mathbb{RP}^{95}/\mathbb{RP}^{47})$ and
$\Sigma^{105}(\mathbb{HP}^{23}/\mathbb{HP}^{11})$, also with their
standard degree-201 apex. Complexification and quaternionification
of lines are compatible with the stunted subspaces and pull back
the complex and quaternionic generators to the square and
fourth power of the real generator. Separate checks are needed
when using these sources for later pages.

Replay from a checkout containing the pinned ordinary charts:
1. Run orderfour-projective-even-sources.py (uses the same primary
   tester as the four-cell linear search).
2. With PI200_STENCIL=2 run orderfour-rp48-source-secondary.py 18 199.
   The C++ solver compiles against the repository's secondary
   arithmetic and eliminates only constraints from the chosen
   width. It emits the complete projected column as compact JSON.

The same compact complex has dimension zero in the incoming degree-200
filtration-9 term. The filtration-11 class therefore is not a second
boundary: it is nonzero on page 3. Replay this check with
orderfour-cp24-secondary-nonboundary.py after step 2.
The compact zero column is in orderfour-rp48-z2-199-w18.json.
