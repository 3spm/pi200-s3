# The order of the adjacent filtration quotient

Write $A_n=\pi_n(S^3)_{(2)}$, $G=A_{200}$, $Y=A_{199}$,
$g=a+b$ and $L=a+2b$. Use the [ordinary grade model](../../data/baseline_787/transfer/jumps.py),
the comparison and convergence hypotheses of [§51](../51-tail/),
[§62](../62-lambda/) and [§72](../72-incoming19/), and the
[filtered Hopf operations](../04-general-lemmas.md#theorem-w-filtered-adjacent-matching).
For an abelian group $P$ of exponent dividing four write
$\ell P=\log_2|P|$, $b(P)=\dim 2P$. Put
$$
 Y'=F^{20}Y/F^{38}Y,\qquad M=\ell Y'.
$$

We obtain a count of **actual** generators in terms of three
nonnegative integers,
$$
 \boxed{g-23=S+M+D.}                                      \tag{1}
$$
Here $S$ counts the surviving dimensions among the five possible
double targets which are unused by doubles. The integer $D$ measures
how much the raw cycle dimension in the adjacent interval falls
short of its upper bound 51. In particular every pair with $g=23$
requires $F^{20}Y=F^{38}Y$, equality in the entire raw cycle bound,
and a double on every available target. The argument does not
assume that a raw cycle represents a nonzero element.

## Counting the dimensions

Let $U=\sum_s z_s-18$, $B=\sum_s i_s-12$ denote outgoing and incoming
ranks above the compulsory counts of [the current bounds](../../data/bounds_current.py).
The 64 allowed dimensions include the high split involution.
The grade equations give
$$
 L=34-U-B,\qquad S=5-B-b,\qquad g=29-U+S.
$$
Indeed the only additional incoming ranks can use the five possible
double targets of [§73](../73-doubles/). At the target at 30 only the
rank above the compulsory one counts. At every target, additional
incoming rank plus double rank is at most one. Thus $S\ge0$.
A direction unused by doubles can itself be the start of an extension.

For $20\le t\le37$ let $n_t$ be the dimension of the raw final
cycles of $Y_t$, before dividing by any incoming boundary.
By [§49](../49-targets/#grades-20-through-37) the upper bounds
sum to 52. Reduce the bound at 31 from four to three. Indeed
[§60](../60-targets15/#a-rank-shared-by-29-and-31) and
[$\lambda=1$](../62-lambda/) force bit 1 zero on every raw
cycle. The [dimension bound with that bit zero](../60-targets15/#the-possible-targets-from-23)
is three. The resulting bounds are

| Interval | Bounds in order | Sum |
|---|---|---:|
| 20 through 27 | 2, 3, 1, 1, 3, 3, 3, 4 | 20 |
| 28 through 32 | 4, 2, 2, 3, 3 | 14 |
| 33 through 37 | 2, 5, 3, 4, 3 | 17 |

Put $D=51-\sum_{20\le t\le37}n_t$. Every incoming boundary
has a connecting representative lifting over the tail. The difference
between $\sum n_t$ and $M$ therefore counts precisely the sum of the
incoming ranks, each taken modulo earlier images.

The sources in stem 200 from 13 through 35 have
[35 original charges](../49-targets/) and $17+U$ additional
outgoing ranks, since [one charge starts at 12](../57-moore/first.md)
and there is no extra outgoing allowance above 35.
Exactly six of these $52+U$ arrivals precede 20. The
[upper bound of six](../49-targets/#grades-15-through-19)
is attained by the following previously proved counts.

| Targets in stem 199 | Rank from the specified sources | Reason |
|---|---:|---|
| 15 and 16 | 1 | [Second image at 16](../37-orderfour/) |
| 17 | 2 | [Second and third images](../15-prime2-comparison/#two-boundaries-that-preserve-the-tests-at-17) |
| 18 and 19 | 3 | [Saturation through 27](../60-targets15/#saturation-through-grade-27) |

Exactly one further arrival is above 37 by [§51](../51-tail/#consequences).
No other source contributes to the interval from 20 through 37.
The [only direction at 11 fails the second differential](../56-reserve/),
and [both directions at 12 are accounted for](../57-moore/first.md#counting-the-loss)
by an involution and a loss at 17. A source above 35 cannot reach
the interval since the first ordinary scalar differential is zero.
Hence
$$
 51-D-M=(52+U)-6-1=45+U.
$$
This proves (1), or equivalently $M+D=6-U$.

## A joint constraint on order-four summands

With the induced filtrations form the additional groups
$$
 P=F^{19}A_{198}/F^{38}A_{198},\qquad
 H=F^{20}G,\qquad Q=F^{21}A_{201}/F^{39}A_{201}.
$$
Write $h=b(H)$, and $S_{18}$ for the contribution at 18 to $S$.
Then
$$
 \begin{aligned}
 b(P)+h+2b(Y')&\le M,\\
 b(Y')+b(Q)+h+z_{23}&\le 1+S-S_{18}.                 \tag{2}
 \end{aligned}
$$
In particular,
$$
 \boxed{g\ge22+D+S_{18}+z_{23}+b(P)+2h+3b(Y')+b(Q).}   \tag{3}
$$

Use [the filtered splitting](../prime2-dec20/identities/structure.md)
in each stem. An order-four summand in a filtration quotient
corresponds to a summand with both ends in the interval. An ambient
split involution in the interval remains split there. The quotient
can acquire additional involutions by cutting extensions.

For the first inequality apply the first line of
[Theorem W](../04-general-lemmas.md#theorem-w-filtered-adjacent-matching)
at $n=200$ with $\alpha=20,\beta=39$. All nonzero doubles in $H$
end below 38 since $F^{38}G$ is a split involution. The two families
counted by $h,b(P)$ thus require distinct ambient split directions
in $Y$ on the interval $[20,38)$. Their number is bounded above by
$M-2b(Y')$.

For the second inequality use the other line of Theorem W at
$n=199$, $\alpha=20,\beta=38$. This requires $b(Y')+b(Q)$
ambient split directions in $G$ on $[21,38)$. In this interval the
[grade allowances](../73-doubles/#candidate-list) leave exactly
$1-z_{23}$ directions outside the four possible double targets,
by [§70](../70-grade21/) and the [tail count](../51-tail/).
The unused directions in those four targets add $S-S_{18}$.
Exactly $h$ of the resulting directions are starts of order-four
summands since grade 20 is exhausted and the high involution is split.
This leaves $1-z_{23}+S-S_{18}-h$ ambient split directions.
Adding (2) and using (1) proves (3).

## Conditional exclusions

A positive $M$ or $D$ excludes the three pairs with $g=23$.
A single order-four summand in $Y'$ forces $M\ge2$ and hence
$g\ge25$. More generally, applying (1) and $S\ge0$ to the
[49-pair checkpoint](../74-global/pairs.csv) gives the following upper bounds.

| Lower bound on $M+D$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Pairs remaining at most | 49 | 46 | 42 | 37 | 31 | 25 | 19 |

The [common annihilator](../74-global/products.md) gives $r\le2$.
The [simultaneous lift and the two comparisons](../74-global/rank-one.md)
give $r=1$ and hence $M+D\ge2$. The two units of slack already
occur at grade 21, where there is one incoming image against an
upper bound of three on the raw cycle dimension. The count alone
does not tell which of the two units come from surviving classes.

Using [the current refinements](../74-global/late_signatures.csv)
we get the following sharper counts by imposing $M+D=6-U$ directly.

| Lower bound on $M+D$ | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|
| Pairs remaining at most | 40 | 36 | 31 | 25 | 14 |

## Finite tests for the same question

* [Two product images](product-rank.md) give an exact rank sum
  using sources in degrees 184, 185 and 198. The [square](../74-global/square.md)
  and [rank calculation](../74-global/rank-one.md) evaluate both tests.
  The [two coordinate tests](product-rank.md#two-coordinates-of-the-sphere-product)
  force a nonzero second bit on the Moore product at maximal rank.
* [Doubling in a quotient of finite stages](cokernel.md) gives
  restrictions on the maximal rank. It also exhibits two towers
  agreeing on every shorter Moore rank with different doubles
  in the quotient. With $r=1$, [the finite calculation](elementary.md)
  gives $C_{20,27}\cong(\mathbb Z/2)^5$. The [section of this
  quotient](finite20.md) determines the generator count of $A_{20}$.
* [A finite James–Hopf test](finite-hopf.md) uses the sign map
  on the free-group model to obtain a Moore lift before applying
  the connecting map of the sphere bundle.

These arguments use previously proved symbol and product
comparisons. The arithmetic and the example towers can be
checked from the project root after verifying the
[endpoint table](../74-global/signatures.csv).

    python3 -B math/74-outgoing/check.py
    python3 -B math/74-outgoing/cokernel.py
    python3 -B math/74-outgoing/product-rank.py
    python3 -B math/74-outgoing/eta.py
    python3 -B math/74-outgoing/elementary.py
    python3 -B math/74-outgoing/finite20.py
