# Eleven simultaneous tests of the two missing ranks

Use the [endpoint theorem](../73-doubles/), the [adjacent count](../74-outgoing/)
and the [projected signatures](../74-global/signatures.csv).
There is a pair of subspaces $P\subseteq Q\subseteq\mathbb F_2^{11}$
defined using maps out of spheres and Moore spaces into finite
tower stages. Put $p=\dim P$ and $q=\dim Q$. Then
$$
 \boxed{a=34-2q+p,\qquad b=q-p.}                                   \tag{1}
$$
All eleven coordinates vanish on the images of the primary
$Sq^1$ operations at the adjacent cut. On the five coordinates
contributing to $Q/P$ the primary $Sq^2$ images vanish too.
In particular the [loss at $Y_{21}$](../74-global/) rules
out surjectivity and $a+b=33$ requires rank one. These are tests
of the same finite map. The numerical ranks have not been determined.
The [high rank](README.md#exact-projection-at-a-fixed-high-rank)
$h$ is the codimension of the projection of $Q$ to
$X_{30},X_{32},X_{34}$ in the three tested coordinates.

## The finite map

Use the minimal ordinary tower $T_{<t}$, with filtration indices
strictly below $t$, and write
$$
 T_{<t+1}\longrightarrow T_{<t}
       \xrightarrow{k_t} B L_t .
$$
Thus $\pi_{201} B L_t=X_t$, $\pi_{200}B L_t=Y_t$ in the notation
of [§73](../73-doubles/). For each row of the next table form a
separate component $k_t\circ-$ using maps to $T_{<t}$.
The tests on its output are binary dot products, in the original
bases. Commas in the test column mean separate outputs.

| Output layer | Source | Tests | Earlier directions removed |
|---|---|---:|---|
| $X_{18}$ | $M$ | 8 | none |
| $X_{21}$ | $M$ | 2 | 8 |
| $X_{30}$ | $M$ | 1 | 4, 16, 32, 64 |
| $X_{32}$ | $M$ | 5 | 13, 8, 64, 256 |
| $X_{34}$ | $M$ | 2 | 1, 12 |
| $Y_{21}$ | $S^{200}$ | 2, 8 | 20 |
| $Y_{28}$ | $S^{200}$ | 6 | 1, 8, 16 |
| $Y_{29}$ | $S^{200}$ | 4 | 8 |
| $Y_{30}$ | $S^{200}$ | 1 | 16 |
| $Y_{32}$ | $S^{200}$ | 2 | 1, 12 |

Here $M=S^{200}\cup_2 e^{201}$. In the five Moore components
take the subgroup of $[M,T_{<t}]$ whose restrictions to the bottom
sphere lie in
$$
    \operatorname{im}(\pi_{200} T_{<37}\to\pi_{200} T_{<t}).
$$
The bottom obstruction vanishes there. The top obstruction thus
has a unique value in $X_t$ since multiplication by two on
$\pi_{201}B L_t$ vanishes. In the five sphere components take the
whole group. Define $Q$ as the image after projecting to the
eleven coordinates, taking the direct sum over the table. Use
the same map restricted to **zero bottom** in the Moore components
for $P$. Equivalently replace the Moore sources by the top pinch
to $S^{201}$ for $P$.

## Why the finite condition suffices

The [finite projection theorem](../51-tail/#consequences)
identifies the image of degree 200 from $T_{<37}$ in $T_{<35}$
with that from $G=\pi_{200}(S^3)_{(2)}$. The same equality holds
after further restriction to each $T_{<t}$ in the table. Thus the
bottom of any allowed Moore component is the restriction of an
actual $x\in G$. A Moore map on this bottom is a choice of null of
$2x$ through $T_{<t}$. Such a choice exists precisely for
$2x\in F^tG$.

For a chosen lift of $x$ through the next layer, the obstruction
on the top cell of $M$ is the layer representative of $2x$ given
by that null. Indeed the obstruction compares the restriction of
the null with twice the chosen lift in the homotopy fibre of $k_t$.
Changing the lift adds twice an element of the layer, hence zero.
Changing the null adds exactly the connecting image from
$\pi_{201}T_{<t}$. Conversely all layer representatives of the
same next-stage double differ by this connecting image. This
also proves that the unrestricted top value for zero bottom is
the full ordinary incoming space before projection. These
statements use exactness at a finite layer and do not require the
whole Moore map to extend to $T_{<37}$.

## Ranks and primary maps

The five representatives in [§73](../73-doubles/#candidate-list)
are respectively $8,18,3,1,6$. The indicated test is one on each
and zero on the previously removed directions. On the surviving
line each Moore row therefore contributes one dimension precisely
in states I and C. Its zero-bottom restriction contributes one
precisely in state I.

At $Y_{21}$ the [raw cycle relation](../55-joint21/#cost-of-three-incoming-directions)
gives $[30]=0$. In this hyperplane the kernel of the two tests is
$\langle1,20\rangle$.
The incoming space contains 20 and its intersection with
$\langle1,2\rangle$ is zero by the [raw cycle test](../49-targets/#grades-20-through-37).
Thus the two tests together have rank $r-1$. At $Y_{28}$ the
kernel is $\langle1,8,16,6\rangle$. The first three occur, and
the last is excluded by the same raw cycle test. The remaining
three rows use the [representatives at 29](../52-middle/#passing-to-the-grade-model),
[at 30](../73-doubles/#finishing-the-comparison) and
[at 32](../52-high/#a-boundary-at-32-forces-one-at-34).
These are all incoming ranks from the allowed sources by the
[adjacent count](../74-outgoing/#counting-the-dimensions).
Writing $B$ for the number of I states, we have
$$
 \begin{aligned}
 U&=r-1+A_{28}+A_{29}+A_{30}+A_{32},\\
 p&=U+B,\qquad q=U+B+b .
 \end{aligned}
$$
The ledger identity $a+2b=34-U-B$ gives (1).

As a separate check, restrict $k_t$ to the preceding single layer.
The top obstruction from a Moore bottom uses $Sq^1$ there, by the
two-cell rule. On the $X$ outputs the only nonzero $Sq^1$ column
among the five matrices is 64 at 30. On the $Y$ outputs the only
one is 8 at 29. For $Sq^2$ from stem 199 the only nonzero columns
on the $X$ outputs are 64 at 30 and 128, 256 at 32. Each of
these projects to zero. In particular one can project the domain
of every Moore row to $T_{<t-1}$ before reading its test, provided
the **image** of the indicated domain is retained. The difference
of two choices over this projection comes from the single layer,
where the primary test vanishes. This does not drop the requirement
that a lift to $T_{<t}$ exists.

## Numerical projection

The [checker](flags.py) reads the primary resolution and verifies (1)
on all 3,128 refinements at the 49-pair checkpoint. The table
gives the current ranges after imposing [rank one](../74-global/rank-one.md).
The two coordinates at $Y_{21}$ both vanish, reducing the target
dimension to nine. The [primary product test](products.md) gives
smaller quotients.

| $q$ | $p$ | Pairs |
|---:|---|---:|
| 1 | 0–1 | 2 |
| 2 | 0–2 | 3 |
| 3 | 0–3 | 4 |
| 4 | 0–4 | 5 |
| 5 | 1–5 | 5 |
| 6 | 1–6 | 6 |
| 7 | 2–7 | 6 |
| 8 | 4–8 | 5 |
| 9 | 6–9 | 4 |

Run `python3 -B math/74-rank/flags.py` at the project root. The
checker verifies the coordinate and rank reductions only.
