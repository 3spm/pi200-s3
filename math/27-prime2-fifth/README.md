# Two fifth-page obstructions

Use the hypotheses and notation of [the filtration-24 calculation](../25-prime2-filtration24/README.md). Write $X_s=U(200,s)$ and $Y_s=U(199,s)$. We show that neither $X_{17}[64]$ nor $X_{20}[2]$ can lift through five further grades. The first is a third cycle, independent of the known third loss on $X_{17}[16]$. The resulting bounds are
$$
                       z_{17}\ge2,\qquad z_{20}\ge1.
$$

The proof uses **two** signed relations across six grades. We test possible actual lifts, so the obstruction counts a loss even if the leading class fails to reach page five.

## The six-grade relation

Use the same finite stable replacement, common diagram of ideals and normalized secondary coordinates as in the filtration-24 argument. Extend the placements by one further shift, using an independent copy of the homogeneous system for the difference of that placement of $V$ with the original $V$. The same independence calculation permits the same normalization on this copy.

Retain the order across one and two grades from that proof. Across three grades omit a comparison if the stem drops by at least two. Keep every comparison across four or more grades. This is a partial order because two steps spanning three grades drop by at most one. The construction on ideals works with this additional omission. Indeed, after prescribing the null on the first two groups in the largest ideal missing an input, each further omitted component has zero obstruction. The remaining map goes from a factor of stem $n$ to a suspended layer of stem at most $n-2$ before suspension. Both its group of maps and its group of loops vanish by degree. Thus the null extends. Equivalently these are direct entries with negative operation degree and unique zero coordinate. All two-grade and three-grade direct comparisons used below are unchanged.

Across five grades with no chain of length three, compress all intermediate cells into one antichain as before. Denote the resulting pair operation by $T$, with the input in its original placement. Its degree is $n_y-n_x+1$ between endpoints $x,y$. Across **six** grades with no chain of length four, use the grouping into two intermediate antichains of the preceding proof, with the first and last intervening grades at the first and last intermediate levels. A shift index $p$ places an original grade $s$ at level $s-p$. Write $V^{(p)},W^{(p)},Z^{(p)}$ for the entries across two, three and four grades, with that shift at the input. On direct intervals they agree with $V,W,Z$.

The signed four-level pasting identity now reads
$$
             \delta T+T\delta+Z^{(1)}V+W^{(2)}W+V^{(3)}Z
             =\Theta_6.                                                     \tag{1}
$$
Indeed in a two-step term through a cell $r$ grades after the input, one factor is direct. If the first factor is direct, the pair from the intermediate cell starts $r-1$ levels early. If the second is direct, that shift leaves its operation unchanged and the pair to the intermediate cell starts unshifted. The terms on the right are the same signed left corrections as before, over three-step chains with step sizes permutations of $(1,1,4),(1,2,3)$ or $(2,2,2)$. Every step in such a chain is direct. Group the lifted products by last arrow before applying the section.

The two instances of (1) are
$$
\begin{array}{c|c|c}
\text{input cell }(n,s,i)&\text{output cell}&\text{tested component}\\ \hline
(199,16,6)&(199,22,3)&Sq^2\\
(200,20,1)&(199,26,5)&Sq^1 .
\end{array}
$$
Cell indices are zero-based. No normalization is needed on $W,Z,T$ or their shifts. In (1) the verifier can even give independent formal variables to shifted nondirect $W$ and $Z$ entries. All such variables cancel. The homogeneous secondary system gives equality between the placements of $V$ at the required positions.

## Testing a lift

Suppose the indicated input at grade $s$ lifts through grade $s+5$. Use coordinates $u,v$ in the two following stem-200 layers, and let $u_k,v_k$ denote coefficients of mask $k$ in the respective layers. We explain why the same coordinates work in the successive output tests.

At the first test use the input support and all cells of $X_{s+1}$. They form an antichain in the two cases below. At later tests include all cells of $X_{s+2}$ as well, first deleting any $u$ coordinates already proved zero as specified below. The enlarged set again forms an antichain. Project to the relative diagram over this antichain to obtain its coordinates. More explicitly, null the projection to the complement of its upward closure, starting at grade $s$. In the initial grade the removed coordinates are zero by the prescribed symbol. At $s+1$ all stem-200 factors are included, so the null can be extended, since the other layer factors have zero $\pi_{200}$. In the resulting relative object the indicated antichain projects to a product of its factors. If a coordinate $u_k$ is zero, the projection may also be nulled there. This is a further removal of a minimal cell. The other coordinates are unchanged, by projection of that product. Now include the next layer. Again every stem-200 factor of that layer is retained, so one can extend the same relative choice, obtaining $v$.

For each tested output $y$ project first to its downward closure. The chosen relative null restricts under this projection. Extend it to the complement of the upward closure of the selected inputs below $y$. Any further removed layers have zero $\pi_{200}$ there. Indeed there is no primary scalar from stem 200 to 199, and in the last test all two-grade entries into $y$ from $X_{s+3}$ vanish. These extensions follow layer by layer from the fiber sequences for projections of ideals. Thus in the interval for $y$ the selected inputs have exactly their previously chosen coordinates, omitting those with no comparison to $y$.

Each selected input-to-output interval has no chain of length three. Consequently all intermediate cells together form an antichain. The only middle stems which could have operations on both sides are 199 and 200. The verifier checks that among these, the only possible intermediate cell in the six tests is $(199,20,1)$ in the last test at $s=17$. Its scalar first entry vanishes. Thus there are no section or carry contributions. For that intermediate stem the first null on the sphere is unique since $\pi_{200}(\Sigma^{199}H)=0$, with $H=H\mathbb F_2$. All tested scalar pair entries from $u,v$ agree with their unshifted versions since these intervals have no intermediate cells. The obstruction on $y$ is therefore the sum of the scalar pair operations on the indicated inputs. Since the lift exists it must vanish.

## The obstruction tables

For $X_{17}[64]$ the three evaluations in sequence are
$$
\begin{array}{c|c|l}
\text{target}&\text{test}&\text{obstruction}\\ \hline
Y_{20}&1&u_4\\
Y_{21}&16&u_2\\
Y_{22}&8&1.
\end{array}
$$
In the second row omit $u_4$ by the first row. In the third omit $u_4,u_2$ by both preceding rows. The final value proves the contradiction. In particular the first instance of (1) gives $[8]T_0 X_{17}[64]=1$ after lower substitutions. Here the subscript $0$ denotes scalar entries.

For $X_{20}[2]$ there are no omissions. Set $c=u_2+u_{16}$ and define
$$
 \alpha=[1]W_0 X_{20}[2],\qquad
 \beta=[4]Z_0 X_{20}[2],\qquad
 \gamma=[8]T_0 X_{20}[2].
$$
Let $q$ be the $Sq^1$ component of $W$ from $(199,23,0)$ to $(199,26,5)$. The table is
$$
\begin{array}{c|c|l}
Y_{23}&1&\alpha+c\\
Y_{24}&4&\beta+c+v_2\\
Y_{25}&8&\gamma+q c+v_2 .
\end{array}
$$
The second instance of (1) together with the lower equations gives
$$
                    \gamma+\beta+(1+q)\alpha=1.                           \tag{2}
$$
Thus adding the last two evaluations and $1+q$ times the first gives one. This proves the contradiction with no specialization of $q$ or the lift.

## Signed verification

In this directory run `python3 -B six.py ARCHIVE` with the extracted [archive/pre-simplify](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify) directory as the argument. The program imports arithmetic and interval helpers from the filtration-24 calculation. The only previously proved scalar relation inserted into the lower system is $p_{1042}+p_{1043}=0$ from that argument. The remaining inputs are the chart, the primary resolution, signed Milnor arithmetic and the row selections in [rows.json.gz](rows.json.gz).

The four secondary lists use the same normalization and row conventions as in the preceding calculation. The list *q.w* gives ordinary four-grade signed and spherical rows. The eleven lists under *five* use the preceding five-grade relation. They account in order for the $Z_0$ entry on $X_{17}[64]$, those on the three remaining $u$ coordinates from $X_{18}$, the combination (2) involving $X_{20}[2]$, and the six coefficients on $X_{21}$. All other claims in the tables use the two displayed six-grade rows or lower equations. The checker keeps the earlier-boundary variables, eliminates the linear $W$ entries and tests the remaining Boolean identities. It checks the chain conditions before taking products.

## Counting the two losses

The [grade model](../../data/baseline_787/transfer/jumps.py) counts additional outgoing ranks in $z_s$. A symbol failing to lift through five further grades costs one rank in the space of final cycles. An incoming boundary cannot account for this failure, since it has a representative given by a connecting class which lifts along the remaining tower.

At 17 the earlier loss on mask 16 has nonzero third image 4 modulo the line of 1 by the [degree-177 argument](../20-prime2-degree177/). Mask 64 passes the third test and therefore gives an independent loss. At 20 all four raw directions pass the second test and none was previously charged as an outgoing loss. Mask 2 fails the new test. Thus $z_{17}\ge2$ and $z_{20}\ge1$, without specifying the first page of failure of either lift.

Adding these rows to the [previous system](../../data/duals_jump21.json), the [exact integer certificates](../../data/duals.json) give
$$
 a+b\le48,\qquad a+2b\le50,\qquad a+3b\le68,\qquad 3b-a\le49.
$$
The [integer checker](../../data/bounds_current.py) verifies the 32 exclusions. They are $(49-b,b)$ for $0\le b\le2$, both $(51-2b,b)$ and $(52-2b,b)$ for $3\le b\le16$, and $(17,17)$. This leaves 551 pairs.
