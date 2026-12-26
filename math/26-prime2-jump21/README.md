# A double from filtration 17 to 21

Use the ordinary and finite-source tower hypotheses of the [grade-17 calculation](../13-prime2-filtration17.md), the signed mixed equation for the James–Hopf comparison $R$, and the actual power identity $eR=2$ with $e$ right multiplication by $\eta$. Write $X_s=U(200,s)$, $Y_s=U(199,s)$ and $Z_s=U(201,s)$. Use the loss and jump variables of the [grade model](../../data/baseline_787/transfer/jumps.py). We obtain
$$
m_{17,21}+(z_{17}-1)+(i_{19}-1)+(i_{20}-1)+i_{21}\ge1.
$$

The first three subtractions remove losses already known. At grade 17 the outgoing third differential costs one rank and kills neither the raw mask 4 nor any of its earlier boundary corrections. In grades 19 and 20 the known incoming lines have masks 4 and 8 respectively. There are no other prepaid ordinary incoming boundaries at 19, 20 or 21. These assertions use the [degree-177](../20-prime2-degree177/) and [comparison](../15-prime2-comparison/) calculations and the ordinary columns in [jump21.py](jump21.py).

It suffices to treat the case with $z_{17}=i_{19}=i_{20}=1$ and $i_{21}=0$. Choose an actual representative $x$ with literal initial symbol $X_{17}[4]$. There is no further outgoing loss on this third cycle. If its class is changed by an incoming boundary, lift the change by a connecting class in the tail starting at 17. Such a change represents zero in the absolute group and restores the literal mask. Its mask is independent of the earlier incoming plane $\langle10,68\rangle$.

## Vanishing through 20

The Moore source with top cell 201 has a class of raw mask 32 at 17 and bottom mask 4. Its second and third columns vanish. Consequently its bottom has a partial representative through 20 with zero relative double there. Subtract this bottom from the restriction of $x$. The difference can be taken to start at 18. As usual one can remove initial first boundaries by a connecting class from a single layer, killed by two.

Every partial representative starting at 18 and extending through 20 has zero double through 20. Indeed its first symbol lies in $\langle1,2,8,16\rangle$ because the second column of 4 is 1. The primary and first hidden doubling columns on these four units vanish, as does primary doubling at 19. This proves the assertion for $x$ and also for every actual half starting at 18.

## Two comparisons with the right Hopf map

The primary $R$ column on 4 vanishes. The next symbol of $Rx$ can be chosen at $Y_{18}$ in
$$
                  32+\langle92\rangle.
$$
The six tests $1,2,12,20,32,68$ have values $0,0,0,0,1,0$ on the hidden column. They annihilate the entire next primary image $\langle92\rangle$ and have that line as their joint kernel. There is no ordinary second boundary on the target. This uses the signed comparison of [the archived argument](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bockstein_20261214/R_secondary.md). There is a single input unit and both its scalar $R$ and primary doubling columns are zero, so neither composite has a degree-one path on the tested entries. Thus the values are obtained by summing the degree-zero hidden entries. The six reductions in [R17_proof.py](R17_proof.py) use 1, 1, 3, 3, 4 and 3 mixed equations, with 9,383 ordinary triangular rows in total.

The $e$ columns on $Y_{18}$ are $0,12,4,8,0,0,4$. In particular 124 has image 8, independent of the only incoming line $\langle4\rangle$ at $X_{19}$. Since $eRx=2x$ vanishes through 20, the symbol of $Rx$ at 18 must be 32.

Consider now the $\eta$ cofiber with top degree 201. The pure bottom 32 at 18 has raw mask 8192. Its second differential is zero. Its third obstruction, with no incoming second indeterminacy, has zero bottom and top bit 8 set. In chart coordinates these two assertions are $p_{9036}=0$ and $p_{9033}=1$ respectively, from the signed cofiber computation below. In fact the full obstruction is the pure top mask 8.

Choose a cofiber lift through 20 with this pure top obstruction. Its bottom restriction extends through 21 because the bottom obstruction is zero. Denote such an extension by $u$. In the interval starting at 18 the class $eu$ is zero through 20 and is represented on 21 by that top symbol. This is the relative connecting map of the cofiber. Changing the extension of the bottom on 21 affects its product only from 22 onward. Also the primary ambiguity of the top pinch at 21 is zero because $eY_{20}=0$.

The difference $Rx-u$ through 21 starts at 19. Its symbol there is a second cycle, hence belongs to $\langle1,2,8,20\rangle$. Its primary $e$ value is 0 or 12 in $X_{20}$. Since $2x$ is zero through 20 and the only incoming line there is 8, the value 12 is impossible. On the resulting kernel $\langle2,8,21\rangle$ all first hidden $e$ values vanish by the second cofiber columns. The next primary adjustment also vanishes since $eY_{20}=0$. Thus $eRx$ retains bit 8 on layer 21. There are no incoming boundaries there, so this is a nonzero actual double.

To check the initial filtration for the jump count, let $v$ be any actual half starting at 18. Its leading symbol is a second cycle and the primary $R$ columns vanish on all such cycles. Thus $Rv$ starts at 19. The same argument just used for $Rx-u$ applies to $Rv$ because $2v$ vanishes through 20. It follows that $2v$ vanishes through 21. The new double therefore contributes to $m_{17,21}$.

## Numerical consequence

Add this row to $m_{12,14}+z_{12}=1$ and $m_{13,15}+z_{13}\ge1$. Their loss terms are disjoint after subtracting the three prepaid ranks above. The three jump terms have different initial and terminal grades and sum to at most $b$. The length bound of 52 already includes the new incoming loss at 24. The sum of the five excess loss terms is therefore at most $52-(a+2b)$. Adding $b$ and using the three jump inequalities gives $a+b\le49$. The excluded pairs are $(50,0),(49,1),(48,2)$.

## Signed cofiber calculation

Use the [compression lemma](../23-prime2-compression/compression.md) on the stabilized tower of maps from the two-cell source $C\eta$. Its relative cells have dimensions 0 and 2, with $Sq^2$ joining them. In the covered stable range the mapping functor preserves the fibers and finite cofibers in this construction. Mapping into an ordinary layer gives a sum of shifts of mod-two Eilenberg–Mac Lane spectra. The primary operation on those summands uses the diagonal Steenrod action. Cancel the isomorphisms in degree zero, using the same order and basis as [the finite-source calculation](../finite_sources.py).

Here is the cancellation on the tower. Write $F_{s+2}\to F_{s+1}\to F_s$ for three successive terms, with layers $G_j=F_j/F_{j+1}$. A scalar pivot gives a block $X\to\Sigma Y$ in the connecting map $G_s\to\Sigma G_{s+1}$ that is an equivalence. Split $G_{s+1}=Y\oplus Y'$ and replace $F_{s+1}$ by the fiber of $F_{s+1}\to Y$. The new layer at $s+1$ is $Y'$. The new layer at $s$ is the fiber of $G_s\to\Sigma Y$, which identifies with the complement of $X$ after using the inverse pivot to clear its row. Its map to the next layer is the corresponding Schur complement. The inclusion of towers induces an isomorphism on the homology of the scalar differential, so it identifies all subsequent pages. Iterating gives the primary minimization in the finite-source chart. The two-cell shift leaves room for the same short stable intervals as in the ordinary calculation.

The [checker](eta.py) constructs this primary matrix from the ordinary resolution in operation degrees through 12, keeping top-cell dimensions 179 through 203 and filtrations 10 through 25. It transports each archived chart column and its boundary space to the reduced basis. In particular raw mask 8192 becomes 512. For this input the target has no second boundaries. Its seven chart coefficients are $p_{9030},\ldots,p_{9036}$, on raw masks $1,2,4,8,16,32,256$.

The [certificate](eta.json.gz) gives signed sums in the format of the compression lemma. For each of the first five coefficients a single four-grade relation at $(199,17)$ of operation degree 3 and two scalar third-chart entries suffice. The sums for the last two coefficients use 38 and 214 rows. All four-grade intervals used have no four-arrow primary path. After adding the rows, evaluate the remaining polynomials in the two secondary placements using 31,700 independent secondary equations and 159 independent equations on their difference. The seven values are $(0,0,0,1,0,0,0)$. This proves the asserted pure top obstruction without choosing values for the free secondary parameters.

From this directory run the following with ARCHIVE pointing to the extracted [archive/pre-simplify](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify) tag.

    python3 -B jump21.py ARCHIVE
    python3 -B R17_proof.py ARCHIVE
    python3 -B eta.py ARCHIVE
    python3 -B ../../data/bounds_current.py
