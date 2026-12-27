# The lift of W15[16] through grade 25

Write T,Y,X,Z,W for stems 198 through 202. There is a relative
lift in W through 25 starting with 16 in grade 15, with the
following restrictions on the next two symbols. In grade 16
the mask is 6. In grade 17 the coefficients on bits 1 and 2
sum to one and bit 4 is absent. One may subtract the lift of
W16[6] to make the grade 16 symbol zero without changing either
test in grade 17.

We construct it as an η product of a lift from Z13[32].
For the latter, use the **first** η product, on X12[2],
before extending beyond grade 15. The argument does not require
X12[2] itself to survive.

## Normalizing the boundary

The second column of X12[2] vanishes and [§37](../37-orderfour/)
gives zero third and fourth differentials. Choose a lift x
through grade 16 with that initial symbol. Its connecting
image y starts in Y17 and extends through 26. The early checks
below use [wearly.hpp](wearly.hpp), in the signed window of §45.

Read the first two grades of the connecting image. All intervals
between cells of stem 199 in grades 17 and 18 are empty. Thus
the two grades being read are incomparable in the order. On the
four tests Y17[1], Y18[1,2,4], every interval from an allowed
stem-200 input is direct or empty and its scalar entry is zero.
Consequently all four coordinates vanish. Use the restriction to
the downward closure of the tests, with the testing outputs
removed before taking the connecting image. This gives the
literal coordinates of the two-layer image by the projection
argument of [§42](../42-two-obstructions/).

The following three modifications of x lift through grade 16,
with columns on Y17[2], Y17[8], Y18[16] as shown.

| Inputs | Y17[2] | Y17[8] | Y18[16] |
|---|---:|---:|---:|
| X13[8] + X14[4] | 0 | * | 1 |
| X14[2] | 1 | 0 | 0 |
| X15[1] | 0 | 1 | 0 |

Indeed these inputs are an antichain. Through grade 16 their
only nonzero scalar entries are the matching ones to Y16[256]
from the two inputs of the first row. All intervals to those
earlier obstructions are direct or empty. The same holds for
the selected outputs except for the starred entry, whose value
is immaterial. Choose a lift through 16 in the upward closure of
each input antichain. A later stem-200 coordinate in this closure
cannot intervene in any of the direct intervals. The possible earlier obstruction Y16[256]
is incomparable with the tested outputs. Thus direct projection
gives the displayed entries. The table permits all three
coordinates to be set to zero.

## Compatibility of the two projections

The choices so far give $y_{17}\in\langle4\rangle$ and
$y_{18}\in\langle8,32,64\rangle$. Only the second coordinate of
this pair could depend on the splitting used in the two windows.
In both windows [the same check](bridge.hpp) gives three facts.

* The primary arrow from $Y_{16}[32]$ to the grade-17 stem-199
  summands is exactly $Sq^1$ on bit 4.
* No grade-17 stem-199 summand has a primary arrow to $Y_{18}$.
* The direct entries from $Y_{16}[32]$ to $Y_{18}$ vanish.

Work in the common finite stable replacement on grades 16 to 18.
Let $B$ be the pullback of the two-layer interval $[17,18]$ to
the grade-17 summands of stem at least 199. The class $y$ lifts
uniquely to a class in $\pi_{199}B$, since the omitted factors
have lower stem. Write $A=\Sigma^{199}H\mathbb F_2$ for the summand
$Y_{16}[32]$. Its connecting map lifts uniquely up to homotopy to
$\partial_A:A\to\Sigma B$. Indeed its primary component to the
omitted factors is zero by minimality and degree, and the possible
differences of nulls have negative degree.

Each grade-18 stem-199 projection extends to a map $r_j:B\to A$,
since no primary arrow from the retained grade-17 factors reaches
it. The choices made in both runs satisfy
$(\Sigma r_j)\partial_A=0$ by the direct-entry test. Their
difference factors through grade 17, where it is a scalar row on
the stem-199 summands. Composing the difference with $\partial_A$
after suspension gives its bit-4 coefficient times $Sq^1$. That
coefficient must therefore vanish. In particular the two readings
of $r_j(y)$ agree whenever $y_{17}\in\langle4\rangle$. This is the
only compatibility of splittings used here.

The [late test](wlate.hpp) at T21[2] on y now reads only Y18[8]. This coordinate therefore
vanishes too. We have arranged
$$
     y_{17}\in\langle4\rangle,\qquad
     y_{18}\in\langle32,64\rangle .
$$

## The η product of the boundary

View y as zero at 16. We show that η y is zero in the interval
[16,23]. Equivalently extend the specified y over the cone of
η through grade 23. The bottom of this source has degree 199
and its top degree 201. The top correction coordinates are in Z,
and its obstruction is in X. On direct intervals the effect of a
bottom coordinate on a top obstruction is the Sq² coefficient,
since this square takes the bottom class to the top one. The
effect from a top coordinate is the scalar coefficient.

Through 18 the product vanishes. Through 19 its only possible
symbol is X19[4]. Indeed the entry from Y17[4] to every
stem-200 cell through 19 is absent and the primary η columns on
Y18[32,64] are 0 and 4. Cancel this symbol by the pinch of
a lift on Z16[16] using the third column of [§31](../31-prime2-degree73/).
No other top coordinate at 16 is needed.

The joint tests below use y through 26, together with the
successive top corrections through 22 whenever these have been
constructed. Write a,b for the coordinates of y on Y17[4],
Y18[32], and u,v,w for those on Y19[1,4,16]. Write d for the
coordinate on Y20[2], f for Y22[4], and h for the top coordinate
on Z17[2]. The [late checker](wlate.hpp) gives

| Test | Value |
|---|---|
| T21[4] | v+w |
| T22[4] | a+b+d |
| T23[4] | v+w+d |
| T23[8] | u+v+d |
| T26[16] | f + p(a+b) + q d + r(u+v) + s(v+w) |
| X20[8] | u+w+h |
| X21[16] + X21[32] | 0 |
| X23[8] | h+f |

The four coefficients p,q,r,s need not be chosen. In particular
the three T26[16] coefficients on Y19[1,4,16] sum to zero.
Both the output set and the contributing inputs are antichains
and every interval across them is direct or empty. Apply the
common-correction argument of §42. The T tests concern the
prescribed bottom y, which is defined through 26 even while the
cone extension is partial. Its coordinates agree with those
used in the X tests by restriction of the same bottom. At each
stage one can prescribe this bottom since any correction in a
single layer extends across the cone of η, whose attaching map
has zero effect on ordinary cohomology.

The first five rows vanish. They give
$$
      u=v=w,\quad d=0,\quad a=b,\quad f=0 .
$$
Thus a lift over the cone can be continued through 20.
Indeed its top obstruction represents the absolute zero class
by naturality of the connecting image, as η y is the boundary
of η x. The raw cycle space at X20 is contained in the line 8
by [§28](../28-prime2-mask9/) and [§42](../42-two-obstructions/). This line can be canceled
by the third column of Z17[2]. The stated row now gives h=0.

At 21 every representative of zero has bit 1 zero by
[§50](../50-grade21/). In the third kernel the two tests bit 1
and the sum of bits 16,32 leave only 8. This fails to lift by [§42](../42-two-obstructions/).
Thus the next obstruction is zero. At 22 the only possible raw
cycle is 4, canceled by the third column of Z19[1] by
[§44](../44-doubling/through28.md). At 23 bit 8 vanishes by
the last row. The third kernel there is spanned by 2,16,12,
so the obstruction is in the span of 2 and 16. Both are third
images from Z20. Cancel them. This proves the assertion about
η y.

## Reading the two products

By naturality for the change of cut, the image of η y in
[16,23] is the boundary of the restriction of η x through 15.
The adjustments on the cone top start at 16 and leave this restriction
unchanged. Thus exactness gives a lift z of η x through grade 23,
retaining its values through 15. The product
starts on Z13[32] by the primary column on X12[2]. The direct Sq² entries from X12[2],
the primary columns from X13 and the scalar entries from W12
together have support contained in bits 32 and 64 of Z14.
Neither of the other tests requires distinguishing the contributions
within this plane. Its grade-15 bit 1 is zero since this is
the only remaining predecessor of X17[2], with scalar entry one.

The η product of z extends through 25. Its obstruction through 25
is obtained from the obstruction of z in grades 24 and 25.
The product raises filtration by one, and all primary columns on
X24 vanish. Thus the resulting obstruction vanishes. This uses
the two-layer naturality of the product as in §50.

It remains to read the indicated low coordinates of η z. The
primary η action on Z13[32] is zero. Choose its null through 14
with no auxiliary degree-203 inputs there, possible since no
W14 cell lies above Z13[32]. Project to the W15, W16 and
W17[1,2,4] tests of [the early checker](wearly.hpp). These outputs are incomparable.
From all allowed positions in Z as above, together with arbitrary
later corrections in degree 203, the contributing inputs are
incomparable and each interval direct. On the indicated tests
only the Z13[32] input contributes. Its Sq² coefficients give
16 and 6 at the first two grades, and the sum and the single
test at grade 17 are one and zero respectively. This proves the
claimed lift.
