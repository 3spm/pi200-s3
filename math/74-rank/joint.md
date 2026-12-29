# Seven Moore tests at three cutoffs

Use the [global count](../74-global/), the [full-tail notation](shared.md),
the [accelerated comparison](../74-theory/finite.md) and all the
ordinary signed and finite-source hypotheses of [§73](../73-doubles/).
In $G_s$ the last layer is $s-1$. Put $B_s=2G_s$ and
$L_s=\operatorname{im}(G\to G_s)$. Write $\pi$ for precomposition
by the pinch of $S^{199}\cup_2 e^{200}$ to $S^{200}$. The kernel
of $\pi$ in $G_s$ is exactly $B_s$.

Let $t_j$ be the binary rank of the pinches of the indicated
classes **together** in the ordinary stage through $j$.

| $j$ | Classes in $G_{j+1}$ before pinch |
|---|---|
| 27 | Terminal symbols $X_{27}[2],X_{27}[16],X_{27}[64]$ |
| 31 | Terminal symbol $X_{31}[5]$ and the image of an actual lift of $X_{30}[3]$ |
| 35 | Terminal symbol $X_{35}[21]$ and a lift through 37 of $X_{34}[6]$ |

The [late comparison](../74-theory/cuts.md) gives $t_{35}=S_{32}+S_{34}$.
We obtain
$$
 \boxed{\begin{aligned}
 g-24={}&t_{27}+t_{31}+t_{35}\\
        &+(2-r)+(1-A_{29})+(1-A_{30})\\
        &+\Delta_0+\Delta_1+\Delta_2 ,
 \end{aligned}}                                                \tag{1}
$$
with $g=a+b$ and all terms nonnegative. The [rank calculation](../74-global/rank-one.md) gives $r=1$. In particular **any one
nonzero pinch gives $a+b\ge26$**. Also $0\le t_{27}\le1$ and
$t_{27}=0$ implies $A_{28}=1$. The equality $g=25$ would force
all seven classes to be doubles at their respective cutoffs.
This includes classes that cannot lift to the actual group.

There is also a bound in the other direction. For
$\tau=t_{27}+t_{31}+t_{35}$,
$$
  \boxed{25+\tau \le g \le 28+\tau,\qquad
         \tau-2 \le h \le \tau.}                            \tag{1a}
$$
In particular $g=33$ needs five independent pinch images
in the direct sum of the three tests. A zero total rank would
give $g\le28$ and $h=0$.

## Finite doubles through 27

We need a bound on the early projection of the doubles of $G_{28}$,
even when their halves do not lift through 28. In the notation
$(d,k,j,p,q)$ of the [global count](../74-global/) the bound is
$$
             \dim\operatorname{im}(B_{28}\to G_{24})
                            \le (1-d)+(1-k).                    \tag{2}
$$
The kernel of this projection is contained in the span of
the three terminal classes in the first row.

Here are the endpoint details that let us reuse the earlier
exclusions. In inclusive notation put
$I_i(n)=\operatorname{im}(A_{i+1}(n)\to A_i(n))$, where
$A_i(n)$ denotes the degree $n$ group through $i$. The
[invariance of doubles](../74-theory/finite.md#what-passes-through-the-ordinary-comparisons)
identifies the operation
$$
      I_i(n)\longrightarrow I_{i+1}(n),\qquad
                  x\longmapsto 2\widetilde x
$$
under the comparison. Indeed the lift through $i+1$ is unique
up to the last elementary layer and its double lifts through
$i+2$. Right composition by $\eta$ similarly gives
$e:I_i(n)\to I_{i+1}(n+1)$, since it vanishes on single layers.
On the image groups use $R$ transported back by the comparison
$c$ in [the finite power proof](../74-theory/power.md).
By [the correction calculation](correction.md), both $eR$ and
$Re$ give the displayed double. For the second equality use
naturality under precomposition by the suspended $\eta$.
Also $R$ kills doubles by the [finite sign argument](../74-outgoing/finite-hopf.md).
Only these image groups and the primary comparison are needed
below.

We spell out the ranges in the application of the existing tests
to $2x$ for $x\in G_{28}$.

* The [first loss](../57-moore/first.md) is already detected through
  17. Thus one can subtract the actual involutions at 12 and 13
  in [the half normalization](../prime2-dec20/jump15.md). The
  primary double on $X_{13}$ is zero. The same Moore coefficient
  at 15 uses the half only through 16, and its vanishing follows
  from the [test through 18](../45-no15/).
* In the [two tests at 16](../prime2-dec20/no16.md) the Moore
  restriction is at the cutoff itself. For the other test use
  $R(ex)=2x$ on image groups. The leading and trailing symbols
  used there require the product through 17. The comparison with
  the partial $\sigma$ product uses naturality on image groups
  and the given primary columns. At 17 use $R(2x)=0$ and
  [the coextension test](../45-no15/#retaining-two-tests-on-the-coextension).
  Its Moore normalization uses a lift through 16, the next tests
  are through 19, and the final exclusion needs a lift through 22.
* For [the joint restriction at 18 and 19](../44-doubling/sigma12.md#applying-the-three-tests)
  the extension on the cone of $\nu$ is $(Rx)\bar\eta$.
  Take $Rx$ on the image groups through 20. The bottom agrees
  with $2x$ through 20 by $eR$ above, and the initial coordinates
  of the extension use only the primary $R$ comparison.
  The rest of the cited proof uses this extension through 20
  and the raw third cycles, all available here. The
  [projection to the first coordinate](../48-grade18/) is already
  a test through 18. Thus the only possible leading symbols are
  the line on 8 at 18 and the span of $2,4,8$ at 19. The first
  loses $d$ dimensions to incoming boundaries. The latter is
  [entirely incoming](../72-incoming19/).
* The [saturation through 27](../57-moore/survival.md) leaves
  nothing at 20 and at most one dimension at 21 before the
  additional incoming rank $k$. The double itself lifts through
  28, so the [last loss at 22](../44-doubling/through28.md)
  has already occurred. At 23 the [raw test](../54-grade23/)
  only uses the lift through 26 and the prescribed bottom of a
  Moore extension through 22, with the continuing comparison
  through 25. Thus it excludes the remaining direction also
  for these doubles.

This proves (2). At 24 through 26 the
[incoming and outgoing ranks](../44-doubling/#identifying-the-page)
already exhaust the layers for a lift through 28. At 27 there
are four incoming ranks, and the other three symbols are exactly
those of the first row by [§70](../70-grade21/#the-same-coefficient-at-the-incoming-test-at-30).
This proves the kernel assertion. In particular
$$
           \dim\ker(B_{28}\to G_{24})=3-t_{27}.                \tag{3}
$$

## Comparing the three images

Put $E_s=G_s/L_s$. We use the [joint cokernel calculation](shared.md):
$$
 \dim 2E_{28}=2+A_{28},\qquad
 \dim 2E_{32}=A_{32},\qquad
                 2E_{32}\longrightarrow E_{28}\text{ is zero}.
$$
The terminal space at 27 intersects $L_{28}$ trivially because
$F^{24}G=F^{30}G$. Hence (3) gives $t_{27}\ge1-A_{28}$.
In the other direction take the two [compulsory crossings](../60-targets15/#reading-the-signed-rows)
to $Y_{28}$ with symbols 8 and 16, using the sources at 24 and
22 and adjusting by later sources. Both halves start at least
at 22. Their doubles vanish through 23 by the endpoint exclusions
just proved. They are independent by the
[relative doubling test](relative.md#reading-the-two-ranks).
This gives $t_{27}\le1$.

The kernel of $B_{32}\to G_{28}$ is contained in the span of
the two classes in the second row. In fact, by
[the common representative formula](shared.md#a-common-representative-of-the-last-double),
subtracting a multiple of $X_{31}[5]$ makes any double an element
of $L_{32}$ without changing its image in $G_{28}$. The kernel
of $L_{32}\to L_{28}$ has dimension $1-j$ and is generated by
the indicated lift at 30, by [the candidate list](../73-doubles/#candidate-list)
and the [exhaustion at 31](../52-high/#targets-through-grade-36).
The terminal class $X_{31}[5]$ is independent of $L_{32}$ since
it has nonzero obstruction through 34. Consequently
$$
           \dim\ker(B_{32}\to G_{28})=2-j-t_{31}.              \tag{4}
$$
All these dimensions are binary by the
[exponent bound](../74-theory/finite.md).

Define the three nonnegative defects by
$$
\begin{aligned}
 \Delta_0&=2-d-k-\dim\operatorname{im}(B_{28}\to G_{24}),\\
 \Delta_1&=\dim (B_{28}\cap L_{28})/
                         \operatorname{im}(B_{32}\to G_{28}),\\
 \Delta_2&=\dim (B_{32}\cap L_{32})/2L_{32}.
\end{aligned}
$$
The first uses (2), and the second uses the vanishing of
$2E_{32}\to E_{28}$. We have two expressions for each rank,
$$
\begin{aligned}
 \dim B_{28}
   &=3-t_{27}+2-d-k-\Delta_0\\
   &=2+A_{28}+\Delta_1+\dim\operatorname{im}(B_{32}\to G_{28}),\\
 \dim B_{32}
   &=2-j-t_{31}+\dim\operatorname{im}(B_{32}\to G_{28})\\
   &=A_{32}+\Delta_2+c_{18}+c_{21}+c_{30}.
\end{aligned}
$$
The last line uses the endpoints of actual doubles below 32.
Eliminating the two ranks gives
$$
      t_{27}+t_{31}+\Delta_0+\Delta_1+\Delta_2
          =S_{18}+S_{21}+S_{30}+(1-A_{28})+(1-A_{32}).
$$
Adding $t_{35}$ and using the [global identity](../74-global/)
proves (1). The defects can also be measured at finite cutoffs,
since $L_s$ for $s=28,32$ is the image of $G_{37}$. No value
of any of the three joint ranks is assumed in the bound.

## Separating the two tests through 31

We have
$$
  \boxed{(1-A_{30})+(1-A_{32})\le t_{31}\le1+S_{30}.}          \tag{5}
$$
The upper bound follows since a lift from 30 that is hit or is
a double on the associated graded is a double through 31. Indeed
there is no surviving grade 31. If $A_{32}=0$, the formula for
$2E_{32}$ shows that the terminal symbol at 31 cannot be a double.

Suppose $A_{30}=0$. Every double in $G_{32}$ has zero $R$ through
30 by the finite comparison used in (2). The terminal symbol
at 31 vanishes on restriction through 30. In contrast the
[primary comparison](../56-reserve/) on the lift from 30 has
$R$ symbol $Y_{30}[3]$ modulo $16$. This is nonzero in the
absolute stage through 30 since $A_{30}=0$. Hence the lift at 30
remains independent of the terminal symbol **modulo doubles**.
This proves (5) without needing $R$ to be defined on every
element of the last layer of a minimal stage.

Now $t_{35}=S_{32}+S_{34}$ and the upper bounds on $t_{27}$ and
$t_{31}$ give $\tau\le2+h$. The
[prefix calculation](prefix.md) shows $\Delta_2=0$, so a double
through 31 belonging to $L_{32}$ is a double in $L_{32}$. The
rank identity below gives $t_{31}\ge S_{30}$, hence $h\le\tau$.
For the upper bound on $g$, rearrange (1) as
$$
 28+\tau-g=(1-\Delta_0)+(r-1)+(A_{29}+A_{30}-\Delta_1).
$$
The prefix calculation also gives $\Delta_0\le S_{21}$ and
$\Delta_1\le A_{29}+A_{30}-z_{23}$, proving (1a).

## Integer projection

For a compact check let $c=c_{18}+c_{21}$ and let $u,v,w$ be
the excess over $c$ of the three successive ranks
$$
 \dim\operatorname{im}(B_{28}\to G_{24}),\qquad
 \dim (B_{28}\cap L_{28}),\qquad
 \dim\operatorname{im}(B_{32}\to G_{28}).
$$
Then $0\le w\le v\le u\le S_{18}+S_{21}$. Here the middle
space injects on restriction through 23 since $L_{28}$ does.
Since $\Delta_2=0$, equations (3) and (4) give
$$
 t_{27}=1-A_{28}+u-v,\qquad
 t_{31}=1-A_{32}+S_{30}+w .
$$
The prefix bounds impose $u\ge S_{18}$ and
$v-w\le A_{29}+A_{30}$, discarding the refinement by $z_{23}$
which is absent from the input table. Run
`python3 -B math/74-rank/joint.py` to enumerate these parameters
with (5), the bounds on $t_{27}$ and the
[global refinements](../74-global/late_signatures.csv) with $r=1$
and [the second restriction on $A_{29}$](../74-theory/a29.md).
The 1,650 resulting rows project to the following counts of
distinct pairs. These are numerical possibilities in this model.

| $k$ | $\tau=k$ | $\tau\ge k$ | $\tau\le k$ | Range of $h$ at $\tau=k$ |
|---:|---:|---:|---:|---:|
| 0 | 16 | 40 | 16 | 0 |
| 1 | 19 | 35 | 24 | 0–1 |
| 2 | 19 | 29 | 30 | 0–2 |
| 3 | 17 | 22 | 35 | 1–2 |
| 4 | 11 | 13 | 38 | 2–3 |
| 5 | 8 | 8 | 40 | 3 |

Separately $t_{31}=0,1,2$ leaves 23, 30, 27 pairs respectively.
In the first case $h\le1$ and $g\le30$ since $A_{32}=1$
implies $S_{34}=0$ and $t_{31}=0$ forces $S_{30}=0$. In the last case $h\ge1$ by (5).
