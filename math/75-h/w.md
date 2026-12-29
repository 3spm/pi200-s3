# An involutive source for the obstruction at 30

Use the hypotheses of [the simultaneous pinches](../74-rank/joint.md)
and their [prefix test](../74-rank/prefix.md). Put
$G_s=\pi_{200}T_{<s}$, with last layer $s-1$, and
$P_n=S^n\cup_2 e^{n+1}$. The three-sphere group is $G$, and
$W=F^{30}G$. Write $w$ for an actual lift of $X_{30}[3]$ as
in [the test through 35](../74-theory/cuts.md).
Then $S_{30}$ is the rank of $w$ modulo $2G+F^{32}G$.

There is a restriction on the source of the extra rank $A_{30}$.
If $S_{30}=0$ then some $u\in G_{30}$ satisfies
$$
                2u=0,\qquad \delta_{30}u=Y_{30}[3].
$$
Here $\delta_{30}$ is the obstruction to lifting through 30.
This includes the case where $w$ vanishes on the associated graded.
In particular an extra incoming rank at 30 with no such involutive
source forces $S_{30}=1$.

For the defects and the sum of the three pinch ranks in
[the rank identity](../74-rank/joint.md#comparing-the-three-images),
this implies
$$
 \boxed{\Delta_1\le A_{29}+A_{30}S_{30},\qquad
            25+\tau\le a+b\le 27+\tau+S_{30}.}
$$
Thus $t_{31}=0$ forces $a+b\le29$, and $\tau=0$ leaves at most
13 pairs. These necessary conditions alone leave all 40 pairs
when the pinch ranks are unspecified.

## Dualizing the Moore comparison on its parameter

Use the [filtered Moore lift](../prime2-dec20/powerlift/#a-moore-parameter-on-the-input)
of $R$ and the [ordinary transfer](../55-joint21/power.md#transferring-the-moore-lift).
Write $M$ for the mod-two Moore spectrum. For high $n$, applying
that lift to a map with source $P_n$ gives a map with source
$P_{n-2}\wedge P_1$, stably $\Sigma^{n-1}(M\wedge M)$.
Indeed in the accelerated construction the parameter of the map
$\Omega A\to\operatorname{Map}_*(P_1,B)$ is $P_{n-2}$.
Precompose the result with
$$
                 S^n\longrightarrow P_{n-2}\wedge P_1
$$
given by the suspended coevaluation for $DM\simeq\Sigma^{-1}M$.
This stable map is realized in the indicated dimensions by the
stable range. Denote the resulting operation from Moore source
$P_n$ to sphere source $S^n$ by $L$. It preserves the filtration.

Let $p:P_n\to S^{n+1}$ be the pinch and $i:S^n\to P_n$ the
inclusion. Then
$$
                   L p^*=R.
$$
In fact after the pinch on the old Moore factor the coevaluation
gives the bottom inclusion $S^n\to P_n$ of the new factor.
It is nonzero on degree-$n$ mod-two homology since coevaluation
pairs the bottom and top cells in both orders. This specifies the
map since $\pi_n P_n=\mathbb Z/2$. The bottom restriction of the
comparison is $R$. This argument also works on relative fibres
and their primary maps. No choice of the top part of the
comparison enters the formula.

Write $I_j(K)$ for the image through layer $j$ of maps from $K$
defined through $j+1$. The operation $L$ transfers on these groups
by the same page-two comparison for Moore and sphere sources.
It commutes with the shifted doubling operation
$I_j(K)\to I_{j+1}(K)$ which doubles a lift through $j+1$.
Indeed the lift is unique up to a final elementary layer and
its double always lifts one step farther. This defines a natural
map of image groups across the comparison, as in
[the finite argument](../74-theory/finite.md#what-passes-through-the-ordinary-comparisons).
For $m$ on $P_n$ retained through $j$, write $x=i^*m$.
In $I_{j+1}(S^n)$ we have
$$
              2\widetilde{L m}
               =L(2\widetilde m)=L p^*(e x)
               =R(e x)=2\widetilde x ,
$$
where tildes denote lifts. The middle identity is the Moore
formula $2\,1_{P_n}=i\eta p$ in the stable range. Right composition
by $\eta$ is the operation $e$ on image groups shifted up by one.
The last equality is [the shifted power identity](../74-rank/joint.md#finite-doubles-through-27).
In particular the double vanishes since $\widetilde x$ can be
chosen to extend over $P_n$.

## Applying the operation to an obstruction

In any of these image groups one may take the obstruction of a
lift through $j+1$ on layer $j+2$, modulo first boundaries.
It is a first cycle by the connecting lift into the tail. A
change in the final lift contributes just a first boundary. Hence
this operation is natural under $L$ and transfers across the same
page-two comparisons. For a sphere source in the minimal tower
the first boundary is zero.

If $S_{30}=0$, the [Moore characterization](../74-rank/flags.md#why-the-finite-condition-suffices)
gives a map on $P_{200}$ through 29 with upper obstruction
$X_{30}[3]$ and bottom obstruction zero. One can take the
indicated upper symbol exactly, since the ordinary incoming
directions may be supplied by changing the null. In the boundary
case the whole map can be taken to be pulled back along the pinch.
Retain it through 28 and apply $L$. Any lift $u$ through 29 of the
result has zero double by the preceding formula. Its obstruction
at 30 is the primary $L$ on a pure top, hence
$$
           R X_{30}[3]=Y_{30}[3]
$$
by [the primary comparison](../56-reserve/). This proves the
involutive-source assertion.

## Consequences for the earlier doubles

Let $C$ be the quotient of the restriction images of $G_{28}$
and $G_{32}$ through 19, in that order. By the
[count of crossings](../74-rank/prefix.md#earlier-projection),
$$
                 \ell C\le A_{28}+A_{29}+A_{30}-z_{23}.
$$
Recall that $\Delta_1$ counts doubles of $G_{28}$ which are
actual images, modulo projected doubles of $G_{32}$. Choose
halves of representatives of a basis of this quotient. Their
binary sums have distinct projections in $C$. Indeed, if a sum
is zero in $C$, subtract a class from $G_{32}$ to make the half
start at 20. Its double then vanishes through 22 by
[the prefix test](../74-rank/prefix.md#vanishing) and $eR=2$.
That double is still an actual image. The only later possible
symbol for a double through 27 is terminal and disjoint from
the actual image, so the double is zero.

If $A_{28}=1$ there is a further direction in $C$ detected by
the test $[6]$ on the obstruction at $Y_{28}$. The chosen halves
have zero test by [the relative calculation](../74-rank/relative.md#reading-the-two-ranks).
This test is insensitive to changing the restriction above 19,
by [the two tests at 28](../60-targets15/#why-grade-18-lifts-one-step-farther).

Suppose now $S_{30}=0$ and $z_{23}=0$. The class $u$ just
constructed gives a nonzero element of $C$. Otherwise subtracting
a class from $G_{32}$ would produce the same obstruction at 30
from a source starting at 20. These sources cannot contribute
bit 1 there. Indeed grade 20 is exhausted through 27, grade 21
has zero ninth column, grade 22 is exhausted through 28,
grade 23 has loss $z_{23}$, and the
[projection from later sources](../70-grade21/#the-common-projection-at-26-and-30)
is zero. This direction has zero test at 28 and its double
vanishes through 27. Consequently the binary sums considered
above remain distinct on adjoining this direction. To check a
relation, first apply the test at 28, then the same argument
with the projected doubles, and finally use nonvanishing of
the projection of $u$.

Thus when $S_{30}=0$ we have $\Delta_1\le A_{29}$, also when
$z_{23}=1$ by the original count. When $S_{30}=1$ retain
the prefix bound. This gives the first inequality asserted
above. Substitution in
$$
     28+\tau-(a+b)=(1-\Delta_0)+(A_{29}+A_{30}-\Delta_1)
$$
using $A_{30}\ge1-S_{30}$ and $\Delta_0\le1$ gives the upper
bound. For $t_{31}=0$ the [joint test](../74-rank/joint.md#integer-projection)
gives $S_{30}=0$ and $h\le1$, so $\tau\le2$.

## Replay

Run the [integer check](w.py) from the repository root with
assertions enabled.

    python3 -B math/75-h/w.py

This leaves 1,366 rows in the [joint enumeration](../74-rank/joint.py).
For $t_{31}=0,1,2$ the projected pair counts become $21,28,27$.
For $\tau=0,1,2,3,4,5$ they become $13,18,19,17,11,8$.
