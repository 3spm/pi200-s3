# Projective extension test for an order-four factor

**Verified pair count: 754, unchanged.** An actual extension in the
[projective criterion](../math/prime2-dec20/degrees/rp31.md) would give
an order-four factor, excluding every candidate with b=0. This
checkpoint tests whether the finite second-differential comparisons
already guarantee such an extension through the next tower stage.

The map RP31 → CP15 sends a real line to its complex span. On mod-two
cohomology it sends the degree-two class to the square of the
degree-one class. We computed its pullbacks in filtrations 11 and
13 by reducing the primary Cartan complexes. Evaluating the real
criterion on a pulled-back class agrees with the complex criterion.

We imposed commutation of both projected affine d2 tables with
these pullbacks. We additionally set all labeled real output
coordinates through cell index 15 and all complex output coordinates
through index 14 to zero. The combined 402 equations have rank 200
in 353 parameters. Compatible assignments give opposite outcomes:

- The zero assignment kills both matrices.
- A sparse assignment makes the same cell-16 coordinate, raw mask 4
  at absolute degree 184, obstruct **both** sufficient leading
  coefficients. This happens even if the other source coordinates
  can change with the assignment.

Run **python3 -B data/replay-projective-complexification.py** to
verify both witnesses from the included tables. The assignments
are solutions of finite equations only. They establish neither
an actual obstruction nor an actual lift. The two projective
routes require another geometric or secondary comparison.
