# Excluding a five-sphere source from 21

Use the [finite EHP sequence](../74-theory/finite.md), the
[marked fibre comparison](mixed_scalar.md) and the signed hypotheses
of [the stable test](v.md). Write $B$ for the ordinary three-sphere
tower, $C$ for the five-sphere tower and $L$ for the stable sphere
tower. Intervals include both ends. Put $X_s=U(200,s)$,
$Z_s=U(201,s)$ with the original three-sphere coordinates, and
$v=X_{35}[21]$.

There is **no** degree-201 class on $C[21,33]$ with obstruction
$Hv$ at 34. In particular
$$
                   \boxed{\pi^*v\ne0\text{ on }P[21,35].}
$$
This conclusion holds for either value of the stable ninth
differential on $S(196,25)[2]$.

## The marked endpoint

Write $F=\sigma H$, where $\sigma$ is stabilization. Suppose
$z$ is a degree-201 class on $B[22,28]$ starting with zero or
$Z_{22}[2]$. We prove that its absolute stable image through
25 has a representative **supported at 25, with bit 2 zero**.

Use the fibre $K_j$ of $B_j\to B_{j-2}\xrightarrow{F} L_{j-3}$,
including the five suspensions in the target. A stable cell
$S(n,s)$ has degree $n+4$ and grade $s+3$ in $K$. The stable
block is the subobject and the ordinary block the quotient.
The primary arrows are diagonal. On the second columns the
off-diagonal scalars are the primary comparison $F_0$.

For clarity the connecting homomorphism from quotient to
subobject gives a natural operation on the
[positive-gap images](../66-hidden19/#retaining-three-layers)
$$
 Q_B(21;22,27;28)\longrightarrow Q_L(18;19,25;26)
$$
in degrees 201 and 196. Use a lift on $[22,28]$ and take its
connecting class, landing on $[19,25]$. This class lifts through
26. Indeed its obstruction at 26 is, up to sign, the connecting
image of the obstruction at ordinary grade 29. The connecting
map on a single layer is zero by the splitting. The same splitting
at 28 kills any change of the last layer. Changing the input by
a connecting class from 21 changes the answer by a connecting
class from stable layer 18, by the same naturality. These
statements follow by taking fibres in the two orders, for the
cutoff and for the marked comparison. They apply before and
after the [marked replacements](mixed_scalar.md#the-diagonal-primary-matrix).
Thus the signed calculation of this operation gives the
stabilized Hopf image after adjoining the earlier layers.
The initial symbol on $B$ is preserved, since 21 contributes
only first boundaries at 22.

## Four direct rows

Work in the resulting minimal signed tower. Lift the given
ordinary representative to $K$ one grade at a time, thus
nulling the corresponding stable image. On the first layer
of the lift choose stable input zero at $S(197,19)$. Through
grade 23 the primary matrices are diagonal and there is no
mixed entry. At grade 24 the stable obstruction at $S(196,21)$
vanishes by the primary comparison on $Z_{22}[2]$.

For stable grade 22 the only possible bits are 2 and 8, removed
by the second columns on $S(197,20)[1,8]$. At 23 bits 1 and 4
are absent. Bit 2 is impossible by its second column, since the
stable image lifts through 26. Remove bit 8 by the second
column of $S(197,21)[4]$. All these removals change only the
stable null. Here and below the stable second columns are those
of [the source reduction](v.md#the-next-three-possible-sources).

For the early absences the [checker](hbeta.hpp) tests all
predecessors in the input stems, allowing $Z_{22}[2]$, every
ordinary degree-201 input from 23 and every stable stem-197
input from 20. On this same list of possible inputs use the
following joint table. Its last row is stated before the
Boolean reduction.

| Output | $Z_{22}[2]$ | $Z_{23}[4]$ | $Z_{23}[16]$ |
|---|---:|---:|---:|
| $X_{26}[4]$ | 1 | 1 | 0 |
| $X_{26}[8]$ | 0 | 0 | 1 |
| $S(196,24)[4]$ | 0 | 0 | 1 |
| $S(196,25)[2]$ | 0 | $q$ | 0 |

All other inputs are absent. The contributing inputs and
the four outputs form separate antichains. No tested output
precedes an allowed input, and every interval across is direct
or empty. Thus the [joint projection rule](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
applies to the lift through physical grade 26 and its obstruction
at 27, using the first three outputs. The ordinary rows vanish
because $z$ extends. Hence stable bit 4 at 24 vanishes too. Bit
8 is impossible by its second column, as the image lifts through
26. Clear the other bits $1,2,16$ by the second images from
$S(197,22)$. We can now lift to $K$ through 27, still over the
given ordinary class.

The fourth row applies to the obstruction at physical grade
28. It sees no stable change of the earlier null. We prove below
that $q=0$, so this gives the asserted representative through
stable grade 25. Indeed the ordinary class extends through 28,
and the stable coordinate is precisely the obstruction to
continuing its null. Both coordinates are taken on the split
terminal layer.

## The Boolean check

The mixed scalar $q$ is a direct entry of span five in the
signed solve. Work in the Boolean ring where each label squares
to itself. Expand a label by its pivot if there is one. Otherwise
expand an abbreviation by its defining sum, a product by its
factors and keep the other labels as indeterminates. The labels
strictly decrease in these expansions. For a pivot on a product,
the difference between its pivot expansion and its expansion
as a product of the expanded factors vanishes on every solution.

The expansion of $q$ has 30 terms. It equals the sum of two such
differences, with 4 and 34 terms respectively. The checker finds
the two pivots using the following filters. It verifies equality
by expanding and cancelling square-free monomials.

| Number of factors | Pivot length including leading term | Length of last abbreviated factor |
|---:|---:|---:|
| 3 | 11 | 258 |
| 2 | 28 | 17 |

This proves $q=0$ without selecting any values for the remaining
free parameters.

## From a five-sphere source to the terminal test

Suppose $c$ starts on $C[21,33]$ and has obstruction $Hv$.
By [keeping the null in the EHP lift](at21.md#keeping-the-null-when-lifting-the-five-sphere-class)
there is a degree-201 class on $B[20,28]$ whose absolute Hopf
image agrees with $c$ through 27. Use the [first reduction
at 20](at21.md#reduction-to-one-moore-product). The only
possible initial unit is $Z_{20}[32]$. Subtract the right
$\eta$ product of a lift $t$ of $X_{19}[16]$ through 27 if needed.
This product extends through 28. The reductions at 21 and
22 then give a class $z$ as in the marked endpoint above,
using only connecting changes.

Through stable grade 25 we therefore have absolutely
$$
                   \sigma c = Fz + \eta u,
                 \qquad u=Ft\text{ or }0.
$$
Indeed retain $t$ through 26 as the image of a lift through 27.
The shift of $F$ gives $u$ from 18 through 25 with a lift through
26. Ordinary precomposition by the suspended $\eta$ commutes with
this comparison. The choice of the last layer extending its
product through 28 has no effect through 25.

Apply [the stable right product argument from 18](eta18.md)
with the extra terminal summand $Fz$. Here are the details of
this use of that argument. Reduce $u$ to start at 19 with zero
or mask 4, and use the partial double there to make a Moore
map from grade 20 through 25. Its bottom has zero coordinate
on $S(194,24)[1]$ by the connecting construction there.
The cone test for its product clears through 22 and misses
$S(196,23)[4]$ and $S(196,25)[2]$. The extra summand can be
inserted on the terminal layer of this calculation in the
ordinary Lin basis. Its bit 2 is zero and all earlier tests
are unchanged.

It is the sum which lifts through 33, using $\sigma c$. As in
the right product argument, remove the second images at 23
and 24 and subtract the [corrected lift at 24](moore.md) if
necessary. None of these changes affects the test at 25.
The source reduction at 25 leaves only bit 2 modulo the
second image, so the sum clears through 25. More explicitly,
all subtractions preserve the absolute class or subtract a
restriction extending through 34. This gives a stable source
from 26 with obstruction $S(195,34)[3]$, contradicting
[the terminal test](v.md).

Finally the [relative doubling argument](at21.md) gives the
nonvanishing on $P[22,35]$, and [moving a half off 21](half21.md)
gives the assertion on $P[21,35]$.

## Replay

Run from the repository root with assertions enabled.

    python3 -B math/75-h/hbeta.py

Use also the linked replays for the source reductions and the
stable right product argument. The [driver](hbeta.py) uses
physical degrees 187 through 206 and grades 20 through 32 with
widths $15,14,12,10,8,6,4,2$ and the [common placements](../../A_28.md#a28translation).
It checks the ordinary primary columns against the overlap of
§44 and §70. It uses the §70 second columns and the sphere
resolution of [the extended calculation](estables.md).
The primary comparison is the [marked one](mixed_low.md)
through degree 202. Missing mixed second entries at higher
degrees are left free. There are no supplied third columns.
