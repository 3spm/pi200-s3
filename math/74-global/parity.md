# A parity condition and the last stable test

Use the signed Adams tower hypotheses of [§41](../41-incoming37/)
and [§45](../45-no15/). All terms here are in the minimal mod-two
Moore resolution. Write $D_s=M(196,s)$, $N_s=M(195,s)$. A mask
on a test denotes the mod-two dot product in the indicated basis.

**The incoming symbols in $N_{20}$ from grades at least 16 form
exactly the kernel of the test $[25]$.** Also the symbols of
$D_{15}$ lifting through 19 are exactly the even-weight vectors.
For the lift starting at $D_{14}[8]$, a simultaneous correction
in $D_{15}$ must still have even weight in the original signed
coordinates below.

## The obstructions through 19

In unit order the second columns from $D_{16}$ to $N_{18}$ are
$$
                     0,0,0,36,4,64,0,4,0.
$$
Only unit 32 in $D_{17}$ has a nonzero second column to
$N_{19}$, with value 7. All second columns from $D_{15}$ vanish.
Through 19 every reached scalar output from the five inputs in
$D_{15}$ and all corrections occurs on one of the units
$$
      N_{18}[4,32,64],\qquad N_{19}[1,2,4].
$$
All contributing inputs are incomparable and so are the reached
outputs. All measured intervals are direct or empty. Thus we may
read the simultaneous obstruction by the
[upward closure construction](../60-incoming32/#direct-columns-and-partial-lifts).
This remains true on including the input $D_{14}[8]$.

At $N_{19}$ the entries on 1 and 4 agree on every input. The
second columns absorb every output at 18. The one possible
remaining test after passing to the quotient by 7 is therefore
$$
                    \Gamma=N_{18}[32]+N_{19}[3].
$$
Indeed this test vanishes on all corrections in grades 16 and
higher. On $D_{14}[8]$ the two terms are both one. On each of
$D_{15}[2,8,16]$ their sum is one.

## Fixing the other two values

Use a second signed computation with changed primary basis, in
which the replacements (old unit, new vector) are
$$
 D_{16}\colon (128,144),\quad N_{19}\colon (1,7),\quad
 N_{20}\colon (8,9),(16,17).
$$
Write $A=N_{18}[32]$ and $B=N_{19}[2]$ in these coordinates.
In the old coordinates this $B$ is the test $[3]$. The same
antichain conditions hold for the calculation from grade 15.
The reached units at 19 are now confined to 1 and 2. The column
from $D_{17}[32]$ hits precisely the new unit 1.

Only $D_{16}[8]$ among corrections contributes to either $A$
or $B$. Its pair of entries is $(1+g,1+z)$. In the signed
replay $g=v_{744}$ and $z=v_{294275}+v_{294276}$. With
$u=v_{1372}$, $v=v_{2962}$ and $w=v_{2962}+v_{2965}+v_{2970}$,
the remaining entries are

| $D_{15}$ unit | $A$ | $B$ |
|---:|---|---|
| 1 | 1 | $g+gz$ |
| 2 | 0 | 1 |
| 4 | $u+gv$ | $1+u+wz$ |
| 8 | 0 | 1 |
| 16 | 1 | 0 |

First $g=0$ by the known second column, since neither that input
nor its output coordinate has changed. For unit 16, correcting
$A$ requires the coefficient one on $D_{16}[8]$. The remaining
$B$ obstruction is $1+z$. Its value equals one by the preceding
calculation on the same unit in the first basis. This comparison
is intrinsic on the fourth page. Every grade-15 unit survives
the earlier outgoing tests, and the only earlier incoming
direction at 19 is 7 in the original basis. This proves $z=0$.
The table now gives $A+B=1$ on each of the five units, as
claimed. Their even-weight subspace has basis $3,6,10,18$.

## The quotient at 20

The second image is 4 from $D_{18}[8]$. On the second kernel
at 17 the third columns are 15 and 2 on units 16 and 128,
and zero on the others. The second kernel at 16 has basis
$1,2,4,64,144,256$. Each of these has zero obstruction at 19.
For the five unit vectors, the fourth columns modulo 2 are
zero except for 64, which gives 17. For 144 use the second basis
above. Its fourth column has zero on the new unit 1, which reads
the old test $[25]$. These calculations can use lifts without
correction by the same direct interval argument. Choices at
grades 17 and 18 give only the earlier images already listed.
The four independent vectors $4,15,2,17$ are annihilated by
$[25]$, proving the assertion in the five-dimensional target.

Run the [driver](parity.py) with its [column checks](parity.hpp)
from the repository root.

    python3 -B math/74-global/parity.py
