# The fourth incoming edge at filtration 17

In the project's ordinary unstable Adams calculation write \(U(n,s)\) for the second page in absolute stem \(n\), filtration \(s\). All masks use first bit 1. Under the [ordinary tower and track hypotheses](../../work/differentials/tracks.md) and [finite-source comparisons](../../bockstein_20261214/right_agent/right_source.md),
\[
                  p_{2506}=0.
\]
Consequently [the filtration-17 coextension test](../../bockstein_20261214/theory_agent/c17.md) holds without its additional parameter hypothesis. The proof computes one linear combination of third differentials by precomposing a **second obstruction** with \(\sigma\).

## A three-layer calculation

Use the ordinary tower \(Y_j\) and write \(P[a,b]=\mathrm{fib}(Y_b\to Y_{a-1})\), with GEM layer \(L_a=P[a,a]\). Use the primary splitting into minimal columns and scalar identity pairs throughout. The elementary exact-sequence lifting facts in [the hidden composition argument](../../work/differentials/double-eta.md#two-facts-about-finite-portions-of-the-tower) apply to these intervals. All precompositions below are sufficiently suspended, so they commute with connecting maps including the dimension shift from adjunction.

Take \(x\) of mask 1 at \(U(195,14)\). Choose a lift through stage 15 in \(P[14,15]\), which exists for a primary cycle. Its obstruction
\[
             z\in\pi_{194}P[16,18]
\]
has leading minimal symbol \(d_2x=45\). Choose this leading vector in the split minimal coordinates, removing incoming identity-pair components by a boundary in the preceding layer. Equivalently one can adjust the original lift in layer 15. This leaves the minimal class of its \(\sigma\)-product unchanged, since the Hopf map has zero effect on the homotopy of a GEM.

The \(\sigma\)-columns from \(U(195,14)\) are \([3,2,20,0]\), obtained by reading the coefficient dual to \(\xi_1^8\). Thus precomposition with \(\sigma:S^{202}\to S^{195}\) gives a class with symbol 3 in filtration 15. Its obstruction through stage 18 is \(z\sigma\), with the desuspension \(S^{201}\to S^{194}\). On \(U(194,16)\) the primary \(\sigma\)-columns are \([0,4,0,0,0,0]\), zero individually on the four summands of 45. Hence \(z\sigma\) is represented at stage 18. Exactness gives a lift through stage 17 whose third obstruction is that representative. Concretely, the projection of \(z\sigma\) to \(P[16,17]\) vanishes. Changing the lift through 17 adds a connecting image from \(P[16,17]\), which on the minimal output is an incoming \(d_2\) from \(U(202,16)\). The witnesses below show that every such boundary is zero on bits 2 and 128. This argument can start at stage 15 on the product side by taking the lift off \(Y_{14}\), on which \(x\sigma\) is null. The connecting map to \(P[16,18]\) is unchanged by that restriction of the starting point.

Test \(U(201,18)\) by the functional
\[
 \ell(v)=\operatorname{bit}_2(v)+\operatorname{bit}_{128}(v).
\]
It vanishes on 64 and on every column \([146,12,112,96,0]\) of the primary \(\sigma\)-operation from \(U(194,17)\). The second set of vanishings is essential because the lift representing \(z\) has unknown next-layer coefficients.

## Why the secondary calculation has no further correction

Extend the layer-16 input over \(S^{194}\cup_\sigma e^{202}\) using the bottom cell. Its next primary obstruction vanishes, since the cone has just the bottom-to-top \(Sq^8\), and the selected primary columns are zero. A choice of lift to layer 17 can be made to agree on the bottom with \(z\) through that layer, by adding a map to the GEM \(L_{17}\). All bottom adjustments extend over the cone. Their top obstructions in layer 18 change the answer by the primary \(\sigma\)-columns just tested. An adjustment on the top cell contributes only a primary boundary. The top obstruction therefore gives exactly the required functional on \(z\sigma\), by comparing the cone null with the null supplied by the bottom lift through 18.

For each of the four input columns and either of the two output rows **there is no intermediate factor with both primary arrows nonzero**. The verifier checks this on the actual Milnor matrix supports. Here is the implication in the track calculation. Factor the selected first arrow through the sum of the intermediate factors it uses. The second arrow to the selected outputs annihilates that sum, with zero entries on every component. Use these two triangles to compare the supplied null track of the pair with its zero-composite null. On the cone the first arrow into that sum is null, and applying the second arrow to such a null gives the zero-composite null by the path square. Changes contribute only the primary indeterminacy already handled. The comparison is a difference of two pastings with common endpoints and is preserved in the normalized track model. In Milnor coordinates the product of the lifted arrows between these rows and columns is strictly zero, so the section of the product contributes zero. Only \(V\), the two-step correction, remains. Split identity pairs have no intervening path from or to the minimal factors. There is no carry from adding the four columns, since one can do the cone comparison for each separate unit with primary \(\sigma\) zero, then add. Each such input has a lift through 17 by minimality. The sum can be adjusted to the prescribed lift of 45. The calculation of the top obstruction uses this lift through 17, and the whole bottom vector has a lift through 18 given by \(z\).

Thus the four contributions are the sums of the \(\xi_1^8\)-dual coefficients of \(V\) on the two output rows. The [XOR certificate](witnesses.json.gz) gives \(1,0,1,0\) for input masks \(1,4,8,32\), respectively. They sum to zero. This proves
\[
                 \ell\bigl(d_3(3)\bigr)=0,\qquad 3\in U(202,15).
\]

## Direct checks on two more cones

These checks replace all three previously imported third-page equations. Write \(K_k(N)\) for the two-cell complex with top cell in dimension \(N\), attached by the Hopf map of cell separation \(k\), with \(k=1,2,4\) denoting \(2,\eta,\nu\). Write the ordinary second-page coordinates for maps out of this complex as (top, bottom). By the primary differential on the complex, the top space is the quotient by incoming \(h_k\) and the bottom space is the kernel of \(h_k\), where \(h_k\) denotes the column dual to \(\xi_1^k\). Top-cell pinch induces \(j_k\) from the ordinary tower on spheres. Use the filtered right-composition hypothesis, as in [the finite-source comparison](../../bockstein_20261214/right_agent/right_source.md). The coefficients below come from the primary connecting map on the cone of the indicated right factor. All cell dimensions are in the stable range.

On the target with top dimension 201 and filtration 18, use bit 2 of the top coordinate for \(K_2\), and bit 128 for \(K_4\). Both tests descend through the primary quotients since the respective \(h_k\) columns are
\[
 [0,32,0,32,224,32,64],\qquad [8,0,0,16,0,0].
\]
Both tests also kill the entire incoming second differential on these cones. On the top coordinate this follows by ordinary \(d_2\) from \(U(202,16)\). On the bottom the relevant primary kernels are the coordinate kernels of \([4,0,0,0]\) on \(U(200,16)\) and \([5,0,0,1,0,0,0,0,0,0,0]\) on \(U(198,16)\). For each of those kernel basis vectors there is no two-arrow path to the tested output. Apply the same cone calculation as above to the top obstruction to lifting through 18. The \(\xi_1^2\) or \(\xi_1^4\) coefficient of \(V\) is zero on each required pair, by the witnesses. Thus one can test \(d_3\) in both cone targets.

The needed sphere sources \(U(197,14)\), \(U(196,14)\) and \(U(202,15)\) have zero second differentials. For \(K_1(197)\) the inputs with zero top and bottom masks 1 or 2 are also second cycles. Indeed \(h_1\) (the degree-one operation here) on \(U(196,14)\) is zero, so there is no two-arrow path to \(U(196,16)\). The degree-one correction has image contained in 32, the incoming primary line from \(U(196,15)\).

### The bit-2 test on \(K_2\)

Extend \(\nu:S^{200}\to S^{197}\) over \(K_2(202)\), possible since \(\nu\eta=0\). The primary bottom and top functionals are \(\xi_1^4\) and \(\xi_1^6+\xi_2^2\). Applied to mask 6 at \(U(197,14)\) the result is \((3,0)=j_2(3)\). On the third-differential target \(U(196,17)\), the top functional has columns \([0,0,32,32,16,0,0]\). None contains bit 2. Naturality therefore gives \(\operatorname{bit}_2 d_3(3)=0\). Together with the \(\sigma\) test, this gives \(\operatorname{bit}_{128}d_3(3)=0\).

### The bit-128 test on \(K_4\)

In the source \(j_4\) kills 4, 8 and 32 because the incoming \(h_4\) columns are \([4,8,0,0,0,32,0,0]\). Their third differentials have zero bit 128. Use two further maps.

* Extend \(\eta:S^{198}\to S^{197}\) over \(K_4(202)\). The bottom and top functionals are \(\xi_1^2,\xi_2^2\). Inputs 4 and 1 at \(U(197,14)\) give \((2,0)\) and \((0,64)\), respectively.
* Lift \(\eta:S^{198}\to S^{197}\) through the pinch of \(K_1(197)\), using \(2\eta=0\). Extend the resulting lift over \(K_4(202)\). This is possible because \(\pi_5(S/2)=0\) by vanishing of the stable sphere stems 4 and 5. On the bottom input of \(K_1(197)\) the functionals into the bottom and top of \(K_4(202)\) are \(\xi_2,\xi_3\). Thus the bottom inputs 2 and 1 with zero top give \((20,0)\) and \((67,64)\), respectively. On the top input the map uses the preceding \(\eta\)-extension.

The cross functionals follow from the ordered reduced coproducts of the successive attachments. For example \(\overline\Delta\xi_3=\xi_2^2\otimes\xi_1+\xi_1^4\otimes\xi_2\). In degrees 3, 6 and 7 there is no primitive ambiguity. The verifier checks all these coproducts. On the third-differential targets the top columns of the \(\eta\)-extension are \([4,0,32,0,32,32,0]\) and the top columns from the Moore bottom are \([22,0,2,32,0,0]\). None contains bit 128. Adding the last two outputs with common bottom 64 cancels that bottom. Naturality gives the bit-128 vanishing on 2, 20 and 67. The masks \(4,8,32,2,20,67,3\) span the full seven-dimensional source.

## Translation to the coextension test

Thus the whole bit-128 row of \(d_3:U(202,15)\to U(201,18)\) vanishes. This proves \(p_{2506}=0\) in the parameter convention of [the earlier test](../../bockstein_20261214/theory_agent/c17.py), directly from the ordinary calculation and the finite-source comparisons.

For \(V_s=M(200,s)\), \(W_s=M(199,s)\) with a Moore **source**, the test \(P=\operatorname{bit}_{128}C\) on \(W_{17}\) kills \(d_2 V_{15}\) and \(d_3 V_{14}\) by [the existing calculation](../../bockstein_20261214/theory_agent/c17.py). The primary coextension on \(V_{13}\) is zero, so the image of \(d_4 V_{13}\) under \(C\) is an earlier ordinary boundary. Both the second and third ordinary boundaries are now killed by the bit-128 functional. This works also with the tower starting at 13. No actual survival of \(x\) or \(z\) is needed.

For the original ledger in [the filtration-17 argument](../../bockstein_20261214/theory_agent/c17.md), this proves \(a\ge7-I-J\) and \(G\ge G_0+1-I-2O+2J\). In its signed mixed case \(3b\le87-J\), so \(b=29\) forces \(J=0\) and \(O=2\). These statements alone leave the unconditional ceiling \(b\le29\) unchanged.

## Replay

Run `python3 -B batch_20261215/c17/verify.py` from the project root. Compare stdout with [result.json](result.json). The [verifier](verify.py) regenerates the 3,664 distinct secondary equations used in the witnesses directly from the archived primary resolution and Milnor arithmetic, and checks their indicated sums including constants. Its largest equation degree is 15 and all required operations lie in the archived range. It then checks the primary cone calculations, including all reduced coproducts. The only data dependencies are the archived ordinary resolution and its Milnor arithmetic module.

