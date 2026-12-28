# The fifth differential from filtration 12

Use the ordinary and signed hypotheses of [§37](../37-orderfour/)
and [§45](../45-no15/). Write $Y,X,Z,W$ for the layers in stems
199 through 202. Let $p=p_{2409}$ and $q=p_{2499}$ be the third
coefficients from $Z_{15}[2]$ to $X_{18}[8]$ and from $W_{14}[2]$
to $Z_{17}[4]$, respectively. On page five we have
$$
            [2+4]\,d_5 X_{12}[2]=p+q=1
               \quad\text{in the test on }Y_{17}.
$$
Here $[2+4]$ on an output adds the two indicated coordinates modulo two.
The [first Moore comparison](README.md) proves $p=0$. The
[additional columns](moore190.md) identify $q$ with $e$, and
[the double Moore calculation](w12.md) proves $e=1$.

## Computing the test

The specified symbol lifts through 16 and is nonzero on page five
by [§37](../37-orderfour/). On the obstruction at 17 the
[sum of bits 2 and 4](../49-targets/#grades-15-through-19) kills
every change of lift starting at grade 13. In particular the test
descends modulo all earlier boundaries.

Project to the downward closure of the two output cells. Within
this diagram lift in the upward closure of the indicated input.
The [order calculation](first.hpp) shows that the only intermediate
cells are $X_{14}[4]$ and $X_{14}[64]$. For a two-arrow path,
nonnegative operation degrees already limit the intermediate stem
to 199 or 200, and the height of each interval is two. The
intermediate cells form an antichain. Both have stem 200, so the
lift below the two outputs exists in this restricted diagram.
It gives the same tested obstruction as the restriction of the
original lift, since their difference starts at grade 13.

Use the [two-null evaluation](../23-prime2-compression/compression.md#spherical-evaluation)
on the resulting three levels. The two scalar exits from each
intermediate cell both equal one. After folding the two outputs
by the test, the left factor through each intermediate has zero
reduction. Its section contributes zero by right linearity, as for
the first group of intermediates in §23. There is no intermediate
of stem 199 that could give a carry from a scalar first factor.
The result is therefore the sum of the two scalar pair entries
in placement zero. The [signed rows](first.hpp) reduce this sum to
$p+q$. This proves the claimed differential.

## Counting the loss

There are two directions at 12 and the [involution with symbol 3](../prime2-dec20/jump15.md#proof)
survives. Hence $z_{12}=1$ and $m_{12,14}=0$ by the
[first double equation](../../data/baseline_787/transfer/jumps.py).
The new rank lands at grade 17, before either primary test at 29
or 30. All [fifteen previously reserved ranks](../56-reserve/)
start strictly after 12, so this one is independent. Consequently
$$
  (c_{29}+i_{29}-1)+(c_{30}+i_{30}-1)
       \le \sum_{s=12}^{27} z_s-16.
$$
The [integer checker](../../data/bounds_current.py) adds these two
constraints and verifies the [eight certificates](../../data/duals_moore.json).
The result is
$$
   0\le b\le6,\qquad
   \max(21-b,16)\le a\le\min(34-b,36-2b,41-3b).
$$
This removes 12 of the previous 98 pairs. The 86 remaining pairs
include all 14 previous possibilities with $b=0$. The
[grade-14 normalization](../59-mask68/) removes two more.
