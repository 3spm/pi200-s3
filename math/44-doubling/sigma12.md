# Removing the ambiguity from grade 12

Use the assumptions, notation and grade model of
[the ambiguity at 14](../46-nu/), with the stable finite-source
comparison including the Moore action of $\nu$.
We prove
$$
              \boxed{c_{18}+i_{18}\le2,\qquad c_{19}+i_{19}\le3.}
$$
More precisely the raw representatives of doubles in $X_{18}$ lie
in $\langle1,8\rangle$ and those in $X_{19}$ lie in
$\langle2,4,8\rangle$. Both statements include all incoming boundaries.

The additional comparison concerns a whole product on three layers.
In the notation of [the three tests](nu20.md) it gives
$$
 \nu\big(\pi_{201}[12,14]\big)\ \subseteq \operatorname{im}\big(\pi_{204}[12,20]\to\pi_{204}[12,14]\big).
 \tag{1}
$$
A lift of the first symbol in $D_{13}$ alone would leave a possible
error one layer later. We control that error using a common Moore
source.

## A lift from stem 189 starting at 12

For brevity put $L_s=U(189,s)$ and $N_s=U(188,s)$. We construct
$x\in\pi_{189}[12,18]$ with symbol 2 whose double vanishes through 16
and whose obstruction at $N_{19}$ has bit 16 zero.

Use the four input cells $L_{12}[2]$, $L_{14}[2]$, $L_{15}[4]$ and
$L_{16}[32]$. They form an antichain. The
[signed computation](sigma12.hpp) gives the following direct scalar
columns through 18. Each line lists all the output masks at that
grade, with scalar coefficients in $\mathbb F_2$.
Here $p=p_{1011}+p_{1012}=1$ by the
[degree-73 comparison](../31-prime2-degree73/).

| Target | $L_{12}[2]$ | $L_{14}[2]$ | $L_{15}[4]$ | $L_{16}[32]$ |
|---|---:|---:|---:|---:|
| $N_{17}$ | $220a+144b$ | $144p$ | $220$ | 0 |
| $N_{18}$ | $a+16b+8r$ | $16p+8t$ | $8s$ | $8$ |

All earlier columns vanish. The output cells through 18 in this
upward closure are incomparable and all input-output intervals to
them are direct or empty. Thus the input with coefficients
$$
                           1,\quad b,\quad a,\quad r+bt+as
$$
lifts through 18 in the upward closure by the
[two-layer argument](sigma20.md#a-partial-lift-in-stem-189).
The cell $N_{19}[16]$ does not occur in that closure.

Through 16 the only further stem-189 cells in this closure are
$L_{15}[64]$ and $L_{16}[8]$. The double restricts to zero on the
input antichain, so it comes from the complement of the inputs.
Both remaining directions vanish after passage to $[12,16]$ by
[the comparison of the two upward closures](../46-nu/#two-more-partial-lifts-in-stem-189).
In detail, the second column from $U(190,13)[1]$ gives $L_{15}[64]$
and its connecting representative has only $L_{16}[8]$ available
above it. In the union of the two upward closures on grades 15 and
16, omitting the isolated input $L_{16}[32]$, subtract this
representative when needed. The remaining class is then supported
on $L_{16}[8]$, the second column from $U(190,14)[2]$. Both connecting
classes vanish in $[12,16]$.

Take the Moore space $P_j=S^{j-1}\cup_2 e^j$ with top pinch $p_j$
and the stable lift $\alpha_j:S^{j+14}\to P_j$ of $\sigma^2$.
Choose an extension $m:P_{190}\to[12,16]$ of the restriction of $x$.
Then $m\alpha_{190}$ lifts through 20. Indeed, its
[connecting class](sigma20.md#comparing-the-connecting-classes) is
computed from the obstruction of $x$ in $[19,20]$ and a pinch from
stem 189 in $[17,20]$. As in the
[calculation of the remaining obstruction](../46-nu/#the-remaining-obstruction),
the leading symbol of the former is a raw third cycle missing bit 16,
hence belongs to $\langle2,4,64\rangle$. On that space $h_0=0$ and
the $H_{16}$ image lies on the line 8 at $V_{20}$ killed by
$d_3 D_{17}[2]$. The pinch term vanishes by the
[two $\sigma$ products](sigma20.md#a-pinch-term-killed-by-two-σ-products).
The starting grade of $x$ has changed, but all upper intervals in
the comparison of connecting classes are the same.

## Interchanging ν and the Moore lift

Use the [protected Moore class](../prime2-dec20/protect.md).
It provides a partial lift $f:P_{187}\to[11,14]$ with bottom symbol
1 in $U(186,11)$. Write $z=f\alpha_{187}$. Its symbol in $Z_{12}$ is
2. On the same $f$ take the product $m'=f\nu_M$, where
$\nu_M:P_{190}\to P_{187}$ is the smash of $\nu$ with the Moore
spectrum, with the indicated suspensions. Both products start at
grade 12 since both maps vanish on mod-two cohomology.
The bottom symbol of $m'$ is 2 in $L_{12}$ by the primary $\nu$
column on $U(186,11)[1]$.

Choose $\alpha_{190}$ by suspension from $\alpha_{187}$. The two
orders of smashing with the stable sphere map $\nu$ give
$$
                       m'\alpha_{190}=\pm z\nu .
$$
The equality holds in $[11,14]$ and therefore in $[12,14]$, since
$U(205,11)=0$ so projection on $\pi_{204}$ is injective. The possible
suspension sign does not affect liftability.

Compare $m'$ and the preceding $m$ in $[12,14]$. Their difference on
layer 12 is pure top, since their bottom symbols agree. Every unit
in $U(190,12)$ lifts through 14 by the zero second columns. Subtract
the pinch of such a lift. This subtraction makes no change after
precomposition with $\alpha_{190}$ in $[12,14]$. Indeed that composite
acts by $\sigma^2$, and the two successive primary $\sigma$ columns
are
$$
      U(190,12)\xrightarrow{(0,0,2)} U(197,13)
                      \xrightarrow{(2,0,0)} D_{14}.
$$
The remaining Moore difference starts at 13. Its $\alpha_{190}$
product is supported on $D_{14}$ in the image of the primary $H_{16}$
on $L_{13}$, with columns $24,32,8,32$. All these directions
[lift through 20](../46-nu/). Since $m\alpha_{190}$ lifts through 20,
this proves the desired liftability of $z\nu$ including the grade-14
term.

The other unit at $Z_{12}$ has the
[actual lift with symbol 1](../prime2-dec20/low/), whose $\nu$ product
certainly lifts. After subtracting the required representatives for
these two units, an arbitrary class in $\pi_{201}[12,14]$ starts at
13. Its $\nu$ product starts at 14 with symbol in
$\langle8,16\rangle$ by the
[primary columns at 13](nu20.md#keeping-the-ambiguity-at-14).
These directions also lift through 20. This proves (1).

## Applying the three tests

Take a raw representative of a double starting at $t=18$ or $19$,
including an incoming boundary representing zero. Normalize the half
and take its [extension over the cone of $\nu$](nu20.md#keeping-the-ambiguity-at-14).
By subtracting the pinch of a lift of $D_{14}[32]$ when necessary,
the extension starts at 15. Its bottom agrees with the prescribed
representative in $[12,19]$. Indeed $Z_s=0$ for $s<12$, so the
projection to the absolute tower is injective here.

As before, arrange agreement through 20 by a correction in the last
layer. The bottom null through $t-1$ determines a top class in
$\pi_{204}[12,t-1]$ whose obstruction in $[t,20]$ is the $\nu$
product of the representative up to sign. Through 14 its pinch is
zero. Exactness of the cone places its restriction in the left side
of (1). Subtract the lift from (1) through 20. The resulting top
class starts at 15 with the same obstruction. Therefore when the
product starts at 20 the three
[tests in that layer](nu20.md#three-scalar-coordinates) force bits
1, 4 and 16 to be zero.

At 18 the representative lies in $\langle1,8,16\rangle$, the
[ordinary third kernel](../39-nu/#charging-the-two-tests-together).
The primary $\nu$ product is zero. On these three units the pure
bottom second columns on the $\nu$ cone are respectively $0,0,3$,
with next primary changes in $\langle4,24\rangle$ and no second
boundary at $V_{20}$. Thus bit 1 forces the coefficient of 16 to
vanish. At 19 the primary $\nu$ columns are $4,0,0,0,24$. Bits 4
and 16 rule out both 1 and 16. This proves the two asserted
containments. In both grades there were no prepaid incoming
dimensions, so the raw dimensions are $c_t+i_t$ as claimed.

## Checks

The [signed and primary checks](sigma12.hpp) run in the
[grade-13 replay](../45-no15/replay.py), including its
[grade-14 comparisons](../46-nu/compare.hpp). The vanishing below
$Z_{12}$ and the three hidden $\nu$ columns use
[the archived chart](verify.py).

    python3 -B math/44-doubling/verify.py ARCHIVE

The two grade inequalities are in **add_sigma12** in that script.
