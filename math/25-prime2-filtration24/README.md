# A fourth differential into filtration 24

Use the project hypotheses on the resolution, comparison maps and convergence. In the ordinary chart write $U(n,s)[x]$ for an input mask and $[t]$ on an output for the mod-two dot product with $t$. We prove
$$
               [33] d_4 U(201,20)[2]=1.                                   \tag{1}
$$
The earlier boundaries at the target are spanned by $57$ and $12$. Both pair to zero with $33$. This adds an incoming rank at $U(200,24)$, hence $i_{24}\ge1$.

We use [compression of sparse intervals](../23-prime2-compression/compression.md), including the finite stable tower there, the primary basis $\delta$, and the common diagram of order ideals. Here the order will also use some vanishing entries across **two** grades. This makes it possible to apply the signed pair algebra across five grades.

## Simultaneous choices

Use three placements of original primary arrows. In placement $p=0,1,2$ a cell $x$ of grade $s$ has level $s-p$, with common final alignment by looping. Denote the corresponding secondary operations by $V,V',V''$. In each case the track on a pair of arrows with lifted composite $BA$ is $u(BA)$ plus the operation, using the additive right-linear section $u$ of the signed comparison. Use the same zero coordinates on adjacent zeroes throughout. In particular
$$
 V_{yx}=V'_{yx}=V''_{yx}
$$
when the two endpoints admit no two-arrow primary path. Such an entry is the direct connecting operation between the endpoints.

We will set selected coordinates of $V$ and of the two differences $V'+V,V''+V$ to zero. Here is the precise freedom used. Changing the comparison on adjacent entries by loops $K_{yx}$ changes the pair operation by
$$
                          \delta K+K\delta .                              \tag{2}
$$
Indeed the two changes paste along opposite sides of the composite and act on the loop group by the reduced arrows. A loop on an adjacent entry is any operation of degree $n_y-n_x$. On a zero entry this change amounts to changing the chosen null, before making the order-ideal diagram. Allow all $K$ for $V$, carrying the choices on zero entries to the other placements. Having done this we can still change either shifted placement independently on nonzero adjacent arrows, using (2) with $K$ supported there. This leaves the direct two-grade entries unchanged. The checker verifies that the coordinate functionals of (2) chosen for each normalization are independent on the indicated space of loops. Thus one can attain all the prescribed zeroes in sequence, regardless of the initial tracks. No scalar secondary entry changes.

Refine the order as follows. Keep adjacent comparisons precisely for nonzero $\delta$. Keep a comparison across two grades if there is a two-arrow primary path or the direct entry $V$ is retained. We may omit a direct entry proved zero in the chosen coordinates. Keep all forward comparisons across three or more grades. This gives a partial order by the two-arrow proviso. To see that the same diagram construction works, consider the inductive step adjoining a cell $x$ in the first grade. The later part of the largest ideal missing $x$ now consists of two groups $A,B$ in the next two grades. The group $A$ comprises the adjacent zeroes from $x$, and $B$ comprises the omitted two-grade entries. All the nonzero adjacent predecessors of $B$ are in $A$. Apply the prescribed null of the projection of the attaching map onto $A$. The remaining map into the suspended $B$ layer is entrywise the direct operation just described. Indeed it is the connecting map in the two-endpoint interval, using the fixed zero coordinates on both adjacent steps. Equivalently it is the pair null compared to the null through the removed factors, with zero lifted composite. Thus it is zero. Choose a null once on this product, completing the null on the largest ideal. Projection to smaller ideals and taking pointwise fibers work exactly as in the common diagram construction. If an omitted entry is used as a zero in a larger matrix, use this null for its zero coordinate. All further restrictions use this same diagram.

## Three types of pair entries

Measure a chain by its number of strict comparisons, before multiplying any operations. In an interval with no chain of length three, all intermediate cells form an antichain. Use one level for them, putting the endpoints two levels apart. The pair entry has degree $n_y-n_x+1$. Across two grades it is the appropriate $V$ entry. Across three grades denote it by $W$ or $W'$ according as the first endpoint starts in placement 0 or 1. Across four grades denote it by $Z$ starting in placement 0. Thus $W$ is defined when there is no three-arrow primary path. For $Z$ we must exclude a four-arrow primary path and a chain consisting of two primaries and one direct two-grade step in any order.

If the interval has no chain of length two, its pair entry is the direct connecting operation, by inserting an empty middle level. In particular $H=W'+W$ vanishes there. Use one comparison to the binary lift for each direct entry in each placement. Relative intervals have the restriction property of the common diagram, so these choices suffice simultaneously. We impose no normalization on $W,W'$ or $Z$.

For endpoints across $g=4$ or $5$ grades suppose there is **no chain of length four**. Group the interval into four levels. Among intermediate cells put those having an intermediate successor at the first middle level and those having an intermediate predecessor at the second. These requirements are disjoint. Put the remaining intermediate cells of the first original intervening grade at the first middle level, and those of the last intervening grade at the second. Any other unassigned cells can be put at either level. Both levels are antichains, and each entry between adjacent levels is direct. A pair track restricts to the three-level interval of its endpoints because all cells strictly between them are in the intervening level.

Let $b_{ba}$ denote the binary lift of the direct entry from $a$ to $b$ on a three-step chain $x<w<z<y$. Set
$$
 \Theta_g(y,x)=
 \sum_z\mathcal A\!\left(b_{yz},\,\sum_w b_{zw}b_{wx}\right),\qquad
 \mathcal A(a,q)=a\,u(q)-u(aq).
$$
All these three-step chains use direct entries since a refinement would have length four. The inner sum has zero reduction by the pair null. Group by the last arrow **before** applying $u$, keeping the binary carries. At $g=4$ the step sizes are permutations of $(1,1,2)$. At $g=5$ they are permutations of $(1,1,3)$ or $(1,2,2)$.

The signed pasting identity for this four-level tower gives
$$
\begin{aligned}
 \delta W+W\delta+V'V &=\Theta_4,\\
 \delta W'+W'\delta+V''V' &=\Theta_4,\\
 \delta Z+Z\delta+W'V+V''W &=\Theta_5.                                  \tag{3}
\end{aligned}
$$
The first two rows start in placements 0 and 1. Their sections agree because all three-step chains use direct entries. For the last row, consider an intermediate cell two original grades after $x$. At the first middle level the arrow to it is direct $V$ and the pair from it starts one level early, giving $W'$. At the second middle level the pair to it is $V$ and the arrow from it is direct, hence equal to $W'$. These both give $W'V$. An intermediate cell three grades after $x$ similarly gives $V''W$. The first and last intervening grades give the two terms with $\delta$. If a two-grade comparison is missing, the corresponding direct operation is zero and adjoining that summand to a matrix product gives zero. This proves the formula including the shifts. For the section terms use right-linearity to identify $u(b_3b_2)b_1$ with $u(b_3b_2b_1)$, leaving exactly the stated left correction.

## Two spherical evaluations

The following argument only uses the two pairs of input and output tests
$$
          (n,s,x,t)=(201,20,2,33),\quad (189,18,137,4).
$$
Take the downward closure of the selected outputs and the upward closure of the input support. For every pair of endpoints the checker rules out chains of length three in their four-grade interval. All the intermediate cells in the intersection therefore form one antichain. In each case the following conditions hold.

* Each input summand has zero scalar $d_2$ column. Also $h_0 x=0$, with $h_0$ the $Sq^1$ matrix of $\delta$.
* All scalar $d_2$ columns from $(n,s+1)$ vanish, and the $h_0$ entering $(n-1,s+4)$ vanishes.
* The input represents a fourth-page cycle and the test kills all earlier boundaries. We check these last facts below using (3).

In this situation
$$
                         [t]d_4 x=[t] Z_0 x,                             \tag{4}
$$
where the subscript denotes scalar entries. For the comparison, choose a lift of the input through the three intervening grades. It may be taken relative to the indicated intersection. More explicitly, first project to the downward closure of the outputs. Use the fixed zero nulls at factors of the first intervening grade outside the upward closure. At the second intervening grade the removed factors have only removed adjacent predecessors and the fixed two-grade nulls give the relative lift there. These choices are possible because lifts at each grade differ by arbitrary maps into the layer factors. Changing the first choice changes the third obstruction by the scalar $d_2$ from $(n,s+1)$, which is zero. Changing the second choice has no effect on that obstruction by minimality. Thus we can still extend through the third intervening grade. No cell that far ahead is outside the upward closure. Equivalently the relative lift is taken in the fiber of the projection to the ideal of removed cells. The resulting obstruction on the selected outputs is the one in the three-level interval. Its evaluation is independent of the choices modulo earlier boundaries.

Only middle cells of stem $n$ can contribute on both sides. Indeed a cell in the first intervening grade receives a primary, so its stem is at least $n$. A cell in the second would need a scalar $V$ to receive a nonzero operation into stem $n-1$, excluded on every input summand. A cell in the third maps to the output by a primary and would need the excluded $h_0$ at stem $n-1$. The degree bound on direct operations excludes all other stems. In the first two groups of stem $n$ the successive entries have degrees one and zero. In the first group the right column after inserting $x$ has zero reduction by $h_0 x=0$. Its null can be taken from $u$, and the left correction with a scalar left factor vanishes since $\mathcal A(1,q)=0$. In the second group the scalar left factor is $V_0$ and has zero reduction after applying the test. It contributes zero by right-linearity, pasting its section along the first null as in the spherical evaluation for $d_3$. Thus only the loop term of the pair track survives. This proves (4).

## The finite sums

Run `python3 -B fourth.py ARCHIVE` in this directory, with ARCHIVE pointing to the extracted [archive/pre-simplify](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify) tag. The checker imports the primary and signed arithmetic helpers from the preceding compression proof. The [compressed certificate](rows.json.gz) contains the row selections.

For the two shifted differences and for $V$ the checker uses the secondary equations from that proof. The lists *vs.zero* and *ls.zero* give the coordinates normalized by (2), with 52,841 and 3,592 independent choices respectively. A coordinate $[n,s,d,i,j,k]$ has input $(n,s,i)$, output $(n+d-1,s+2,j)$ and Milnor component $k$ in degree $d$. The lists *vs.sums* and *ls.sums* select signed equations for $V$ and the homogeneous differences. Use the same homogeneous system with separate variables for the two differences. All scalar chart parameters remain symbolic.

For a signed row across $g$ grades, $[n,s,d,i,j,k]$ has output $(n+d-2,s+g,j)$ and tests component $k$ in degree $d$. The list *smw* uses the first equation of (3) and the ordinary third-chart equation from the preceding proof, with the binary carry and independent earlier-boundary variables. The list *smh* uses the sum of the first two equations of (3). The checker eliminates the linear $W,H$ and boundary variables, retaining the remaining polynomial identities as linear equations on Boolean monomials. Substituting consequences separately in each factor before multiplying is valid for every realizing choice.

Write $c=p_{1042}+p_{1043}$. Let $v$ be the sum of the two components of $V$ at $[189,18,1,3,2,0]$ and $[189,18,2,0,2,0]$. The three lists in *five* select sums of the last equation of (3). The checker cancels all $Z$ terms except the stated scalar combination, computes the signed sections and reduces the remaining Boolean polynomials. The identities are
$$
\begin{array}{rl}
 46\text{ rows}: & [33]Z_0 U(201,20)[2]+[4]Z_0 U(189,18)[137]=1+v c,\\
 1\text{ row}: & c=0,\\
 2\text{ rows}: & p_{1130}=0 .
\end{array}
$$
The lower equations also give $p_{2437}=0$ and $p_{1576}=c$. No value of $v$ is needed.

Now $d_3 U(201,20)[2]=p_{2437}[1]=0$, while the second and third incoming spaces at $(200,24)$ together span $57,12$. At the other input the chart gives
$$
           d_3 U(190,15)[48]=137+64p_{1130}=137
$$
with zero second boundaries at the target. Thus $137$ represents zero on page four. At $(188,22)$ all second boundaries vanish and the only possible third boundary is $4p_{1576}=0$. Both tests in (4) are justified, and the second term of the 46-row identity vanishes. This proves (1).

Finally the six raw dimensions at $(200,24)$ have the two earlier incoming losses and one outgoing loss on each of pages two and three. The new incoming fourth rank is independent of all four, leaving at most one dimension. This uses no assumption on subsequent differentials.

## Pair count

Adding $-i_{24}\le -1$ to the [previous system](../../data/duals_jump15.json) gives
$$
a+b\le 50,\qquad a+2b\le 52,\qquad a+3b\le 68,\qquad 3b-a\le 49 .
$$
This excludes 23 pairs. At $b=0,1$ the removed pairs are $(51,0)$ and $(50,1)$. From $b=2$ through $16$ the excluded value is $a=53-2b$. For each of $b=17,18,19$ both $a=69-3b$ and $a=70-3b$ drop out. The [integer checker](../../data/bounds_current.py) verifies the four nonnegative combinations and the exact change from 609 to 586.
