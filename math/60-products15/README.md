# Right products and the grade-15 double

Use the [primary right-product comparison](../../data/README-early-stable-right-products.md)
and the [grade-15 doubling test](../58-grade15/). Write $X_s=U(200,s)$.
The first coordinate of a mask is its bit 1. Under these hypotheses
and the [filtered Moore comparison](../57-moore/), we prove
$$
\boxed{\begin{gathered}
i_{18}=0 \text{ and any actual lift of }
U(185,14)[25+\langle2,4\rangle]\\
\Longrightarrow b>0 .
\end{gathered}}
$$
In fact a weaker condition in degree 184 suffices. This leaves the
incoming rank and the existence of such a lift open.

## Ordinary sphere products

Every primary product
$$
 U(200-w,15-r)\cdot z\longrightarrow X_{15}
$$
has first coordinate zero for the 99 chart entries $z$ in the following
range. We take the entries designated permanent (level 9000) in the
project's stable chart, of stem $w>0$ and filtration $0<r<15$, with
nonempty left term and $200\le 2(200-w)-2$. This gives the same test
for all sums of those products. Hidden products and coextensions
remain possible.

Indeed, the last factor of any monomial can be taken to be any
specified generator in it, by associativity and commutativity of the
stable action on the second page. The ordinary columns of
$h_0,h_1,h_2,h_3,h_5,h_6$ into $X_{15}$ all miss the first coordinate.
After checking every monomial of each chart entry, only 13 entries
require further work. For each of these we check the **entire**
stable second page in its bidegree.

The [checker](verify.py) constructs a minimal free resolution $F$ of
the ground field over the mod-two Steenrod algebra through internal
degree 84 and filtration 7. At each degree it takes all admissible
multiples of existing generators, then adjoins generators for a
complement of their image in the preceding kernel. Multiplication
uses the Adem relations. The number of new generators agrees
bidegree by bidegree with the [Lin dimensions](../../data/resolutions/lin45.ids).

For each left coordinate $x$ in $U(n,s)$, start the comparison by
sending its generator to $1\in F_0$ and the other generators of that
filtration to zero. On each subsequent generator $y$ of bidegree
$(m,g)$ solve $\partial f(y)=f(\partial y)$ in
$F_{g-s}(m+g-n-s)$. It suffices to visit predecessors of the tested
output with $m\ge n$, since primary differentials use only positive
degrees. Here $n\ge123$, so the ordinary blocks used in the lift
contain the full admissible basis. On the first generator at
$(200,15)$ the coefficients of new generators of $F_{15-s}$ are the
pairings with all stable symbols. They all vanish. The same lift for
$h_4$ detects the first coordinate on $U(185,14)[16]$.

The same test for the sources of possible incoming differentials
to $X_{18}$ gives the following spans of ordinary products. Here
the left input ranges over the entire second page. Replace 200 and
15 in the range above by 201 and the displayed grade.

| Source | Chart entries | Entries requiring a full bidegree check | Product span |
| --- | ---: | ---: | --- |
| $U(201,12)$ | 11 | 0 | $0$ |
| $U(201,13)$ | 29 | 2 | $\langle 4,16,32\rangle$ |
| $U(201,14)$ | 56 | 6 | $\langle 4,32,64\rangle$ |

In both nonzero rows the displayed units occur by multiplication
by $\sigma,\nu,\eta$ respectively. The $\sigma$ sources of 4 are
the first units in $U(194,12)$ and $U(194,13)$. Their use does
not exclude an incoming 8 by naturality alone, since
$U(193,17)[1]h_3=X_{18}[8]$.

## A coextension giving the desired coordinate

Let
$$
 K=(S^{184}\vee S^{185})\cup_{(\eta,2)} e^{186}.
$$
Write its filtration-14 symbol as $(B,A,C)$, giving masks in degrees
184, 185 and 186. Take
$$
         (A,B)\in\{(25,9),(27,8),(29,9),(31,8)\}.
$$
These are second-page symbols for every $C$.
Indeed the $h_1$ columns on the first group are $(0,4,8,16)$
and the $h_0$ columns on the second are $(0,0,0,0,16)$.
Thus $Bh_1+Ah_0=0$, the sole primary relation for the top cell.
An ordinary Moore lift of $A$ alone would fail this test.

Both restrictions are ordinary third cycles. In the
[ordinary chart](../45-no15/ordinary.txt) their second images vanish,
and the third image of $A$ is $p_{1117} U(184,17)[4]$.
That unit has third image 16 modulo 8, forcing $p_{1117}=0$
by $d_3^2=0$. The third image of $B$ is then zero as well.

Choose a coextension $u:S^{200}\to K$ of
$\sigma^2:S^{200}\to S^{186}$. This exists since
[$2\sigma^2=\eta\sigma^2=0$](../prime2-dec20/degrees/moore170.md)
in the stable range. After collapsing the 184-cell it becomes a
[Moore coextension](../prime2-dec20/degrees/hopf/h473.md), so in its
cone $Sq^{16}$ from degree 185 to 201 is nonzero.
There are no other operations to the new cell. The gaps 15 and 17
are decomposable, and no composite can pass through 186 to 201
or through 184 to 185. Thus the one-step shift along $u$ on
second-page symbols is $Ah_4$. The $h_4$ columns are
$(0,16,0,108,305)$, giving
$$
                 Ah_4=X_{15}[349]\ \text{or}\ X_{15}[333].
$$
Both masks belong to the [coset lifting through 27](../58-grade15/).
We next construct the joint lift through 17 and then compare it with
an actual map whose filtration on the whole complex may be lower.

## A joint lift through 17

Use the [normalized morphism](../58-grade15/#two-tests-on-a-smash-of-moore-spaces)
$F$ on $K$, with output on $K^-\wedge P_1$, where $K^-$ is the
desuspension of $K$ and $P_j=S^j\cup_2 e^{j+1}$. The same transfer
applies here. Use the cofiber sequence defining $K$, whose attaching
map and suspension are zero into every mod-two GEM. Thus the comparison
isomorphism on page two extends to this source by the long exact
sequence of first complexes. Repeat for the extra Moore factor.
On cohomology use Cartan on both the differential and the changes of
coordinates as in [the double Moore test](../57-moore/w12.md).
The positive operations on $K$ are $Sq^2$ and $Sq^1$ into its top.

Write $R_d,G_d$ for the lower and upper matrices of $F$ contracted
with $\xi_1^d$, including the normalization on $G_0$. Order the
output as the three cells on the lower copy of $P_1$, then the
three on the upper copy. The [comparison calculation](cofiber.py)
gives
$$
                  F(B,A,C)=(0,B,31+A,\ 0,31,*).
$$
Indeed $R_0 B=G_0 B=R_0 C=0$, $R_0 A=B$, $G_0 A=31$,
and $R_2 B+R_1 A=31+A$. Sums of masks denote XOR.
For a pure top obstruction $V$ in $U(185,s)$ the top of $F(V)$
is $G_0 V$. This always has bits $1,2,4$ zero for $s=16$ and
bits $1,2$ zero for $s=17$.

Test precisely these bits on the top cell at the second and third
obstructions. On each test the obstruction of the original symbol
and the obstruction of its image under $F$ have the **same** value.
To see this use the [direct interval checks](check.hpp). The scalar
entry from every initial unit in degree 186 vanishes. From degree 185
one reads the $Sq^1$ entries from $A$ on the original source and
from $(31+A)+31=A$ on the smash. From degree 184 one reads
$Sq^2$ from $B$ on both sources. On the smash this last operation
uses the two $Sq^1$ terms by Cartan.

All these intervals are direct or empty. At 17 no input in
degrees 183 to 186 in either correction grade precedes the tested
output. At 16 the only possible such predecessors are in degree 183
at 15, incomparable with the selected initial units. Their
$\xi_1^3$ coefficients vanish, which suffices since the operation
to the top pairs with $\xi_1^2\xi_1$. Thus the
[common projection argument](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
reads these sums independently of corrections, including the changes
by earlier boundaries.

The second obstruction is pure top because both restrictions are
ordinary second cycles. Naturality under $F$ kills its tested bits.
The remaining plane $\langle8,16\rangle$ is the primary $\eta$
image on $U(184,15)$. This proves vanishing on page two.

For the third obstruction choose the initial $C$ so that one
representative is pure top. Here are details of the choice.
Start with $A,B$ lifted on their spheres through 17. Through 16
the attaching relation can be matched on these lifts. Indeed the
only defect left after grade 15 is in $\langle8,16\rangle$ by the
preceding calculation. Adding the mask 17 at $U(184,15)$ changes
this defect by $8+16$ and still lifts through 17, since the second
columns on 1 and 16 are both 281. Changing the initial top by
$U(186,14)[1]$ changes the defect by 8 by its ordinary second
column. These two changes span the plane. Equivalently, in
extending the chosen null over the top disk through grade 16
one may change its grade-14 value by the top unit, which extends
through 15 by minimality. The obstruction at 17 now restricts to
zero on both spheres.

Apply the third test to this representative. The top $V$ has bits
1 and 2 zero. Its second differential must vanish on the three-cell
source. The ordinary second images on bits 4 and 16 are respectively
18 and 22, independent modulo the primary top boundaries
$h_1 U(183,18)+h_0 U(184,18)=\langle8,16\rangle$.
The other bits are second cycles, so both 4 and 16 are excluded.
Of the remaining two units, 32 is a primary boundary from
$U(184,16)$, and 8 is the second image of $U(184,15)[4]$ on
the bottom cell of $K$, by the same direct check.
This proves the asserted joint lift through 17.

## An actual bottom restriction suffices

Suppose there is an actual $b_0\in F^{14}\pi_{184}S^3$ represented
by $B$ with $b_0\eta$ divisible by two. It extends over $K$ by
choosing a negative half on the 185-cell. In particular this
hypothesis holds if $A$ has an actual lift $a$, by taking $b_0=Ra$,
using the primary $R_0$ column above and the identity
[$eR=2$](../prime2-dec20/identities/power.md). No filtration on the
whole actual extension is needed.

Precompose the actual extension with $u$ to get $y$. Precompose
the joint lift through 17 with $u$ using the one-step shift to
get $y'$ through 18. Its double is represented by $X_{18}[8]$
by [the full kernel calculation](../58-grade15/). We show that
$2y$ either is nonzero already through 17 or agrees with $2y'$
through 18.

Let $i:S^{184}\to K$ be the bottom inclusion. The quotient onto
$P_{185}$ takes $u$ to the Moore coextension of $\sigma^2$, which
has order two by $2\,\mathrm{id}_{P_{185}}=i_P\eta p_P$ and
$\eta\sigma^2=0$. Here $i_P,p_P$ are the Moore inclusion and
pinch. Thus $2u=i\theta$ for some $\theta:S^{200}\to S^{184}$.
For $p:P_{199}\to S^{200}$ the pinch there is a relation
$$
                      \theta p=\pm\eta W
$$
with $W:P_{199}\to S^{185}$ extending $\sigma^2$. Indeed complete
the square $2u=i\theta$ to a map of cofiber sequences from the
degree-two sequence on $S^{200}$ to that of $i$. The third map
$P_{200}\to P_{185}$ extends the quotient of $u$, and the next
square uses the connecting map $\eta p_P$. Pinch the third map
and desuspend to get $W$. All source identities are in the stable
range. The [Moore extension calculation](../prime2-dec20/low/h4.md)
gives $Sq^{16}$ to the top of the cone of $W$.

Subtract the two bottom restrictions through 17. They agree
through 14, so the difference $D$ may start in grade 15. Through 18
the difference of doubles is represented by $D\theta$. In the
relative interval $[16,18]$ its pinch agrees up to sign with
$(D\eta)W$. These are the
[one-stage comparisons](../prime2-dec20/transport17.md#two-technical-conventions)
at each endpoint. Explicitly, at the upper end the obstruction to
18 pulls back trivially to the final source. Any difference of the
two chosen nulls is read in the classifying GEM in the degrees of
the suspended final source. The maps and homotopies before the
final pullback factor through complexes of dimension at most 186,
so these components of the path difference vanish. This compares
$2u$ with $i\theta$ and $\theta p$ with $\eta W$, also when
doubling a shifted lift by precomposition. At the lower end use
the same argument on the first GEM of $D$ to lift off grade 15.
Only one layer at either end is removed or added in the comparison.
One can then use the further shift by $W$ to evaluate the result.

The second kernel in $U(184,15)$ is $\langle2,4,8,17\rangle$.
If the symbol of $D$ contains the last basis vector, $D\eta$
has symbol 24 at $U(185,16)$. The $h_4$ columns there are
$(40,0,4,0,64)$, so $(D\eta)W$ is the pinch of 64 through 17.
Pinch is injective on degree 200 on $[16,17]$ since $h_0 X_{16}=0$.
The [absolute incoming boundaries](../prime2-dec20/last13.md) at
17 span $10,68$ by [the value of $p_{1251}$](../38-prime2-counts.md).
Thus this case would give a nonzero double in grade 17, excluded
by [the vanishing of $c_{17}$](../45-no15/).

Otherwise $D\eta$ starts at 17. Its symbol lies in
$\langle8,32\rangle$. Indeed the [direct second entries](check.hpp)
on $2,4,8$ are $0,8,0$ and the primary change from
$U(184,16)$ lies on 32. Both 8 and 32 have zero $h_4$ column
at $U(185,17)$. Hence $(D\eta)W$ vanishes through 18.
Pinch is injective on degree 200 on $[16,18]$ as well.
Its kernel consists of doubles, and all these doubles vanish
by the [order check at 15](../58-grade15/kernel.hpp). Indeed no
stem-200 or stem-201 input from grade 16 onward precedes any
later stem-200 output through 18, so an ordinary lift over that
interval extends over the Moore cone. This gives $2y=2y'$
through 18, nonzero if $i_{18}=0$.

## Replay

Run `python3 -B math/60-products15/verify.py`. It reads the first
15 ordinary differential files from the local tag
`archive/pre-simplify`. An optional argument gives an extracted
archive root containing `work/wide` instead.

Run `python3 -B math/60-products15/cofiber.py` for the joint lift
and the comparison of doubles. It uses the [§57 solver](../57-moore/compare.cc)
with the degree-two coefficients retained in the output, followed
by the signed window of [§58](../58-grade15/).
