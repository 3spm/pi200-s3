# A right preimage of the terminal class and its left product

Use the [relative lifts](eta36.md), the [finite cuts](../74-theory/cuts.md)
and the [left product criterion](early_boundary.md). Let $e$ be
right composition by the suspended Hopf map and $J$ the shifted
left product. We use ordinary inclusive intervals $P[a,b]$, with
comparisons through [relative image groups](../66-hidden19/#retaining-three-layers)
when needed. Then there exists a class $y$ of degree 199 on
$P[31,35]$ whose initial symbol is $Y_{31}[3]$ and which satisfies
$$
      \boxed{ey=v\quad\text{in }\pi_{200}P[31,35],\qquad
             Jy=2a_4+u\quad\text{absolutely through }35.}      \tag{1}
$$
The two equations use the same input in $I_{34}(199)$ on passing
to absolute stages. In particular
$$
            v\in e(F^{31}I_{34}(199)),\qquad
            v\notin e(F^{32}I_{34}(199)).                       \tag{2}
$$
The restriction of $y$ through 31 has no absolute lift through 36.
No vanishing of the pullback of $v$ to the Moore source is inferred
from membership in the right image.

## The right product

Start with the [lift of $Y_{31}[3]$](eta36.md#the-lifts-in-1).
Its obstruction $r$ at $T_{36}$ has bit 8 set by the
[through-36 test](../73-doubles/#coordinates-through-36).
It is a raw final cycle, so bits 64 and 128 are also set by
[the raw bound](eta36.md#two-small-spaces-of-obstructions).
The primary right product of $r$ is $Y_{37}[128]$. Thus
$$
                        \partial(ey)=Y_{37}[128]               \tag{3}
$$
over $[36,37]$. Indeed the product on the two-layer obstruction
is its primary right column, and a change at 36 gives no first
scalar in ordinary coordinates. Equivalently use the
[one-step rule](right.md#filtration-shift-and-the-last-obstruction).
For any $y$ starting at 32 or later, in contrast, the same test
makes bit 8 of its obstruction zero and hence (3) zero. The
[terminal obstruction](../74-theory/cuts.md#two-kinds-of-temporary-doubles)
of $v$ is 128, proving the exclusion in (2).

By the [three-layer composition test](../52-high/#a-boundary-at-32-forces-one-at-34)
the product $ey$ starts at 34. Its primary column at 32 is zero,
the two secondary columns at 33 both equal 32 by the
[direct check](eta36.md#the-lifts-in-1), and the primary columns
out of 32 vanish. The product lifts through 36, so its symbol at
34 is in $\langle1,12,6\rangle$. Subtract the connecting classes
from $Z_{32}$ for $1,12$, invisible on $[31,35]$. Remove 6 if
needed by subtracting the right product of the
[lift of $Y_{32}[6]$ through 36](eta36.md) from $ey$.
This means changing $y$ by that lift through 35. The correction
to $ey$ lifts through 37, so (3) remains unchanged.

The resulting product is supported at $X_{35}$. The second
columns there imply that its symbol differs from 21 by a
combination of $2,8,64,32$. The first three are second images
from $Z_{33}$ and vanish in the interval. To remove 32 adjust
$y$ by a lift of $Y_{33}[32]$ through 35. The second column on
this unit is zero, the primary right column vanishes and the
secondary right column is $X_{35}[32]$ by the same direct check.
Use zero on the intermediate bottom layer for the lift, or
remove any primary addition of 64 by the indicated second images.
This proves the first equality of (1).

A lift of $y|_{31}$ absolutely through 36 would give a relative
representative starting at 31 and lifting through 36. Its symbol
can differ by an incoming boundary, but no such boundary has
bit 1 by [§62](../62-lambda/). The
[through-36 test](../73-doubles/#coordinates-through-36)
again gives bit 8 nonzero on its obstruction at 36, a contradiction.

## Matching the left product

Take $y'$ from the [simultaneous lift at 29](eta36.md#simultaneous-products-from-29)
and make the normalization in the
[comparison of the two products](../74-theory/a29.md#retaining-the-correction)
before using $y'$. This subtracts the necessary multiples of
$R(X_{30}[3])$ and the connecting class from $X_{28}[4]$. Their
left images lift through the tail and vanish absolutely, and
the two subtractions miss bit 1 at 31. In particular the
normalized left product still lifts through 37 and agrees with
$u$ absolutely through 34. Consider
$$
                         b=Jy-2a_4-Jy'.
$$
This difference is taken first in the image on $[29,35]$ of
$[30,36]$. The products are defined there by retaining their
inputs in $Q(28;29,34;35)$. Its Hopf image is zero on $[28,34]$.
For the left products this is the finite exact sequence on fibres.
For $2a_4$ use [the relative sign argument](v.md#stable-image-and-the-relative-comparison)
without stabilization. On the accelerated interval $[29,35]$
one may represent the shifted double by the unshifted double of
the original lift there.

We verify that $b$ starts at 33 after adjoining 29, keeping the
lower endpoint. Retain the class $b_0$ on $[29,32]$ given by
the connecting lift of $Z_{28}[8]$ in the
[comparison of the two products](../74-theory/a29.md#retaining-the-correction).
That calculation puts $Jy'=b_0$ through 32 on this interval.
The [partial double calculation](../52-middle/#removing-the-boundary-and-allowing-all-corrections)
shows that $2a_4-b_0$ starts at 32 on the same interval, with
test $[5]=1$. Indeed the matching of the two symbols 64 at 30
uses the very same boundary, and the argument for the corrections
uses only layers from 30 onward. The sign of $b_0$ is immaterial
here. The double of any representative of $Z_{28}[8]$ through
29 has a representative on 29 whose connecting image
vanishes on $[29,32]$.

By [the left columns](../73-doubles/#finishing-the-comparison)
$Jy$ has initial symbol $X_{32}[12]$, also with $[5]=1$.
The difference at 32 lifts through 34, and the kernel of this
test in the second kernel is exhausted by boundaries from 29
and 30 by [§52](../52-middle/#passing-to-the-grade-model).
This proves the stated vanishing through 32. The calculation
uses $Q(29;30,32;34)$, precisely the relative image group in
the left product comparison.

Starting at 33, the two third losses are excluded since $b$
lifts through 36. The remaining directions $8,32,64$ are removed
by the [connecting lifts from 29 and 31](../74-theory/a29.md#retaining-the-correction).
Use the ordinary representative lifting through 36. At 34 remove
$1,12$ by the second boundaries from 32. A remaining symbol 6
would make $H X_{34}[6]$ vanish on the five-sphere interval
$[28,33]$, since the Hopf image of $b$ is zero there. This is
impossible by [fifth-page survival](../74-theory/j34.md). Thus
$b$ starts at 35. In this last test take the image of $[34,36]$
in $[29,34]$ and then apply $H$. The change of lower endpoint
to 29 preserves all the removals used above.

Absolutely $b$ is consequently in $K\cap JI_{34}(199)$. By
[the terminal calculation](early_boundary.md#the-relevant-quotient)
it belongs to the span of $4,32,v$. Its obstruction over $[36,37]$
misses bit 128. Indeed $Jy'$ lifts through 37, $2a_4$ has
obstruction 128, and the obstruction of $Jy$ is $Jr$ with bit
128 set by [the primary columns](eta36.md#two-small-spaces-of-obstructions).
Only $v$ in this list has that bit. Consequently $b$ lies in
the span of $4,32$. The absolute product $Jy'$ agrees with $u$
modulo 32 by [the left product criterion](early_boundary.md).
Finally adjust $y$ by terminal inputs $Y_{34}[2],Y_{34}[16]$.
Their [left products](../74-theory/finite.md#rank-consequences-for-degree-200)
span $4,32$ modulo second images, and their [primary right products](early_boundary.py) vanish. They lift
through 35 by minimality. This proves (1).

## An absolute intersection test

Let $P=I_{34}(199)$, and $Q$ be the image of degree 200
through 35 in degree 200 through 34, namely $I_{34}(200)$.
Equations (1) give
$$
  v\in 2A_{35}(200)\quad\Longleftrightarrow\quad
                   y|_{34}\in RQ+\ker(e:P\to I_{35}(200)).
$$
This follows from $eR=2$ on the image groups
[with the endpoint shifts](../74-theory/matching.md#products-on-the-image-groups).
The entire coset in this test matters. If $p=0$, then $Jy$
already has a nonzero test $[5]$ through 32, whereas $ey$ is
zero there. Thus a proof that $JR=eR$ on these finite images
would exclude $y$ itself from $RQ$ in that case. It would not
by itself decide the intersection with the coset.
