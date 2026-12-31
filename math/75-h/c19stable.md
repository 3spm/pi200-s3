# A five-sphere source in filtration 19

Use the hypotheses and notation of [the reduction at 20](c20stable.md).
Write $T,Y,X,Z$ for the ordinary three-sphere layers in degrees
198 through 201. Use the original coordinates.

Take a degree-201 class $z$ on $C[19,30]$. Subtract a specified
connecting class as below, so $y=\phi z$ begins at 20 with symbol
zero or 4. This adjustment leaves the image of $z$ on $C[16,30]$
unchanged. Then $(\sigma z)_{19}=0$. Consequently
the same conclusion as at 20 holds without any extra symbol.
On $L[16,22]$ the class $\sigma z$ is represented from 21 by
zero or the single unit 16, and its restriction is determined
by this choice.

## The first symbol

By the [connecting calculation](v23.md#the-connecting-symbol)
$y$ lifts off 19 and through 31. The [raw bound](adj199.md#the-image-under-the-right-hopf-product)
at $Y_{20}$ leaves units 1 and 4, already by the second columns.
For bit 1 use $X_{18}[4]$. Its $J$ image is zero and its second
differential is $Y_{20}[1]$ by the [primary check](c19primary.py).
Choose a preimage under $\phi$ on page two at $C(202,17)$, and
fix its lift through 18. Subtract the connecting class of this
lift when bit 1 occurs. Its symbol at 19 is the second differential,
and $\phi$ commutes with this differential by the cited comparison.
The adjustment of the symbol at 19 is additive. The connecting
class extends over the tail and preserves any prescribed later
obstruction.

Write $y_{20}=4a$. On page two
$$
        z_{19}=aE^2 Y_{19}[16]+H\zeta,\qquad \zeta\in Z_{20}.
$$
Indeed $\phi E^2=h_0$ there, with $h_0Y_{19}[16]=Y_{20}[4]$,
so this follows by algebraic EHP. The [weight-two comparison](../74-theory/power.md)
gives $q E^2=cJ$, zero on this unit. The image $qz$
on $B'[20,31]$ corresponds on $Q(19;20,30;31)$ to an ordinary
class with initial symbol $R\zeta$. By
[the three losses at 20](../57-moore/survival.md)
the only possible nonzero symbol through 27 is 8, represented
by [the connecting lift](../55-joint21/#applying-the-same-normalization-to-a-half).
The [primary columns](../29-prime2-filtration25/) of $R$ on
$Z_{20}$ are $3,1,2,0,12,0$. Their span does not contain 8,
so $\zeta$ belongs to the kernel $\langle7,8,32\rangle$.
The primary check gives zero stabilization on $Y_{19}[16]$
and the [wider comparison](c19hopf.py) gives the six stable Hopf
columns on $Z_{20}$ as
$$
                      16,0,16,0,16,0 .
$$
They give zero on the three generators. Thus $\sigma z$ can be
taken from 20.

## The shifted double one layer farther

On $[19,21]$ the double of $\sigma z$
equals $\pm\sigma U y$ by [the power formula](../74-theory/power.md).
The two terminal coordinates $4,16$ of this expression are zero.
Here they are well defined since $d_2 S(197,19)$ maps into
$\langle8\rangle$ by [the stable double test](adjhopf24.md#the-stable-double).

To see this, let $t$ be a lift of $T_{19}[4]$ through 21 by
the vanishing second column. In the [relative image notation](../66-hidden19/#retaining-three-layers)
use
$$
       Q(18;19,20;21)\xrightarrow{e}Q(19;20,21;22).
$$
The initial symbol of $et$ is $Y_{20}[4]$. Thus $y-aet$ is
represented from 21 through the tested interval. Its stabilized
image under $U$ misses both coordinates, since $U$ acts as the
identity on layers and the primary stabilization on $Y_{21}$
misses them. On the other hand $\sigma U(et)=e\sigma U t$ by
naturality in the suspended parameter. The initial symbol of
$\sigma U t$ at 19 vanishes by the primary check. Choose a
representative starting at 20. Its right product through 21 is
zero since the primary columns $h_1:S(195,20)\to S(196,21)$
all vanish. A first-boundary adjustment at 19 does not change
this product, since a connecting change from the single layer
at 18 is killed by $e$.

Now take $\sigma z$ from 20. Its primary doubling columns into
the two indicated units exclude bits 1 and 8 at 20. All the
remaining removals through 22 are exactly as in
[the reduction at 20](c20stable.md#removing-the-stable-symbols).
They preserve the full restriction through $[16,22]$, and lift
over any further tail, as required.

## Replay

Use the signed checks linked above and run

    python3 -B math/75-h/c19primary.py
    python3 -B math/75-h/c19hopf.py

The wider comparison uses [the same primary equations](../74-theory/j34.py)
with no gauge conditions and degree bound 21. It uses the
Lin resolution through stem 198. The three-sphere input through
operation degree 12 uses the comparison of §60. The extra squares
up to degree 21 use §71 and §70 in the common strip from 180
through 203, at output grades 12 through 23. The input grade
for each such square and all intermediate cells are within the
strip. The checker verifies agreement on the overlapping primary
columns.
