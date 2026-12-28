# The third incoming direction at grade 19

Under the hypotheses on the signed tower, products and convergence
of [§61](../61-unit32/) and [§69](../69-incoming/), we obtain
$$
                  \boxed{i_{19}=3,\qquad c_{19}=0.}
$$
Thus no nonzero double first appears at 19. This localizes the
additional rank of §69. It leaves the projected list at 49 pairs.
Write $Y,X,Z,W,V$ for stems 199 through 203. Brackets on inputs
indicate binary masks.

## A lift through 18

Use the signed coordinates of §69. Start in stem 201 with the inputs
$$
                 Z_{13}[40],\qquad Z_{14}[8],\qquad Z_{15}[1].
$$
In particular we use both units 8 and 32 at 13. The
[check](check.hpp) verifies that the four cells form an antichain.
Every cell in stem 200 reached from them through 18 is a direct
successor. These successors form a second antichain. The scalar sum
on each of them is zero. Thus we get a lift $z$ through 18 in
the upward closure of the inputs by the
[direct lift argument](../60-incoming32/#direct-columns-and-partial-lifts).
In particular its restriction through 15 is supported in this
closure.

The obstruction at 19 represents zero in the absolute tower, so
it lies in $\langle2,4,8\rangle$ by [§44](../44-doubling/sigma12.md).
Suppose bit 8 vanishes. Use the [third columns at 19 and
20](../55-joint21/#applying-the-same-normalization-to-a-half).
The inputs $Z_{16}[1,16]$ can remove the whole obstruction at 19.
The obstruction at 20 must now lie on 8 and the third column of
$Z_{17}[2]$ removes it. This gives a lift through 20 without changing
the restriction of $z$ through 15.

## A test after multiplying by eta

The product $z\eta$ would then lift through 21. Indeed the
obstruction on the single layer at 21 is killed by precomposition
with $\eta$, which induces zero in mod-two cohomology.

Choose the zero auxiliary inputs in stem 203 through 14 when
reading this product on the cone of $\eta$. The obstruction at
14 vanishes. The following are the coordinates of the resulting
product starting at 15. For the last three columns we read individual
bits.

| Product | $W_{15}$ | $W_{16}[1]$ | $W_{16}[8]$ | $W_{17}[1]$ |
|---|---:|---:|---:|---:|
| $z\eta$ | 32 | 0 | 1 | 0 |
| First $\nu$ product of §61 | 32 | 0 | 1 | 1 |
| Second $\nu$ product of §61 | 0 | 0 | 0 | 0 |

For the first row the four inputs contribute by $Sq^2$. No
successor in stem 201 of a chosen input through 15 precedes any
test. All additional inputs at 16 and auxiliary corrections from 15
on give zero. The contributing intervals are direct or empty, and
the tested cells form an antichain. In particular there is no lower
cell of stem 202 from grade 15 on preceding a higher test. These
coordinates therefore add on the relative interval starting at 15,
by the [projection argument of §61](../61-unit32/#why-this-extension-cannot-go-through-20).
The two comparison products there use the ordinary lifts of
[§54](../54-grade23/lifts.md) through 20 and also lift through 21.
The checker repeats both constructions and reads the individual
last bits in the same coordinates.

Subtract the first comparison product. This clears grade 15
and the two indicated bits at 16. The second differential to
$Z_{18}[64]$ reads the sum of bits 1, 2 and 4 at 16. Hence the
remaining symbol is 0 or 6. The second comparison product starts
with 6 at 16, so we may subtract it to clear 16 as well. We are
left with a lift from grade 17 through 21 whose symbol has bit 1
set. This contradicts the [test at $Z_{21}[2]$](../61-unit32/#why-this-extension-cannot-go-through-20),
which reads that bit alone, allowing every subsequent correction.
This last necessary condition on an initial symbol is independent
of the choice of higher coordinates.

It follows that the constructed lift has bit 8 set in its obstruction
at 19. This gives an incoming direction independent of the two
third images. The bound $i_{19}+c_{19}\le3$ proves both assertions.

## Replay

    python3 -B math/72-incoming19/replay.py

The [driver](replay.py) uses the same untransformed primary input,
charts, comparisons and widths as [§69](../69-incoming/), with
that driver's optional reconstruction arguments. The final test
from 17 to 21 can be replayed separately with
`python3 -B math/61-unit32/replay.py`.
