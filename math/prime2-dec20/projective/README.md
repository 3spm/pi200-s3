# Reducing the third differential in degree 198 to one coordinate

Under the project's principal mod-two tower and finite-source comparison hypotheses, write U(n,s) for the ordinary second page in absolute degree n and filtration s, with masks in decimal. Write T_j for the stages through j and P[i,j] for the relative layers i through j. A second-page symbol is an initial cocycle modulo primary boundaries. The existence of such a symbol alone does not imply an actual homotopy class.

**Result.** Let r be the coefficient in the second column of the primary R on U(198,13), so that the three columns are 0, 2r, 2. For the symbol v = 2 + 4r one has

    Rv = 0,    d₂v = 0,    d₃v ∈ span{64} ⊂ U(197,16).

The [separate Moore comparison](../powerlift/README.md) gives r = 0 under its stated hypotheses. The argument below works for either value of r. The addition of masks is exclusive or. There is no earlier incoming source at v. The last coordinate and the later outgoing differentials remain open. If any element of this filtration with bit 2 survives, its order must be four by [the order argument](p2178.md). In particular the order-two hypothesis in [the Hopf product calculation](Hopf198.md) cannot be used to assert b ≥ 1. The two protected symbols from that calculation would still follow from survival. They give additional length in degree 200.

## Lifting only through the required layers

Use V and the right map F of [the projective construction](Projective.md). The eight cells have degrees 190 through 197. In the projective indexing they are −1 through 6. A filtration-12 cochain supported only in degree 190 on mask 2 is a primary cocycle. Take its representative B through layer 13. Its product BF starts at filtration 13 and has symbol 2. A cohomologically zero right map acts with a one-layer shift on tower intervals. This is the finite-source product comparison used throughout the project, including naturality on the connecting maps. For the underlying composition rule see [Baer, Proposition 2.2](https://arxiv.org/pdf/2609.23984#page=4).

Take the obstruction O to lifting B from 13 through 16. It is a map from the desuspension of V into P[14,16]. Its first symbol, in the second page of this source at 14, lies in the span of the following three pure cell terms. The second column is a mask in the ordinary group at the degree in the first column.

| Source cell after desuspension | Mask |
|---:|---:|
| 196 | 4 |
| 194 | 2 |
| 191 | 16 |

This is the projective calculation in [grid.py](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/proofs/projective/grid.py). In the raw complex the primary differential on the cochain of mask 4 in cell 190 of V at filtration 13 is exactly the sum of mask 16 at 191 and mask 8 at 195. Thus the third entry can be replaced by (195,8). All three terms are now supported in the top three cells.

The quotient by the preceding cells of the desuspended source is Q = S¹⁹⁴ ∨ P₁₉₅, with Pₘ the Moore space with bottom m. Indeed the quotient of V by the lower cells is the suspended stunted projective space on cells 4,5,6. The attaching degree of 5 is zero. The projection of the attaching map of 6 to 4 is zero since Sq² on degree 4 vanishes and the stable first stem is detected by that operation. The degree onto 5 is two. All these maps are in the stable range.

The projections of the desuspension of F to Q are a multiple of ν and a Moore coextension of η. To verify the latter, collapse the cells through index 3 in the construction of F. The next cell, index 7, splits off the quotient because its attaching map factors through the original bottom. The correction through the auxiliary two-cell pair and cell 7 has projection twice a map out of that sphere. It cannot change the primary cone coefficient. The ordinary cell-8 attaching map has Sq² from cell 6 since binomial(6,2) is odd. This persists after projecting off the split 7-cell by the map of cones. Equivalently the composite to the top sphere has nonzero mod-two Hopf invariant and hence is η.

Each of our three leading terms lifts on this quotient through 16 with zero composite along the desuspension of F, as follows.

* For (194,2) the primary ν product and the second differential on the indicated bottom of the ν cone are zero. Choose the extension through 16 on that cone. Its restriction kills every multiple of ν.
* For (195,8) and (196,4), the cone of the Moore coextension has cells separated by 1 and 2. Sq¹ runs from bottom to middle, Sq² from middle to top. No other positive square is possible since Sq³ = Sq¹ Sq². In this cone both pure cochains are primary cycles, and their second differentials vanish. Restrict lifts through 16 back to the Moore space. These kill the actual coextension. This step only requires the same finite-source second-differential comparison for the specified cohomology module.

One can take these cone lifts into the relative interval P[14,16], since vanishing of the second differential means that the primary representative can be adjusted at 15 to meet the obstruction at 16. No permanence assertion is used. Subtract the resulting linear combination of quotient lifts from O. If necessary change B by a layer-13 cochain to remove the primary boundary above. This does not change its initial class or the symbol of BF. The remaining obstruction starts at 15. Call its initial cocycle w. The subtracted quotient lifts are zero on the bottom Moore pair.

Restrict to that bottom pair. The obstruction there is the third differential of a second cycle on the Moore space with top 191. By [the coextension test](coextension.md) its top coordinate 2 in degree 190 is zero, independently of the representative. The primary and second boundary ambiguities are killed by the same test.

Finally precompose the obstruction with the desuspension of F. The subtracted terms vanish through 16 by construction. The remainder begins at 16 with the primary product of w. In the ordinary resolution the entire row for bit 2 of U(197,16) within these eight cells has a single coefficient, from U(190,15) bit 2. It is Milnor mask 5 in operation degree 8. Its Sq⁸ coefficient is one, and decomposables vanish on this cell because all the shorter positive squares on projective index 0 vanish. Thus the resulting bit 2 is zero. This computes the third differential of the original symbol 2 because its shifted representative is through 14, its second differential is zero and no second boundary enters U(197,16). In particular there was no need to assume that B lifts across its own second differential.

## Eliminating the other two coordinates

The supplied ordinary third-page equations give

    d₃(2) = 49p + 18q + 20u + 64v′,    d₃(4) = 20t
    d₃(U(197,13)[2]) = 4t.

The bit-2 test gives q = 0. The R columns on U(197,16) are 34, 0, 4, 0, 0, 32, 0. The target U(196,16) has zero incoming second boundary. Therefore naturality applied to 2 gives 2p + 4u = 4rt. Hence p = 0 and u = rt. This proves the stated formula for 2 + 4r.

## Reproduction

The top-level full replay runs the following checks. The grid computation rebuilds both restricted resolutions from the original sphere rows. In each degree it evaluates admissible words on the cells, contracts the Milnor coproduct, cancels unit pairs and checks the squared differential before solving the secondary equations. The solver uses the same truncated pair-algebra comparison as the original project. The result is a restriction on every solution, allowing free coefficients in the three specified positions. The other scripts check the raw primary entries, ordinary chart, Moore coextension, left comparison, and degree-198 order argument.

    python3 -B proofs/projective/grid.py source
    python3 -B proofs/projective/projective.py source
    python3 -B proofs/projective/coextension.py source
    python3 -B proofs/projective/combined.py source
    python3 -B proofs/projective/p2178.py source

The order result uses the additional one-step Moore-parameter comparison in the Hopf product note. This assumption is unnecessary for the four-to-one reduction of the third differential. The [possible half](half.md) is a separate identity and does not supply an order-four factor in degree 200.
