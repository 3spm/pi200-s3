# Factoring the test at 34 through a Moore extension

Use the hypotheses of the [extension lemma](sat.md#a-prescribed-moore-extension-from-grade-23)
and the single signed diagram of the [eleventh differential](u.md).
All entries below use this diagram, including its basis changes.
Write $\langle A,B\rangle$ for the **sum** of the direct entries
from the list $A$ to the list $B$ over $\mathbb F_2$. Use scalar
entries for a stem drop of one and $Sq^1$ for equal stems. Put
$$
\begin{aligned}
 L&=(Z_{23}[8],Z_{25}[8],Z_{26}[1],Z_{27}[1],X_{26}[2],X_{27}[2]),\\
 D&=\langle L,(X_{30}[64],X_{31}[2],X_{32}[4])\rangle,\\
 f&=\langle X_{29}[4],Y_{34}[32]\rangle .
\end{aligned}
$$
Then the test $\chi$ of [the incoming calculation](u.md) satisfies
$$
                  \boxed{\chi=1+(1+f)D.}                       \tag{1}
$$
In particular $i_{34}=0$ requires $D=1$ and $f=0$.
The same is true of $S_{34}=1$. The value $D=0$ would
force $i_{34}=1$, leaving 32 pairs in the §74 integer projection.
The current calculation does not decide this condition.

## A prescribed top through 30

Take a raw lift $x$ of $X_{26}[2]$ over the tail as in the
[extension lemma](sat.md#a-prescribed-moore-extension-from-grade-23).
Such a lift exists by taking the connecting class from $Z_{19}[2]$
and removing the other units at 26 by the third images from 23.
Extend its restriction through 30 over the mod-two Moore source
with bottom in degree 200. The top prescription through 25 is
$Z_{23}[40],0,Z_{25}[8]$. Start by adding $Z_{26}[1],Z_{27}[1]$.

The [check](factor.hpp) uses the bottom test $Y_{29}[8]$
and every top obstruction through 30. On the bottom test only
$X_{27}[16]$ contributes, so that coordinate is zero.
The initial bottom and prescribed top including the additions
cancel on all top tests except possibly $X_{30}[64]$.
Of all bottom changes starting at 27, only $X_{27}[16]$
can affect a top test before 30, and at 30 they affect
only $16,32,64$. Cancel the latter three coordinates with the
three unit columns from $Z_{27}[8],Z_{27}[4],Z_{28}[8]$
respectively. These columns have no earlier contributions.

Here and below use the [common projection with prescribed bottom](../73-doubles/#the-test-for-every-lift-from-28).
In this first check no top input is preceded by another input,
the contributing predecessors are incomparable, as are the
reached outputs, and every interval across is direct or empty.
Thus one can keep the bottom fixed and take the indicated
auxiliary inputs with all other free top coordinates zero.
This gives the desired extension through 30. The extension lemma
gives one through 34 with the same top through 25. We no longer
prescribe anything on the top above 25.

## Two sums on a single projection

Use the following ten tests in the given order.
$$
 R=(X_{28}[2],X_{29}[8],X_{29}[16],X_{30}[16],X_{30}[32],
 X_{32}[1],Y_{31}[32],Y_{29}[8],Y_{31}[64],Y_{30}[16]).
$$
Include the outputs of the two sums
$$
\begin{aligned}
 B&=(X_{30}[64],X_{31}[2],X_{32}[4]),\\
 E&=(X_{30}[64],X_{31}[2],X_{34}[2],Y_{31}[8],Y_{34}[32],Y_{32}[8]).
\end{aligned}
$$
Allow every bottom change from 27 and every top change from 26.
The reached inputs form an antichain, as do the outputs, with
all intervals across direct or empty, so the same coordinates apply
to all these tests. The top-to-bottom intervals are empty.
Take as reference $C$ the inputs of $L$ together with
$Z_{23}[32],Z_{27}[4]$. This has the prescribed initial data
and vanishes on $R$. Subtract it from the actual extension.
The only changes contributing on $R$ have these columns, in order.
An asterisk denotes an unused entry.

| Input | Column |
|---|---|
| $Z_{26}[1]$ | `1000000000` |
| $Z_{27}[1]$ | `010**00000` |
| $Z_{26}[2]$ | `0010000000` |
| $Z_{27}[8]$ | `0001000000` |
| $Z_{27}[4],X_{27}[32]$ | `0000100000` |
| $Z_{30}[1]$ | `0000010000` |
| $X_{27}[2]$ | `0000101000` |
| $X_{27}[16]$ | `0010101110` |
| $X_{27}[64]$ | `0001100010` |
| $X_{28}[4]$ | `0000100011` |

Reading the last four tests first forces all the displayed
bottom changes except $X_{27}[32]$ to vanish. The first six
then force all the displayed top changes to vanish except for
$Z_{27}[4]$, which agrees with $X_{27}[32]$.

The [signed calculation](factor.hpp) now gives
$$
\begin{array}{c|cc}
 & B & E\\\hline
 C & D & 1+\chi\\
 X_{27}[32]+Z_{27}[4]&0&0\\
 X_{29}[4]&1&1+f\\
 \text{every other change with zero column on } R&0&0 .
\end{array}
$$
For the first row the code uses the formula
$\chi=\langle Z_{23}[32]+Z_{27}[4],X_{34}[2]\rangle$.
Writing $m$ for the coefficient at $X_{29}[4]$ in this projection,
both sums must vanish, so
$$
                 m=D,\qquad 1+\chi+(1+f)m=0 .
$$
This proves (1). In particular $D$ is forced on the prescribed
Moore lift even though the bottom could have varied on $X_{29}[4]$
if only a shorter lift had been needed.

## A shorter scalar

The row $f$ agrees with the $Sq^1$ entries from $T_{28}[1]$
to $T_{33}[4]$, from $Y_{27}[8]$ to $Y_{32}[2]$ and from
$U(197,26)[1]$ to $U(197,31)[2]$. The [second Moore calculation](adj201r.md)
proves that this common coefficient is zero. Now write $U(n,s)$
for the ordinary three-sphere layer in stem $n$ and filtration $s$.
The [same diagram](factor.hpp) gives two direct scalar expressions,
$$
\begin{aligned}
 D &= \langle U(207,25)[2],U(206,32)[32]\rangle,\\
 \chi &=1+D=\langle U(207,23)[32],U(206,32)[32]\rangle .
\end{aligned}
$$
The latter equality uses (1). These direct entries use the fixed
signed coordinates. There is no claim that either entry is a
differential on a surviving class of stem 207.

Run these checks from the repository root.

    python3 -B math/75-h/sat.py
    python3 -B math/75-h/adj201r.py
    python3 -B math/75-h/factor.py

The latter includes [the incoming calculation](u.hpp) before
the new tests. The coefficient $D$ remains unevaluated.
