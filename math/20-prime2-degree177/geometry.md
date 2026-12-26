# Two attaching maps with a common five-cell target

Work stably at 2. Write $C_\alpha$ for a two-cell cofiber and $M=C_2$. The direction of each arrow is the cohomology direction. An arrow $u\to v$ denotes a nonzero $Sq^{v-u}$ of power-of-two degree. Other squares are determined by Adem. Filtration in this file means stable mod-two Adams filtration.

Use the low classical stems and the Toda brackets of [Isaksen, *Stable stems*, Tables 19 and 34](https://arxiv.org/pdf/1407.8418#page=119), as in [grade 26](../prime2-dec20/grade26.md#2-construction-of-the-finite-spectrum). In particular
$$
\begin{aligned}
\langle\nu,\eta,\nu\rangle&=\{\epsilon+\eta\sigma\},\\
\langle\eta,2,\nu^2\rangle&=\epsilon+\langle\eta\sigma\rangle,\\
\langle 2,\eta,\nu^2\rangle&=\{0\}.
\end{aligned}
$$
For the last line use $\langle 2,\eta,\nu\rangle\nu$, with $\pi_5^S=0$ and indeterminacy $2\pi_8^S+\pi_2^S\nu^2=0$. We use $\nu\sigma=0$, the zero stems 4, 5, 12 and 13 at 2 and the following low-stem data.
$$
\begin{aligned}
\pi_8^S&=\langle\epsilon,\eta\sigma\rangle,&
\pi_9^S&=\langle\nu^3,\eta\epsilon,\mu_9\rangle,\\
\pi_{10}^S&=\langle\eta\mu_9\rangle\cong C_2,&
\pi_{11}^S&=\langle\zeta_{11}\rangle\cong C_8 .
\end{aligned}
$$
Here $\nu^3=\eta^2\sigma+\eta\epsilon$. Both $\nu^3$ and $\eta\epsilon$ are killed by $\eta$, and $\zeta_{11}$ has filtration five, detected by $Ph_2$.

## Common target and the branch with cells 14 and 15

Let $C=C_\eta$ with cells $0,c$ in degrees 0 and 2. Choose $a:S^2\to C$ lifting 2 and $f:S^5\to C$ lifting $\nu$. Adjoin $E$ of degree 3 by $a$, and $L$ of degree 6 by $f$, separately. Put $T=C\cup_f e^6$. Attach $J$ of degree 7 over $(-\nu,2)$ on $(E,L)$. The obstruction vanishes since $a\nu=2f$ by projection and $\pi_5^S=0$. Call this source $K$. Its arrows are
$$
 0\to c,\quad c\to E,\quad c\to L,\quad E\to J,\quad L\to J.
$$
We are free to choose the lift attaching $J$. Choose it so that $K/0$ is $\Sigma^2(M\wedge C_\nu)$, with the indicated cell labels. Indeed, the attaching map in the smash product on the quotient lifts across 0 since $\pi_5^S=0$. The indicated arrows follow by the smash product and the inclusions already constructed.

Take also a disjoint Moore summand $M_{10}=\Sigma^{10}M$ and put $Z=K\vee M_{10}$. Above $Z$ add the cells 14 and 15 with new arrows
$$
 L\to14,\qquad J\to15,\qquad 10\to14,\qquad11\to15,\qquad14\to15.
$$
After collapsing 0, use the smash with $M$ of the attachment over $(\sigma,\nu)$ on $L$ and 10. The first component lifts because $\nu\sigma=0$. This gives the required attaching map from $\Sigma^{13}M$ to $Z/0$. It lifts into $Z$ since the obstruction group $[\Sigma^{13}M,S^1]$ is zero by stems 12 and 13. The upper quotient is $M_{14}=\Sigma^{14}M$.

Independently, $\sigma$ lifts to a map $S^{13}\to T$ over $L$. In fact $f\sigma$ projects to zero on $c$, and $\pi_{12}^S=0$. Its cone has the consecutive arrows of gaps 2, 4, 8.

## The other branch through cell 9

Use the following extra cells and no Moore summand for this construction.
$$
\begin{array}{c|rrrrrr}
\text{cell}&B&D&F&G&N&R\\\hline
\text{degree}&1&3&4&5&6&9
\end{array}
$$
In particular $D$ and $E$ are separate cells, as are $L$ and $N$. The additional arrows through 9 are
$$
 0\to B,\quad B\to D,\quad B\to G,\quad c\to F,\quad D\to F,
 \quad E\to G,\quad F\to N,\quad G\to N,\quad J\to R.
$$

First attach $B$ by 2. Attach $D$ by a lift $b:S^2\to M(0,B)$ of $\eta$. Write $A=M(0,B)\cup_0 C$ for the cells $0,B,c$, with the union along the common bottom sphere. Use the following independent lifts over $A\cup D\cup E$.

* Attach $F$ by a lift of $(\eta,2)$ on $(c,D)$, avoiding $E$. The obstructions cancel because $2b=i\eta^2$ by the Moore identity. Change by the bottom $\nu$ if necessary to make $Sq^4$ on 0 vanish.
* Attach $G$ by a lift of $(\nu,\eta)$ on $(B,E)$, avoiding $D$. The obstruction vanishes in $C$ by $a\eta=i(2\nu)$ there, as in [the earlier construction](../16-prime2-eleven-cells/geometry.md#constructing-the-first-branch-as-a-quotient).

Attach $N$ by a lift of $(\eta,2)$ on $(F,G)$. To check the obstruction in degree 4, collapse 0. The quotient of the lower cells is $C_\eta(B,D)\vee M(c,E)$. In the first summand the two contributions are both the class of $2\nu$ modulo $4\nu$, by $\langle\eta,2,\eta\rangle$. In the second they are both the inclusion of $\eta^2$, by $2_M=i\eta p$. Their sum lifts from $\pi_4^S=0$.

Attach $R$ over $\eta$ on $J$ using just $K$ and $B$. The obstruction first projects to zero after collapsing 0 and $B$. Indeed its projections to $E,L$ vanish by $\nu\eta=2\eta=0$ and $\pi_5^S=0$ removes the possible residue on $c$. Before adding $B$ the residual class is therefore $i k\sigma$ from 0. The coefficient $k$ is even. The obstruction factors through the map $\eta$ into the 6-sphere. Its cone receives a map from the cone of this $\eta$, isomorphic in degree 8 and zero on degree 0, forcing $Sq^8$ on 0 to vanish. If $k$ were odd, naturality from the cone of $k\sigma$ would give the opposite value. The cell $B$ kills every even multiple. Finally $Sq^8 B=0$ by applying $Sq^4 Sq^5=Sq^9+Sq^8 Sq^1+Sq^7 Sq^2$ to 0 in this subcomplex, which has no cells in degrees 4 or 8.

## The obstruction at 13

Keep $A$, $D,E,L$ as the lower subcomplex $A_0$ and call the whole branch through $R$ by the name $U$. The quotient $U/A_0$ is a wedge of the two pieces
$$
 (F,G)\cup_{(\eta,2)}N,\qquad J\cup_\eta R.
$$
On that quotient take a map from $S^{12}$ over $\nu^2$ on $N$ and $\nu$ on $R$. These lifts exist by $\eta\nu=2\nu^2=0$. We can still add maps into the cells $F,G,J$.

Write $z\in\pi_{11} A_0$ for the obstruction to lifting the map into $U$. The following projection calculations are the ordinary triple-bracket definitions, obtained by pushing the lower attachments onto each single cell of $A_0/A$. All signs in the two-element groups are immaterial.

* On $L$ the only possible contribution is in $\pi_5^S=0$.
* On $D$ the contribution through $F,N$ lies in $\langle2,\eta,\nu^2\rangle=0$.
* On $E$ the $J,R$ piece gives $\langle\nu,\eta,\nu\rangle$. The $G,N$ piece gives a member of $\langle\eta,2,\nu^2\rangle$. Their sum is 0 or $\eta\sigma$. Adding $\sigma$ into $G$ toggles this last bit without changing the other two projections.

Thus arrange that $z$ lifts to a class $z_A\in\pi_{11} A$. Its projection onto $c$ belongs to $\ker(\eta:\pi_9^S\to\pi_{10}^S)$, since the attachment of $B$ contributes a multiple of 2 in the exponent-two ten-stem. We may make that projection zero. In detail, change the chosen preimage $z_A$ by the attaching map of $L$ composed with $\nu^2$ to toggle $\nu^3$. Add $\epsilon$ into $F$ to toggle $\eta\epsilon$. This last change to $z$ lifts to $A$ because it projects to $2\epsilon=0$ on $D$. Its lift has $c$-component $\eta\epsilon$ by the construction of $F$ in the subcomplex avoiding $E$. These two toggles span the kernel.

The $B$-component can be removed by changing $z_A$ by the attaching map of $D$ composed with $\mu_9$. This has $B$-component $\eta\mu_9$ and zero $c$-component. What remains comes from the 0-cell. We have therefore obtained an obstruction
$$
                         z=i_0\theta,\qquad \theta\in\pi_{11}^S
$$
with $\theta$ of filtration at least five. We do not assume $\theta=0$.

## Handling the last obstruction without assuming a permanent lift

Factor $\theta$ as
$$
S^{11}\xrightarrow{f_2}C_*\xrightarrow{g_3}S^0
$$
where $f_2$ has filtration at least two and $g_3$ has filtration at least three. Use the Adams tower, splitting the five successive maps that vanish on reduced mod-two homology after the third stage from the bottom. One can use finite skeleta of these connective spectra. For instance use cutoffs $35-j$ at stages $j=1,\ldots,5$ with cellular transitions. The strict increase of cutoff toward the target preserves vanishing on cohomology, and the sphere class lifts to the fifth skeleton. These finite diagrams and their cofibers are in the stable range after suspension by 177.

Adjoin the cone on $g_3$ at cell 0 in $K$, and in $A_0,U,Z$, adding a prime to the names. Since $i_0\theta$ now vanishes, the prescribed quotient map lifts to $S^{12}\to U'$. We can take its projection onto $\Sigma C_*$ to be $\Sigma f_2$ up to sign. Indeed the chosen representative in the quotient has boundary $i_0 g_3 f_2$ up to homotopy. In the enlarged quotient by $A_0$ take it together with the negative of $\Sigma f_2$. Their boundaries cancel, which gives precisely this lift. Attach 13 by the lift.

These extra cells do not affect the two calculations below.

1. A second cycle on $K$ lifts to a second cycle on $K'$. Represent it on three consecutive layers. Pullback to $C_*$ through $g_3$ is null there by the three filtration shifts, so the representative extends over the cone. The original primary symbols are unchanged.
2. The connecting operation from $K'$ to the quotient by $K'$ factors on the primary page through restriction to $K$. In fact, after collapsing $K$ the only attachment onto $\Sigma C_*$ from the other cells is $\Sigma f_2$ from the 13-cell. It has filtration at least two, so its primary connecting operation is zero. Exactness on the primary page gives the factorization. Equivalently there is no Steenrod operation across this attachment. The cohomology extension of $K$ by the auxiliary cells also splits as modules because $g_3$ has filtration at least three. The same reasoning applies to $Z'$.

Here we use the [one-shift argument for a cohomologically trivial map](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/batch_20261215/transfer/PROOF.md). For the assertion about Steenrod operations, the cone extension of a composite of two such maps splits by naturality from the cone of the first map, which compares it to the pullback by the zero cohomology homomorphism. This also shows that the cofibration by $Z'$ is split on graded cohomology.

## The remaining squares and the two quotients

On the original cells only $G\to13$ and $R\to13$ can be new power-of-two squares on this branch. The latter is given by $\nu$. To see the former, apply
$$
 Sq^4 Sq^6=Sq^{10}+Sq^8 Sq^2
$$
to $E$. The left side reaches 13 via $R$ because $Sq^6 E=Sq^2 Sq^4 E=R$. Also $Sq^{10}E=Sq^2 Sq^8 E+Sq^9 Sq^1 E=0$. One may calculate on the quotient by the auxiliary cone and 0, so there is no 11-cell on this branch. Thus $Sq^8 G$ is nonzero.

Join the two branches along $K'$, with the Moore summand confined to the first branch. The quotient by $Z'$ is the wedge of $M_{14}$ and the seven-cell source $V$ on $B,D,F,G,N,R,13$. Its arrows are
$$
 B\to D,\quad B\to G,\quad D\to F,\quad F\to N,\quad
 G\to N,\quad G\to13,\quad R\to13 .
$$
The construction makes these statements about the same common subcomplex on both branches. The choice of lift to $K'$ is therefore shared by the two tests.
