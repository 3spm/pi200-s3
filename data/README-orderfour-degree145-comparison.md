# A degree-145 alternative for the order-four detector

The candidate count remains **754**. The older full complex-projective
source with bottom degree 153 still reaches page three. This note gives
a different primary source and separates ordinary survival from
survival on that source.

## Ordinary classes

In the pinned tower the two units at (U(145,11)) have zero
(d_2). The incoming terms in degree 146 at filtrations 9 and 8
are zero. The archived Baer comparison sends both degree-145
classes to zero. The sole possible ordinary (d_3) target lies
in (U(144,14)); its image in the stable Moore term (M(140,13))
is raw mask 9, the permanent chart line 4485. Since the target
has nonzero image on page three, naturality forces both ordinary
third differentials to vanish. Both ordinary classes therefore
reach page four under the project's comparison hypotheses.

## Actual projective sources

Pure bottom masks 1 and 3 each give primary apex mask 2 on
(Sigma^{105}(mathbb HP^{23}/mathbb HP^9)) and on
(Sigma^{105}(mathbb CP^{47}/mathbb CP^{19})) with their
standard degree-201 apex. These are statements on page two, not
actual maps into (S^3).

On the 14-cell quaternionic source the entire second-differential
columns of the two candidates coincide, as affine columns in the
width-22 equations. Thus their difference (pure bottom mask 2)
is a second cycle on the full quaternionic source. It is not a
second boundary: there is no incoming degree-198, filtration-9
term. Its apex mask is zero. Checking every compact
filtration-11 vector finds two uniform second cycles (a
two-dimensional space) in this projection; both apex images
are zero. The four apex-2 representatives modulo that space all
retain unresolved coefficients. This is not a nonexistence result
for an apex-2 cycle after further equations.

## Replay

Run these scripts by absolute path from the pinned inputs checkout
(as with the other projective secondary calculations):

1. `orderfour-153-ordinary-d2.py` rebuilds the ordinary secondary
   band; `orderfour-early-Baer-targets.py` checks the comparison.
2. `orderfour-projective-bottom-scan.py` checks the primary
   projective inputs.
3. With `PI200_STENCIL=4`, run
   `orderfour-projective-145-secondary.py 22 197` and then
   `orderfour-projective-all-d2-apex.py 4 40 22`.
   The two small JSON files record the detector columns.
