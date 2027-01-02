# Separating the two Moore ranks

Use the ordinary hypotheses, images and inclusive cutoffs of the
[quotient at 23](quotient23.md). Write $r$ for its local rank
(called $r'$ in the handoff). Set
$$
 C=[P_{199},B[24,35]],\qquad A=[P_{199},B_{35}],\qquad
 P_n=S^n\cup_2 e^{n+1}.
$$
Let $F^j$ be the kernel of restriction through $j-1$. Write $\pi$
for precomposition with the top pinch of $P_{199}$, and $i$ for
the bottom inclusion. The connecting homomorphism identifies
$Q=M(29)/M(35)$ with the subgroup $F^{30}C\cap\ker(C\to A)$.
Indeed the kernel comes from maps through 23, and vanishing through
29 is precisely the condition that the map through 23 extend through 29.

The two ranks admit the following separate tests.
$$
 \boxed{\begin{aligned}
 r&=\dim(Q\cap 2C)=2-\dim 2F^j A\qquad(22\le j\le31),\\
 d-r&=\dim\operatorname{im}(Q[2]\to C[2]/2C)\\
    &=\operatorname{rank}\big((D i^*,B)\mid\ker(\xi i^*)\big).
 \end{aligned}}                                                  \tag{1}
$$
In the last line use **all maps** $m:P_{200}\to B_{29}$.
The tests $D,\xi$ are the [two ordinary tests](xi.md) on the
bottom $x$ of $m$, also called $l,\xi$. The second row $B$ reads
bit 1 of the top obstruction of **the given map** at 30.
No independence of $B$ from that map for fixed bottom is assumed.
Equivalently use the rank of three binary rows $D i^*,B,\xi i^*$
minus the rank of the last. Thus this difference of ranks uses no
lifting condition through 35. In particular
$$
 h=\dim 2F^{30}A + 1 - \left\lfloor\frac{d-r}{2}\right\rfloor .
$$
The calculations do not decide the values of these ranks.

## The two doubles

The [two right preimages](two_products.md) and the
[relative lifts](eta36.md) give $y_1,y_2$ in degree 199 from 31
through 35 with symbols $Y_{31}[3]$ and $Y_{32}[6]$ respectively,
where $y_2$ lifts through 36. With $e$ denoting right composition
by $\eta$,
$$
    \pi e y_1=\pi v,\qquad \pi e y_2=\pi u\quad\text{in }C.
$$
The first equality already holds before pinch. For the second,
the [secondary product on 6](../52-high/#a-boundary-at-32-forces-one-at-34)
has symbol $X_{34}[6]$ and extends through 37. The difference
from $u$ is terminal and extends through 37. The
[terminal test](../74-theory/cuts.md#two-kinds-of-temporary-doubles)
leaves only $2a_3$ after internal second images. This is a double
already on the interval.

Both $y_i$ have zero double on $[31,35]$. Indeed their
doubles vanish absolutely by [the finite result in degree 199](adj199.md).
For the relative check use the [signed columns](dr.hpp). For
$Y_{31}$ restricted to units 1 and 2, arbitrary $X_{31}$,
and all later inputs, the Moore top obstruction through 33
is supported on $Y_{33}[8]$ and reads
$$
             [2]y_{31}+[1]x_{31}+[2]x_{31}+[4]x_{31}.
$$
Here $x$ is the top and $y$ the bottom. The entries are respectively
$Sq^1$ and scalar columns. These are direct or empty intervals
on the projected inputs and outputs. Thus the top can be chosen
to clear this obstruction with the given bottom. At 34 all five
absolute incoming directions are supplied internally by the second
images from 32 and the third image from 31. At 35 the second
images from 33 supply all three, by the
[late count](../74-rank/shared.md#a-common-representative-of-the-last-double).
This allows the null of each double to be continued, by subtracting
full connecting representatives in order. Thus the $y_i$ extend over
$P_{199}$ on $[31,35]$. For any such extensions $m_i$ the Moore
identity gives $2m_i=\pi e y_i$. This proves
$$
             \langle\pi u,\pi v\rangle\subseteq 2F^{31}C.
                                                               \tag{2}
$$
The two elements are [independent](joint24.md).

Conversely take any $m\in F^{22}A$ with bottom $y$.
Then $ey$ vanishes absolutely through 31 by
[the same degree-199 result](adj199.md#the-image-under-the-right-hopf-product).
It extends through 36. Its obstruction over $[36,37]$ is either zero
or 128, by the [primary right column on the raw kernel](two_products.md#the-right-product).
More explicitly the raw bound at $T_{36}$ is $\langle1,2,16,200\rangle$
and the column reads bit 128 into 128, killing the other units.
Subtract $v$ in the second case. The resulting class through 35
lifts through 37 and has a null through 31. Its image modulo
doubles belongs to $\langle\pi u,\pi v\rangle$ by
[the finite cuts](../74-theory/cuts.md#the-rank-formulas).
Alternatively the [relative generating set](joint24.md#the-full-image-from-30)
works after retaining the null, and its $w$ coefficient is zero
by the relative test through 31. Thus $2m=\pi ey$ belongs to this
same span absolutely. Together with (2) this gives
$$
              2F^j A=\langle\pi u,\pi v\rangle_{\rm abs}
                \qquad(22\le j\le31).
$$
Its dimension is $2-r$ by the [quotient formula](quotient23.md).

### The next step has zero double

We claim the sharper relative calculation
$$
  F^{31}C/F^{32}C\ \xrightarrow[\cong]{\ 2\ }
       \langle\pi u,\pi v\rangle,\qquad 2F^{32}C=2F^{32}A=0 .
                                                               \tag{3}
$$
First take a Moore map on $[32,35]$. Its bottom at 32 is in
$\langle1,12,6\rangle$ by the second differential. With zero
bottom at 31, the additional top obstruction on $Y_{34}[32]$ reads
$[1]x_{31}+[2]y_{32}$ by [the same direct test](dr.hpp), allowing
all later inputs. Thus $[2]y_{32}=0$ since $x_{31}=0$. The right
product of the bottom through 34 is zero through 33 and has
only the possible mask 12 at 34. Indeed the primary columns out
of 32 and 33 vanish and the secondary columns on 1, 2, 4, 8
are $0,2,4,8$, by the same check and the
[three-layer product argument](../52-high/#a-boundary-at-32-forces-one-at-34).
Remove 12 by the second image from 32. The product lifts through
37 by the [through-36 test on starts at 32](two_products.md#the-right-product).
As above the remaining terminal class is zero after pinch.
This proves the double vanishes on $F^{32}C$, and hence on
$F^{32}A$ by exactness.

To bound the dimension of $F^{31}C/F^{32}C$ take a Moore
representative on $[31,35]$. The tests at $T_{33}[16]$ and
$T_{34}[2,32]$ put its first bottom in $\langle 3,8,32,80\rangle$
by [the ordinary tests](xi.md#the-two-tests). Subtract $m_1$
as needed to clear the first bit. To remove the other three
masks use the [Moore corrections](h30comm.md) on
$X_{29}[1],X_{27}[2],X_{27}[64]$. Their connecting representatives
on $[30,35]$ have zero bottom at 30. Their bottom readings
on bits 8, 32, 64 at 31 are the three unit vectors. They are
zero in $C$. Here their top at 30 must also be removed before
use on $[31,35]$. With bottom zero at 30 the first two top
tests give $[8]x_{30}=0$ and $[1]x_{30}=[2]x_{30}$, after
clearing the bottom at 31 as in
[the residual top calculation](h30comm.md#the-residual-top).
For precision one can apply those tests to the **combined**
map after adding the corrections chosen to clear all of
$y_{31}$. Its $[1]x_{30}$ is zero as well. Indeed the only
contributions at 30 came from Moore corrections starting at 27
or later, and the top test there gives $D N=0$ as proved below.
Remove the residual $4,16,32,64$ by pinches of connecting
representatives from $Z_{23}[8],Z_{27}[8],Z_{27}[4],Z_{28}[8]$
respectively, allowing later masks in this list. They vanish in
$C$, the first since its connecting representative is a double
by [the calculation at 23](joint24.md#an-elementary-calculation-with-the-two-endpoints).

Now the representative starts at 31 with zero bottom there.
The top at 31 belongs to $\langle 5,6\rangle$ by the obstruction
on $Y_{33}[8]$. The second generator is removed by the pinch
of the connecting representative from $Z_{29}[1]$. The first
is supplied modulo 6 by $m_2$ by the test on $Y_{34}[32]$.
Thus $m_1,m_2$ generate the quotient. Their doubles are independent
in $C$ by (2), proving (3). All statements about vanishing of
doubles on an absolute subgroup here use surjectivity from the
corresponding relative subgroup, by the fibre exact sequence.

## Which relations are doubles

The subgroup $M(31)/M(35)$ corresponds exactly to the kernel
on $\langle\pi u,\pi v\rangle$ by [the quotient proof](quotient23.md#the-unrestricted-orders).
It lies in $2C$ by (2). Every double in $C$ has bottom zero,
so if in $Q$ it lies in the kernel of both bottom tests.
This kernel embeds in $\langle\pi w,\pi u,\pi v\rangle$ by
[the connecting description](joint24.md#one-quotient-at-23-measures-the-entire-loss).

To separate $w$, use the shifted right product and $R$, keeping
the lower endpoint 24. For a putative equality
$$
                 \pi(w+\alpha u+\beta v)=2m=\pi e(i^*m)
                         \quad\text{in } C,
$$
use the Moore cofiber sequence to write
$w+\alpha u+\beta v=e(i^*m)+2x$ on $[24,35]$.
The terms on the right lift off layer 24. Under the shift rule
from $Q(23;24,29;30)$ to $Q(24;25,30;31)$ both $Re$ and
$R\circ 2$ can be read on $[24,30]$. The first gives the
double of the bottom, zero since $m$ is its Moore extension.
The second vanishes by the [filtered sign identity](../74-rank/correction.md)
and naturality of shifted doubling. Hence on this interval the
image of $w$ by $R$ would be zero. But its initial symbol
is $Y_{30}[3]$ modulo 16. This is nonzero there since no source
from 24 onward reaches bit 1 by the
[common projection](../70-grade21/#the-common-projection-at-26-and-30).
This proves $Q\cap2C=M(31)/M(35)$.
In particular
$$
                         M(31)=M(32)=M(33)
$$
since both generating pinches for that kernel vanish through 33.

## The two tests at 30

The functionals $D i^*,B$ on maps through 29 factor through
$Q$. For a difference with zero restriction through 23, apply
the formulas $D i^*$ and $B=DN$ of [the primary calculation](h30B.md#the-two-primary-readings).
Both sphere inputs can be represented starting at 24, since $N$
preserves the filtration on the image through 28 and we can lift
that image through 29. The first test kills such starts.
The primary formula applies to a specified map without assuming
that the top reading is independent of its choice. Both readings
vanish for maps already through 30.

By [doubling on the quotient](quotient23.md#doubling-on-the-quotient)
the inverse image of $Q[2]$ is the kernel of $\xi i^*$. On $Q[2]$
the kernel of $D i^*$ maps precisely to relations among the three
pinches. On this kernel $B$ reads the coefficient of $\pi w$.
Indeed on restriction to $[24,30]$ apply the same coevaluation
to this relation. Its value is the $R$ image on the corresponding
sphere sum, which reads just that coefficient on bit 1.
For this use of $N$ evaluate first on the connecting representative
from 30, as in [the connecting comparison](h30xi.md#passing-the-obstruction-through-coevaluation).
Equivalently the relation is an equality of positive-gap images
through 30 from $[30,35]$ with earlier layers down to 24 adjoined.
The upper and lower endpoints are therefore both valid. It follows
that the joint kernel on $Q[2]$ is precisely $M(31)/M(35)$.
This proves (1), since $\dim Q[2]=d$.

## Four fixed involutions

Choose $w$ with a lift arbitrarily far along the relative tower
as permitted by [the remaining outgoing tests](../52-high/#a-stable-pinch-excludes-the-sixth-differential).
Use the [Moore lift](w.md#dualizing-the-moore-comparison-on-its-parameter)
of $R$ and put $z=\widehat Rw$ in $C$. Use a single sufficiently
long lift throughout. More precisely choose the endpoint beyond
37 and all the finite raw tests on $Y_{30}$ through $Y_{35}$
in [the late table](../60-targets15/#the-possible-targets-from-23),
retaining one further layer for the comparison. Apply $\widehat R$
to the image from 30 with outer lower endpoint 29 as in
[the relative calculation](h30comm.md#the-product-of-the-relative-class-at-30).
This gives a Moore representative from 30 with the required upper
endpoint. Its bottom at 30 is 3 modulo 16. Moreover
$$
                2z=\pi e Rw=\pi(2w)=0
$$
by the shifted identity on fibres. Thus in $C$ we have the flag
$$
        V=\langle\pi u,\pi v\rangle\subset
        W=\langle\pi u,\pi v,\pi w,z\rangle\subset C[2]
$$
of dimensions two and four. Indeed no source from 24 or later
reaches bit 1 of the bottom at 30. Then
$$
 \boxed{\quad r=\dim\ker(V\to A),\qquad
               d=\dim\ker(W\to A).\quad}                       \tag{4}
$$

Only $Q[2]\subset W$ needs proof, by the definition of $Q$.
Represent such an element by a connecting map supported from 30.
Remove the first bottom bit by subtracting $z$ if necessary. As
in [the second Moore test](h30comm.md#the-product-of-the-relative-class-at-30)
one can clear the entire bottom through 31 by the four Moore
corrections from 27 through 29, keeping the long upper endpoint.
In particular the extra direction 3 at 31 is impossible by
the [test through 36](../73-doubles/#coordinates-through-36).

On the resulting bottom at 32 the second kernel is
$\langle1,12,6\rangle$. The mask 1 modulo 12 is supplied by
the connecting class of $X_{29}[2]$, using its Moore extension
on layer 29 alone. This correction is zero on adjoining 29.
The mask 12 is a second image internal to $[30,35]$, and can
be removed by a choice of bottom null. If the mask 6 remains,
the right product of the bottom pinches to $\pi u$ in $C$
by the product calculation above, since the bottom lifts through
36. This contradicts the vanishing double. At 33, 34 and 35
all raw bottom cycles are incoming from 30 or later by
[the same late table](../60-targets15/#the-possible-targets-from-23).
They may therefore be cleared by successive choices of bottom
null. The use of raw bounds is justified by the long lift of
the bottom and all the connecting corrections. A null on an
initial segment can be kept on taking a longer lift, by exactness.

The Moore class on $[30,35]$ is now a pure pinch $\pi t$.
One must still control the upper endpoint of $t$. Its pinch
lifts through 37, so by naturality of the connecting homomorphism
the obstruction of $t$ on $[36,37]$ is a double there. Every
such double is zero or $Y_{37}[128]$ by the
[two-layer calculation](../74-theory/cuts.md#two-kinds-of-temporary-doubles).
Thus $t$ or $t-v$ lifts through 37. Apply the
[full image calculation](joint24.md#the-full-image-from-30)
to obtain (4).

### The first two layers of the Moore filtration

In fact $F^{30}C/F^{31}C$ has basis $z,\pi w$. To see the
upper bound, start with an arbitrary representative on $[30,35]$.
The tests through 33 leave $3,16$ at $Y_{30}$
by [the first four rows](../73-doubles/#coordinates-through-36).
Remove these by $z$ and the Moore correction on $X_{28}[4]$.
Then remove the bottom at 31 exactly as for (3), allowing $m_1$.
The residual top at 30 belongs to $\langle3,4,16,32,64\rangle$.
Use $\pi w$ for 3 and the same four pinches as in (3) for the rest.
For the lower bound the bottom separates $z$, and $\pi w$ is
already nonzero through 30 by the
[coevaluation argument](quotient23.md#the-unrestricted-orders)
which uses only a null through 30.

Consequently $F^{30}C/F^{32}C$ is elementary of dimension four.
Its generators are $z,\pi w,m_1,m_2$. Doubling the last pair in
$C$ gives the four involutions in (4).

## Replay

Run from the repository root with assertions enabled.

    python3 -B math/75-h/dr.py

The checker tests the relative Moore and right columns and projects the 105 current
rows, allowing both values of the rank of $2Q$ when the stated
bounds permit them. No occurrence in this projection asserts
geometric realization.

Here are the numbers of distinct pairs by both ranks, allowing
the extra choice $k=\dim 2Q$ with
$\epsilon\le k\le i_{34}$ and $1-S_{30}\le A_{30}+A_{32}-S_{18}-k\le1$
as in the [quotient calculation](quotient23.md). The unions count
a pair only once.

| $r$ versus $d$ | 0 | 1 | 2 | 3 | 4 | Union |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 2 | 2 | 2 | 0 | 0 | 6 |
| 1 | 0 | 5 | 5 | 5 | 0 | 11 |
| 2 | 0 | 0 | 7 | 7 | 7 | 15 |
| Union | 2 | 5 | 7 | 7 | 7 | 20 |

For example, proving $r\le1$ would leave 13 pairs, while $d\le3$
would leave 16. Neither bound has been imposed.
