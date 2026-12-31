# The two earlier η coefficients and a Moore row

Use the stable assumptions, the common signed diagram and the two
columns of [the original eta projection](a32eta20.md). Thus $T,U,V$
have stems 195, 196, 197, respectively, $B$ has stem 194, and
$T_{20}[1]$ means the old mask 5. Write $D(x,y)$ for a direct
scalar. Put
$$
 \beta=D(T_{20}[1],B_{28}[8]),\qquad
 d=D(S(193,19)[1],S(192,26)[8]).
$$
The latter is the coefficient of $S(193,24)[4]$ used to remove
the last unit 8 in [the partial ν multiple](hnu21.md).

Let $J$ denote the **raw** $T_{29}[2]$ top test for doubling $b$
on the Moore source, with all top inputs set to zero. Equivalently
write $r=D(T_{21}[1],B_{25}[2])$ and take
$$
 J = 1+D(S(190,20)[2],S(189,27)[2])
           +r D(S(190,21)[2],S(189,27)[2]).
$$
Then the two earlier tests for the absolute η projection are
$$
          \boxed{(e_a,e_b)=(\beta d,\ d+J).}                       \tag{1}
$$
In addition $b$ can be taken through 30 without changing this
projection, and $e_b$ is bit 4 of its connecting symbol at 31.
These formulas leave $\beta,d,J$ unevaluated.

## Choice of representatives and information preserved

For clarity, prescribe only the bottom coordinates of
[the original construction](a32eta20.md#two-representatives).
For $a$ start with $T_{20}[1]$, for $b$ with $T_{21}[1]$.
In turn use $T_{22}[2],T_{24}[1],T_{25}[1],T_{23}[2],
T_{21}[2],T_{23}[8]$ to cancel $B_{25}[2],B_{26}[1],B_{28}[1],
B_{28}[4],B_{28}[8],B_{26}[4]$. Thus $a$ has bit 1 zero at 21
and bit 2 equal to $\beta$. The initial symbol of $b$ is 3.
Both have bit 1 zero at 23 in the changed coordinates.

Use the top $V_{22}[2]$ for $a$ alone on the cone of η. This
gives both nulls through 25. Extend the nulls through 27, using
the correction inputs from that construction in order, to leave
only unit 16 at 28. Explicitly, cancel units $2,32$ at 26 by
$V_{24}[1,16]$, units $4,16$ at 27 by $V_{24}[4],V_{25}[32]$,
and units $2,8$ at 28 by $V_{25}[1],V_{26}[2]$. These changes
are connecting on the top, and do not change the absolute
product. The sum of bits 2 at 26 and 16 at 28 is preserved.

The terminal bit is intrinsic. The obstruction to extending
$U_{28}[16]$ on adjoining layers through 33 has nonzero test
on $T_{33}[4]$ modulo changes from layer 29 onwards by the
[stable fifth arrival](../74-theory/stable34.md). In particular
a connecting change from before 28 cannot change a product
between zero and this class, since such a change extends over
the whole tail. Any two choices of the bottom lift through 28
with the same bit 1 at 20 and the same bits 1 at 21 and 23,
after the earlier reductions, differ on adjoining the layers
by a class covered by [the test from 21](a32early.md). Their
absolute η projections through 28 therefore agree. Here one
first cancels the initial symbol at 20. There is no predecessor
of $T_{21}[1]$ in $T_{20}$ and none of $T_{23}[1]$ in $T$ from
18 or $U$ from 17 onwards. This also proves additivity of the
specified bits on subtracting the representatives.

Consequently, with $A,B'$ the resulting coefficients on $a,b$,
the contribution of these two classes to the test is
$$
            (A\beta+B')d+B'J.                                      \tag{2}
$$
If the first representative is changed to $a+b$, replace
$B'$ by $B'+A$ and $e_a$ by $e_a+e_b$. In particular a change
of this kind must be made on both sides. For the subtraction
leaving a residual from grade 22 see also
[the complete ν comparison](nuarrival.md#subtraction).
There is no presumption that subtracting these bottom classes
preserves a particular Moore null.

## Signed calculation

The [checker](etaoutput.hpp) uses the full signed computation of
the eta projection, including the two prescribed refinements.
First force three third-differential entries by chart arrows.
For $S(166,21)$ and $S(189,20)$ both the second columns on
the sources and the second images into the targets vanish.
The only possible third entries are $70932,1+70955$ in the
respective signed labels, so $7899\to8114$ and $11197\to11598$
give $70932=1,70955=0$. At $S(185,31)$ the second columns
vanish and the second image in the target is exactly unit 8.
The third arrow $12570\to12955$ is independent of the second
arrow $12771\to12954$. The only possible nonzero third entry
modulo that second image is $70943$, so it is 1. These numbers
refer to entries in a fixed calculation, not to a choice of
values on any remaining free variables.

Write $F_i$ for the discrepancy of label $i$ in the notation of
the original checker. This is the difference of the expansion
using its pivot and the expansion using its definition as a sum
or product. It is zero in every diagram. After substitution of
the three forced values, the following discrepancies give
successive identities.

| Label of discrepancy | Consequence |
|---|---|
| 224872 | $8728=836$ |
| 298356 | $196610=1$ |
| 256209 | $195474=0$ |
| 258007, 258023 | $195436=195437=0$ |
| 303998, 399666 | $238020=329705=0$ |
| 260803, 276961 | $197846=25988,\ 243739=0$ |

In particular $D(T_{25}[1],B_{30}[4])=0$. The two remaining
expansions use $d=285284$ and read
$$
 \begin{aligned}
 e_a+\beta d &= F_{421034}+F_{455148}+\beta F_{365929},\\
 e_b+d+J &= F_{365929}.
 \end{aligned}
$$
This proves (1). In label coordinates,
$J=16937+72472+74966+139954+285058+137289\cdot237992$.
Each plus sign denotes addition in the field of two elements.

## The raw Moore tests

On the two chosen bottom columns, the top tests on the Moore
source are as follows. Put $p=23539$ and
$\rho=D(U_{23}[1],T_{29}[2])$.

| Input | $T_{27}[1]$ | $T_{28}[4]$ | $T_{29}[2]$ | $T_{29}[8]$ |
|---|---|---|---|---|
| $a$ | $p$ | $p$ | $d+p\rho$ | 0 |
| $b$ | 0 | 0 | $J$ | 0 |
| $U_{23}[1]$ on top | 1 | 1 | $\rho$ | 0 |

Use $Sq^1$ on the bottoms and the scalar on the top. These columns
are computed in one direct projection with separate antichains.
In particular using $p U_{23}[1]$ to clear $T_{27}[1]$ for $a$
gives $d$ in the third test. The table does not exclude changes
on other upper inputs or contributions from other bottom classes.

## Continuing the second class

For the chosen $b$ the direct obstruction at $B_{30}[4]$ is
$F_{402710}+F_{408095}+F_{428900}=0$. There are no entries into
bits 1 and 256 on this column. Since the obstruction lifts over
the whole tail, the second tests on $S(193,32)[1,2,16]$ force
bits 2, 16 and 128 at 30 to vanish. Now the direct test at
$S(193,34)[8]$ says that bits 32 and 64 agree. Clear their
common value with $T_{27}[8]$ and clear bit 8 with $T_{28}[1]$.
Neither change gives a scalar on $B_{31}[4]$, and both have
zero η projection through 28. The equality with $e_b$ at
31 now follows from the original direct projection.

## Replay

    python3 -B math/75-h/etaoutput.py
