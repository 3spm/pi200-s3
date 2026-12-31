# Three early stable symbols for a source from 18

Use the [stable tower hypotheses](v.md) and write
$V_s=S(197,s)$, $X_s=S(196,s)$ and $T_s=S(195,s)$, with the
original Lin coordinates on $V,X$. Let $x$ be a class in stem 196
on $L[18,t]$ with $t\ge26$, starting at 18 with zero or unit 8.
After adjoining grades 15 through 17, we can represent $x$ either
from grade 23 onward or with one of the following leading symbols.
$$
                  X_{19}[64],\qquad X_{20}[1],\qquad X_{21}[16].
$$
In particular the group of possible restrictions to $L[15,22]$
has order at most eight. All changes of representative preserve
any prescribed obstruction on grade $t+1$.

## Removing the start at 18

In the [early signed diagram](start18.hpp) prescribe inputs
$V_{15}[1,4,8,64]$. The reached outputs on $X$ through 19 are
contained in $18[8]$ and grade 19. The columns are as follows,
with $p,q,r,s$ local bits and stars denoting unused entries.

| Output | 1 | 4 | 8 | 64 |
|---|---:|---:|---:|---:|
| $18[8]$ | $p$ | $q$ | $1+r$ | $r$ |
| $19[1]$ | 0 | 0 | 0 | 0 |
| $19[2]$ | * | * | * | * |
| $19[4]$ | 0 | 1 | 0 | 0 |
| $19[8]$ | 1 | $s$ | 0 | 0 |
| $19[16]$ | * | * | * | * |
| $19[32]$ | $p$ | $q$ | $1+r$ | $r$ |
| $19[64]$ | * | * | * | * |

The inputs and reached outputs are separate antichains and all
intervals across are direct or empty. Apply the
[joint projection](../42-two-obstructions/) in their upward
closure. Mask 72 at 15 gives symbol 8 at 18. The two masks
$1+p\cdot72$ and $4+q\cdot72$ give zero through 18 and
independent symbols on bits 4 and 8 at 19. In addition the second
column on $V_{17}[1]$ is $2+64a$ for a bit $a$.

Each symbol so constructed is the initial symbol of
a connecting class lifting over the entire tail. Subtract first
the connecting class at 18 if needed, then the three classes
at 19 to clear bits 4, 8 and 2 there. All are zero upon adjoining
the earlier grades down to 15. Only $1,16,32,64$ can remain.
The output tests on $T_{21}[16]$ and $T_{22}[1]$ each have a single
predecessor among these inputs and all later corrections. They read
bits 32 and 1 respectively with coefficient one on direct intervals.
This leaves the span of 16 and 64.

## The test at 26

Now move to the [longer signed diagram](through23.hpp) with
the basis changes of [the stable Moore calculation](moore.md).
The remaining initial symbol at 19 has the same meaning. On all
its lifts through 26, test $T_{24}[2]$ and $T_{26}[2]$. Among
the two allowed units at 19 and all stem-196 inputs from 20 on,
the only predecessors are $X_{19}[16]$ and $X_{21}[1]$.
These are incomparable, as are the two outputs. The direct matrix
with the outputs in the stated order is
$$
                    \begin{pmatrix}0&1\\1&1\end{pmatrix}.
$$
Thus bit 16 at 19 is zero. Also $T_{22}[8]$ has only the
predecessor $X_{20}[8]$ with coefficient one.

## If the first symbol vanishes

At each successive grade suppose all earlier symbols have been
removed. The two tests on $T_{22}[8]$ and $T_{24}[2]$ still apply.
In particular unit 8 at 20 and unit 1 at 21 are excluded at the
corresponding starts. Use the following connecting classes from
the early diagram. As above the reached outputs through the stated
grade are an antichain with only direct or empty intervals from
the prescribed input units. All earlier scalar rows vanish on
their sum. The letters are unspecified binary coefficients.

| Inputs on $V$ | Output grade on $X$ | Masks |
|---|---:|---|
| $16[64]$, $18[8]$, $18[1]$ | 20 | $2+16b,4,16$ |
| $18[2]$, $18[5]$, $19[8]$ | 21 | $2,4+16c,8$ |
| $18[16]$, $19[16]$, $20[1]$, $20[8]$ | 22 | $1+2d,6,2,8$ |

These leave the indicated alternatives at 20 and 21 and remove
the whole grade 22. At each of 19, 20, 21, two representatives
with the same reduced leading bit differ by one starting later.
This gives the order bound by successive quotients and does not
assert that the bits are attained.

For $t=33$ and obstruction $z=T_{34}[3]$, a source reduced to
grade 23 or later must still pass the tests of
[the lift from 23](through23.md) and the [ninth obstruction](ninth_four.md).

## Replay

Run from the repository root with assertions enabled.

    python3 -B math/75-h/start18.py
    python3 -B math/75-h/through23.py

The early run uses stems 175 through 198, grades 13 through 29,
the original coordinates, primary limit 21 and widths
$14,13,11,9,7,6,5,4,3,2$. Both runs use the
[common placement comparison](../../A_28.md#a28translation).
