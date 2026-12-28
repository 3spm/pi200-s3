# The hidden Moore comparison of the incoming line at 19

Use the ordinary tower, finite-source and signed hypotheses of
[§60](../60-grade18/) and normalized comparison $F$ of
[§58](../58-grade15/). Let $M,T,Y,X,Z$ denote the ordinary
layers in stems 197 through 201. Use $P_j=S^j\cup_2e^{j+1}$ and
write Moore symbols **bottom first**.

Suppose $z$ starts in $Z_s$, $s=13,14$, and lifts through 18.
**Its normalized Moore image has a lift through 21.** This holds
even when the obstruction to continuing $z$ at 19 is nonzero.
Consequently, if $i_{18}=0$, the four normalizations in §60 all
work through 21, for either value of $i_{19}$.

The [second argument](sigma.md) extends the assertion to every
such $z$ lifting through **17**. This gives the four normalizations
also when $i_{18}=1$.

## Retaining three layers

Here are details on passing to the comparison. They also give a way
to make the assertion independent of choices of relative
representatives. Write $L[i,j]$ for the relative tower from $i$
through $j$ inclusive. In the notation of
[the two-layer argument](../prime2-dec20/sigma17.md#retaining-two-layers-of-an-obstruction),
take $c<a\le b<d$ and use the group
$$
 Q(c;a,b;d;K)=
 \frac{\operatorname{im}\{[K,L[a,d]]\to[K,L[a,b]]\}}
 {\operatorname{im}\{[\Sigma K,L[c,a-1]]\to[K,L[a,b]]\}} .
$$
The second map is connecting, so its image extends through every
later grade. All sources in use are highly suspended and the groups
are abelian. Equivalently this is the image of $[K,L[a,d]]$ in
$[K,L[c,b]]$.

This group transfers across the same page-two isomorphisms as
the two-layer group. Indeed filter the image by changing the lower
cutoff $a$ successively to $p=a,\ldots,b+1$. The quotient at $p$ is
the space of symbols at $p$ lifting through $d$, modulo the incoming
symbols from grades $c$ through $p-1$. For if the initial symbol is
incoming, subtract a connecting lift starting at $p$ to obtain a
class starting one grade higher. Conversely a representative
agreeing through $[c,b]$ with one starting higher has zero initial
image through $[c,p]$ and therefore has an incoming symbol. These
subquotients depend only on page two and subsequent differentials,
since $c<p<d$. This proves the isomorphism, compatibly with changes
of cutoffs and the maps of towers. Apply the argument to the
ordinary and Moore towers of [§55](../55-joint21/power.md).
It gives $F$ on these groups with the same primary columns on
their graded pieces.

Right composition by $\eta$ gives a natural map from
$Q(c;a,b;d;K)$ to $Q(c+1;a+1,b+1;d+1;\Sigma K)$, for the sphere
or Moore sources here. Use a representative through $[a,d]$.
After composition it lifts through $d+1$, since its obstruction
pulls back trivially in the last generalized Eilenberg–Mac Lane
layer. It lifts off grade $a$ for the same reason. The result
through $[c+1,b+1]$ is independent of the null on $a$ since
$c+1\le a$, and of the choice at $d+1$ since $b+1\le d$.
A change vanishing through $[c,b]$ is the sum of a connecting class
from $[c,a-1]$ and one starting at $b+1$. On composition the first
is connecting from $[c+1,a-1]$ by lifting off $c$, and the second
starts at $b+2$. This proves the claim, also for $c+1=a$ when
the first term is zero. On a Moore source use $\eta$ smashed with
the desuspended Moore factor. These high suspensions commute with
the adjunction defining $F$, so the operation commutes with $F$
across the comparison. This is the same filtration shift as in
[§60 on products](../60-products15/).

Use $Q=Q(16;19,21;22;-)$ below, with $S^{200}$ or $P_{199}$
as appropriate. If $z$ is as in the assertion, take its connecting
image $x$ starting at 19 and restricted through 21. Its class in $Q$
is natural under $F$. Indeed use
$$
 Q(s-1;s,17;18;\Sigma K)\ \longrightarrow\ Q(16;19,21;22;K)
$$
by taking the obstruction of a representative through 18. A change
starting at 18 gives a boundary from 18, already in the denominator.
A connecting representative from $s-1$ has zero further obstruction.
This defines a natural homomorphism. Vanishing of the class on the
right means that after changing the lift starting at 16 it extends
through 21. In particular this preserves the symbol at $s$ modulo
first boundaries, which suffice for the Moore normalization.

## Two ordinary products

Write $y$ for a lift of $Y_{18}[2+\delta\,32]$ through 24.
In the [signed window](check.hpp) take the four inputs
$Y_{18}[2],Y_{18}[32],Y_{19}[2],Y_{20}[2]$.
In their upward closure all possible nonzero scalar columns
through 24 are given here.

| Output | First | Second | Third | Fourth |
|---|---:|---:|---:|---:|
| $T_{22}[2]$ | $A$ | 1 | 1 | 0 |
| $T_{22}[4]$ | $B$ | 1 | 0 | 1 |
| $T_{23}[4]$ | $C$ | 0 | 0 | 1 |
| $T_{23}[8]$ | $C$ | 0 | 0 | 1 |

Set $\delta=B+C$ and use the coefficients $1,\delta,A+\delta,C$.
The inputs and relevant outputs are separate antichains, with only
direct or empty intervals. Thus the
[upward closure construction](../60-incoming32/#direct-columns-and-partial-lifts)
gives $y$. Also $y'=Y_{19}[1]$ lifts through 21 by a zero second
column. Their right products with $\eta$ have symbols $X_{19}[12]$
and $X_{20}[12]$ respectively, with lifts through 25 and 22.

The initial symbol of $x$ belongs to $\langle 2,4,8\rangle$
by the [absolute restriction](../44-doubling/sigma12.md), since
$x$ is an incoming representative of zero. The symbols 2 and 4
are [third images](../31-prime2-degree73/) from grade 16.
After subtracting a multiple of $y\eta$ and connecting images
we have a lift starting at 20 through 25. Its symbol belongs
to $\langle4,8\rangle$ by the
[plane exclusion](../28-prime2-mask9/), the
[lift of 4](../42-two-obstructions/) and the third image 8 from
$Z_{17}[2]$. Use $y'\eta$ and this third image to remove grade 20.
Consequently in $Q$, $x$ is a sum of multiples of these two products
and a class starting at 21. The latter need only lift through 22.

## The two Moore products

We show $F(y\eta)=F(y'\eta)=0$ in $Q$. For $y$ use the image of
$Q(15;18,20;24;-)$ in $Q(15;18,20;21;-)$ before shifting. The
[primary comparison](replay.py) gives a representative $v$ of
$F(y)$ over $[18,24]$ with initial symbol
$$
                 (T_{18}[8+\epsilon\,4],Y_{18}[64]).
$$
Indeed the transfer identifies the initial symbol modulo incoming
images from 15 onwards. Add connecting representatives from these
grades to realize the indicated symbol. First boundaries can be
adjusted the same way. For $F(y')$ use $[19,21]$ and the symbol
$(T_{19}[16],Y_{19}[\epsilon'8])$.

For $v$, let $a_j,b_j$ be its inputs at $T_{19},Y_{19}$ respectively,
and $e$ its bit 1 at $T_{20}$. On five obstruction cells the four
tests below vanish.

| Test | Expression |
|---|---|
| $M_{22}[2]$ | $a_2$ |
| $M_{23}[8]$ | $a_4+a_8+e$ |
| $T_{21}[4]$ | $a_2+a_4+a_{32}+b_4+b_{16}$ |
| $T_{23}[4]+T_{23}[8]$ | $a_2+a_8+a_{32}+e+b_1+b_{16}$ |

In particular $b_1=b_4$ and $g=a_4+a_{32}=b_1+b_{16}$.

To null the product in $[16,21]$, use the cone of $\eta$ smashed
with the Moore factor. Its cells have dimensions 198 through 201.
Keep $v$ on the first two cells, zero below 18. A null uses the
last two cells. The obstacles to adding them are in $Y,X$.
The lower inputs act by $Sq^2$ across the cone, and from the very
bottom to the very top by the degree-three operation evaluated
on the smash. By Cartan this reads the coefficient dual to
$\xi_1^3$, since the two factors contribute $\xi_1$ and $\xi_1^2$.
There is no $Sq^1$ from the lower pair's top to the upper pair's
bottom. Within the added pair use the scalar and $Sq^1$ as usual.

Here are the nonzero columns on the added pair through 21.
The last four rows are auxiliary nulls, freely chosen. Entries
are vectors in the indicated obstruction groups.

| Input | $Y_{20}$ | $Y_{21}$ | $X_{19}$ | $X_{20}$ | $X_{21}$ |
|---|---:|---:|---:|---:|---:|
| $T_{18}[8]$, $Y_{18}[64]$ each | 0 | 0 | 4 | 0 | 58 |
| $T_{19}[2]$, $T_{19}[32]$ each | 4 | 0 | 0 | 0 | 0 |
| $T_{19}[4]$ | 4 | 4 | 0 | 0 | 0 |
| $T_{19}[8]$ | 0 | 4 | 0 | 0 | 0 |
| $T_{20}[1]$ | 0 | 16 | 0 | 0 | 32 |
| $Y_{19}[1]$ | 0 | 0 | 0 | 12 | 0 |
| $Y_{19}[4]$ | 0 | 0 | 0 | 4 | 0 |
| $Y_{19}[16]$ | 0 | 0 | 0 | 8 | 0 |
| $X_{17}[16]$ | 4 | 20 | 4 | 0 | 40 |
| $X_{17}[2]$ | 0 | 0 | 4 | 0 | 58 |
| $Z_{17}[2]$ | 0 | 0 | 0 | 8 | 50 |
| $X_{18}[2]$ | 0 | 20 | 0 | 0 | 32 |

The total of the lower inputs is $(4g,20e,0,8g,32e)$.
Use the auxiliary coefficients $(g,g,g,e+g)$ to cancel it.
For $F(y')$ only the $T_{20}[1]$ column can occur and the last
auxiliary row suffices. In particular that row alone also realizes
the pair $(20,32)$ at grade 21 as a Moore boundary.

For the common projection retain the five tested factors in
$M,T$ and every factor of $Y,X$ from grades 18 through 21.
Allow the three initial units for $v$, **all** inputs in $T,Y$
from 19 onward, and the four auxiliary units. Among these the
contributing inputs form an antichain, so do their relevant outputs,
and all intervening intervals are direct or empty. The
[signed check](check.hpp) verifies these statements on the union,
including the case of $F(y')$. Project the given lower lift to the
downward closure of these outputs and null the complement of the
upward closure of the allowed inputs as in
[§42](../42-two-obstructions/#why-the-tests-apply-to-a-lift).
This keeps a single choice of corrections for both tables. For the
extension, set the indicated auxiliary coordinates and zero other
auxiliary inputs. Within the projection the table kills every
obstruction to extending over the added pair. Outside the downward
closure there is no further obstruction group for the added pair
through 21. This constructs the desired null with the lower lift
fixed, proving the two product vanishings.

## The possible residual symbol

It remains to treat $F$ on the term at grade 21. For ordinary
coordinates $u_j$ there, the bottom and top masks are
$$
     (20u_2+26u_4+16u_{32},\quad32u_2+12u_4+32u_{32}).
$$
Since the original obstruction $x$ lifts along the entire tail,
its transferred class in $Q$ has a representative lifting through
27. Thus this pair also lifts through 27, by subtracting connecting
representatives and taking its initial lift off the preceding
zero grades. The bottom satisfies the
[ordinary test $[30]$](../55-joint21/#cost-of-three-incoming-directions),
so $u_4=u_{32}$. Now $u_4=1$ would give bottom $10+20u_2$,
excluded by the [Moore test](../55-joint21/power.md). This leaves
only a multiple of $(20,32)$, already a boundary. Hence $F(x)=0$
in $Q$, as claimed.

## Replay

    python3 -B math/66-hidden19/replay.py
    python3 -B math/66-hidden19/replay_sigma.py

The first replay uses the primary comparison of §57 through the
last available grade 21 on both sides. Its [driver](replay.py)
changes the final readout and includes the corresponding last feed,
using grades 20 and 21 only. The signed window uses the input of
[§54](../54-grade23/) on stems 185 through 209 and grades 11 through
28, with widths 19, 18, 16, 14, 12, 10, 8. It also replays the
[power test of §55](../55-joint21/power.md) with one extra equality
used in [the second argument](sigma.md).

The [second replay](replay_sigma.py) checks three further windows.
They can be run individually by passing **--window** and the name.

| Name | Stems | Grades | Primary columns | Widths |
|---|---|---|---:|---|
| early | 175–204 | 13–23 | 1,471 | 18,17,15,13,11,9 |
| calibration | 185–201 | 16–26 | 836 | 17,16,14,12,10,8,6,4 |
| late | 185–209 | 13–26 | 1,514 | 18,17,15,13,11,9,7 |

The last two use the input of §54. The early window uses the
[columns](early.json.gz) and [chart](early.txt) extracted by
the [method of §63](../63-lift185/). Both drivers accept
**--archive ARCHIVE** to compare against the extracted
[archive/pre-simplify](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify)
tree, for the primary comparison and the early signed input respectively.
