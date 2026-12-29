# The upper obstruction of the pinched summand

Use the notation and hypotheses of [the simultaneous lift](../74-global/lift.md)
and the [image groups of §66](../66-hidden19/#retaining-three-layers).
In the stable tower write $L[a,b]$ for the relative layers from $a$
through $b$. Write $P$ for the Moore source, with pinch $p$.
The bottom and top cells are in degrees 198 and 199 before comparison
and in degrees 194 and 195 afterwards.

For $z\in\pi_{195}L[10,15]$ let $o(z)$ be the coefficient of 1024
in its connecting image in $M(194,16)$. A class starting later
can be used here by adjoining the earlier layers. Use the ordinary
lift $y$ of $Y_{12}[1]$ through 15 with zero further inputs from
the simultaneous lift. Let $z$ be any lift through 15 of its comparison
retained through 13, so $z$ represents $By$ in $Q(10;11,13;14)$.
The existence of such a lift is shown in
[the first restriction](b14.md#the-finite-comparison).
Let $v$ be the summand pulled back along the pinch in
[the simultaneous lift](../74-global/lift.md#the-part-coming-from-the-pinch),
before changing its initial symbols. Then
$$
                         o(v)=o(z).
$$

## Comparison through 13

Choose the ordinary Moore-source input $m$ through 15 as the sum
$p^*y+t^P$, where $t^P$ starts at 14 with bottom $t=T_{14}[16]$
and zero top. This is the input of the simultaneous lift. The scalar
and $Sq^1$ columns of $t$ to 15 vanish, so $t^P$ exists separately.
The two inputs $t,y$ are incomparable in the signed tower. In
particular the coextension product through 15 can also be computed
by adding the two separate products.

Take this sum in $Q(11;12,14;15;P)$ and apply $B$. The summand
$t^P$ comes from $Q(13;14,14;15;P)$. Its image therefore comes
from $Q(12;13,13;14;P)$, where it is computed by the primary
comparison on the two cells. The scalar and $Sq^1$ columns of
$T_{14}[16]$ give the following representative at 13, for some
$\epsilon,\delta\in\mathbb F_2$,
$$
        \big(M(194,13)[512\epsilon],\ M(195,13)[32\delta]\big).
$$
Any first boundary in this description vanishes on adjoining
layer 12. The bottom is the initial symbol of $Bt$ by restriction,
since there is no first boundary on the sphere source.

Write $\widehat b$ for the extension of $b=Bt$ with zero top inputs
in [the bottom correction](../74-global/lift.md#the-bottom-correction).
It starts at grade 13 with precisely the same bottom and zero top.
The simultaneous lift $m'$ agrees with $Bm$ through 13 after
adjoining layers down to 10, and $m'=\widehat b+p^*v$ through 15.
Consequently
$$
       p^*(v-z)\big|_{[10,13]}=
       \operatorname{im}\big(0,\ M(195,13)[32\delta]\big)
                      \quad\text{in }[P,L[10,13]] .
$$
This identity keeps the pinch on both summands. No cancellation
of $p^*$ on the interval is needed.

## Testing the next obstruction

Represent $p^*(v-z)$ through 15 starting at 13 with the indicated
pair of symbols. Indeed it is zero through 12, so it lifts off
$[10,12]$. The difference at 13 between any such lift and the
specified pair vanishes upon adjoining $[10,12]$. By exactness it
is connecting from $[\Sigma P,L[10,12]]$. Subtract that connecting
class through 15 to obtain the prescribed pair.

The only possible initial input is thus the upper unit
$M(195,13)[32]$. All corrections at 14 and 15 on both cells are
allowed. The intervals to the upper output $M(194,16)[1024]$
are empty from that initial unit and from all of
$$
          M(194,14),\ M(194,15),\ M(195,14),\ M(195,15).
$$
Hence the upper obstruction has coefficient zero there. By
naturality of the connecting map this obstruction is the pullback
along the desuspended pinch of the obstruction of $v-z$. On the
single output layer the pinch inserts the latter class in the upper
cell. Its coefficient is $o(v)-o(z)$, proving the equality.

## Identification with the coefficient of the product

Let $t'$ be the coefficient in the two-grade prescription
$(8t',2u)$ of [the lift](../74-global/lift.md#the-part-coming-from-the-pinch).
Then
$$
                         t'=o(v)=o(z).
$$

First use [the removal of the first two grades](b14.md#removing-the-first-two-grades)
on $v$. The possible unit $M(195,11)[4]$ is removed by subtracting
the bottom inclusion of a sphere class through 15. Its obstruction
at 16 is a bottom image and has bit 1024 zero, since that unit of
$M(194,16)$ has top label 64. More explicitly, the connecting test
on a sphere source takes
$$
          Q(10;11,14;15)\longrightarrow Q(15;16,16;17).
$$
It uses a representative through 15 and its obstruction at 16.
Changing the last lift adds a first boundary, zero in the minimal
sphere-source towers. The map commutes with bottom inclusion by
naturality, so the asserted restriction follows on the primary
output. This only uses the sphere lift through 15. The same argument
works for the later correction on $M(195,13)[4]$.

Next remove $M(195,12)[16]$ by the
[class constructed from $\Delta^2 c_1$](../74-global/delta67.md).
It lifts through 16, so its obstruction vanishes. The removals at
11 and 12 preserve the right $\eta$ product through 15 in the indicated
intervals. The resulting representative starts at grade 12.
Apply the tests at 15 of [the first restriction](b14.md#removing-the-first-two-grades)
to this representative. They exclude 1 and 8 at grade 12 and
64 at grade 13. The remaining scalar entries at the tested
output are as follows.

| Input grade in stem 195 | Units | Entries at $M(194,16)[1024]$ |
|---:|---|---|
| 12 | 2, 4, 32 | 0, 0, 0 |
| 13 | 1, 2, 4, 8, 16, 32 | 0, 0, 0, 1, 1, 0 |
| 14 and 15 | all | 0 |

These are direct or empty intervals. The contributing input grades
are incomparable on the test, as in [the product calculation](b14.md#the-right-product).
By that calculation the unit 8 at grade 13 would contribute the
coefficient of 64 at $M(196,14)$. This coefficient is zero by
the lift of $Bx$ through 19. The extension $\widehat b$ only
contributes at 15, and the exclusion allows every correction there.
Thus the table reads precisely the coefficient of 16 at grade 13.
The right product sends this coefficient to bit 8 at $M(196,14)$.
Removing the other possible product bit 16 by the correction on
$M(195,13)[4]$ does not change either test. This proves the identity.

In particular $o(z)=0$ from [the comparison of the connecting
class](../74-global/bridge.md) gives $t'=0$. The resulting rank
implication is given in [the rank calculation](../74-global/rank-one.md).

The [comparison replay](../74-global/lift.py) checks the two
comparison columns. Its [signed tests](../74-global/lift.hpp)
check the ordinary input and the obstruction columns.
