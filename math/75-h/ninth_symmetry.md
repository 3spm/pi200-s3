# A symmetry in the stable ninth test

In the window of [the two span-four entries](ninth_four.md), use
the [common choice of placements](../../A_28.md#a28translation).
The retained Boolean equations together with the three prescribed
bits and the permanent-cycle condition admit an involution that
adds one to the proposed ninth coefficient. Consequently a calculation
using only those equations cannot determine this differential.

The statement concerns the Boolean system. It gives no construction
of a tower with either prescribed value. All occurrences of a pair use the same
unshifted operation, including after suspension.

Use the three bits \(q_W=\alpha=\rho=1\) proved in the
[Moore and product calculation](ninth_four.md). On the free
coordinates complement the following nine labels. For each
source and target the last column lists zero-based Milnor indices
of the operation in the signed solve.

| Source | Target | Indices |
|---|---|---|
| \(S(194,24)[1]\) | \(S(200,28)[1]\) | 0 |
| \(S(191,23)[1]\) | \(S(195,28)[1]\) | 1 |
| \(S(194,24)[1]\) | \(S(200,29)[1]\) | 0, 1 |
| \(S(194,24)[1]\) | \(S(194,30)[4]\) | 0 |
| \(S(194,24)[1]\) | \(S(194,30)[32]\) | 0 |
| \(S(190,22)[8]\) | \(S(195,28)[1]\) | 1 |
| \(S(196,25)[2]\) | \(S(195,33)[16]\) | 0 |
| \(S(197,27)[8]\) | \(S(196,35)[4]\) | 0 |

Write \(D_i\) for the change in the value of label \(i\).
Use zero on the other free coordinates. Compute changes in increasing
label order. A pivot fixes the change in its last coordinate as
the sum of changes on the rest of that row. A defined abbreviation
has the sum of the changes on its defining terms. For a product use
the exact Boolean polynomial
\[
        D_{\prod x_j}=\prod_j (x_j+D_j)+\prod_j x_j.
\]
When both a pivot and a definition apply, the
[checker](ninth_symmetry.hpp) verifies that both prescriptions
agree. The polynomial check uses a distinct indeterminate for
each original factor apart from the fixed bits. In particular
it certifies the identities on every solution. Every label is
determined by its free coordinates, so this map squares to the
identity.

Exactly 38 labels change. The three fixed bits and the permanent
test \(\ell(Z)\) are unchanged. The corrected test equations
on the other inputs follow from the signed relations and the
fixed bits as before. The entries \(q_U,\mu\) each change by
one and \(q_C,\lambda\) are unchanged. Thus the two formulas
for the coefficient are preserved and their common value is
complemented.

At the repository root run

    python3 -B math/75-h/ninth_symmetry.py

The checker repeats the signed assertions of the earlier test in
the unshifted calculation. It uses the same generator labels,
basis changes, widths and grade cutoffs.
