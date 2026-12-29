# The full group through 20 has 32 generators

Use the [rank-one result](../74-global/rank-one.md), the
[finite Moore constructions](elementary.md) and the
[finite endpoint bounds](../74-rank/joint.md#finite-doubles-through-27).
Use inclusive cutoffs. Write $A_s$ for the degree-200 group through
layer $s$ in the ordinary minimal tower, $J=\operatorname{im}(A_{27}\to A_{20})$
and $K=\ker(A_{20}\to A_{19})$. Put $d=i_{18}$, and let $C_m$ be
cyclic of order $m$.

Then
$$
 \boxed{A_{20}=J\oplus C_2^5,\qquad
        J\cong C_2^{26+d}\oplus C_4^{1-d}.}
$$
The first splitting uses a choice of lifts and can be made with
$K$ in the second summand. In particular the two possible outcomes
give the **same** generator counts.

| $d$ | $A_{20}$ | $\dim A_{20}/2A_{20}$ | $\dim J/2J$ |
|---:|---|---:|---:|
| 0 | $C_2^{31}\oplus C_4$ | 32 | 27 |
| 1 | $C_2^{32}$ | 32 | 27 |

## A section of the restriction cokernel

By [the elementary quotient calculation](elementary.md) at $r=1$,
the group $C=A_{20}/J$ is elementary of dimension five.
Elementarity of a quotient alone does not give a section. Here
all five generators have explicit lifts of order two.

* Use the three-dimensional subgroup $K$ itself. It injects in
  $C$ and lies in the kernel of the first obstruction at 21.
* Use the corrected bottom with symbol $X_{17}[64]$ constructed
  [over the Moore source](elementary.md#a-moore-extension-through-20).
  Its obstruction at 21 is zero. Its obstruction at 22 is nonzero
  modulo changes from $K$, so it supplies a fourth generator.
* Use the bottom of the [Moore lift from 18](../66-hidden19/#the-two-moore-products)
  with obstruction pair $(20,32)$ at 21. The first component
  separates it from the preceding four.

The last two are restrictions of maps on the Moore source through
20, hence are killed by two in $A_{20}$. Their images together with
$K$ give a basis of $C$. They therefore supply a group section,
which proves the splitting and $2A_{20}=2J$.

## The one possible finite double

Every element of $2J$ is the restriction of a double through 27.
The [finite tests](../74-rank/joint.md#finite-doubles-through-27)
leave only $X_{18}[8]$ through 20. The possible grade-19 symbols
are [all incoming](../72-incoming19/), and $K\cap J=0$.
Thus restriction through 18 is injective on $2J$. Its image is
zero for $d=1$ and has dimension at most one for $d=0$, by
[the grade-18 line](../48-grade18/).

For the reverse bound, the [half on mask 65](../58-grade15/)
lifts through 27 and doubles to this line through 18. Thus
$2J\cong C_2^{1-d}$. In particular $4A_{20}=0$ here without
needing an exponent hypothesis on the entire finite group.

## Length and the low symbols

For clarity the following counts are on the actual finite stage.
All ranks in the last two rows are read as independent images,
modulo earlier boundaries at each target.

| Layer | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Raw $X_s$ | 1 | 2 | 6 | 7 | 9 | 4 | 7 | 5 | 5 | 4 | 50 |
| Incoming to $X_s$ | 0 | 0 | 0 | 0 | 0 | 1 | 2 | $d$ | 3 | 1 | $7+d$ |
| Outgoing from $X_s$ through 20 | 1 | 1 | 1 | 2 | 2 | 1 | 1 | 1 | 0 | 0 | 10 |

The first row comes from the [ordinary input](../45-no15/primary.json.gz).
For the incoming row the original charges are the one direction
at 16 and the two at 17 from the [second and third images](../34-doubling/#which-symbols-pass-a-test).
The [five endpoint counts](../74-global/#what-the-integer-witnesses-require)
leave only $d$ in addition to the [three directions at 19](../72-incoming19/)
and [one at 20](../20-prime2-degree177/). Incoming representatives
at a fixed layer use only the stages below it.

For the outgoing row, the direction at 11 fails its second test and
the only loss at 12 is [at 17](../57-moore/first.md).
For sources from 13 onwards the [six early arrivals](README.md#counting-the-dimensions)
and the [two images at 20](../57-moore/survival.md) are exhaustive.
They are the fifth loss from 13, the second and third losses
from 14 and from 15, the third from 16, the third from 17 and the
second from 18. Therefore $\ell A_{20}=33-d$ and
$\ell J=28-d$. The decomposition follows by subtracting twice the
rank of doubling from each length.

One gets a further statement on representatives. The raw symbols
at $X_{13}$ lifting through 27 are **exactly** the five-dimensional
kernel of $[8]$. Indeed the [loss from 13](../71-unit2/) is detected
by $[8]$. There is no further loss through 20 by the count above,
none at 21 by [rank one](../74-global/rank-one.md), and none at
22 through 27 by [saturation](../60-targets15/#saturation-through-grade-27).
These are symbols of finite lifts. Later losses can still alter
their contributions to the full group.

The [arithmetic check](finite20.py) reads the raw layers and reconciles
the two filtrations with the [integer model](../74-global/inverse.py).

    python3 -B math/74-outgoing/elementary.py
    python3 -B math/74-outgoing/finite20.py
