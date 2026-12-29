# Removing the filtration-14 symbol of the eta source on 68

Use $Y_s=U(199,s)$, $T_s=U(198,s)$, $D_s=M(196,s)$ and
$N_s=M(195,s)$. Let $y$ be the [lift of $Y_{12}[2]$](a29x14.md)
through 16 with obstruction supported on $T_{17}[4]$.
Then **the class $B(ey)$ through 15 is represented absolutely
by a class from $D_{15}[2]$ or by zero**. In particular its
filtration-14 symbol can be removed.

The point is that $m=By$ can be taken through **16**. Indeed use
$Q(11;12,15;16)$ for $y$, so that $m$ is in $Q(10;11,14;15)$.
The obstruction of the chosen lift at 17, read using its connecting
representative in $Q(16;17,17;18)$, maps to zero since
$B(T_{17}[4])=0$ by the [primary check](betay.py).
By naturality, as in [the finite comparison](../74-theory/b14.md#the-finite-comparison),
one can choose the last layer of the lift of $m$ so that it
extends through 16. This preserves $em=B(ey)$ through 15.

Subtract the bottom inclusion of the lift of $S(195,11)[4]$
if the initial symbol of $m$ is nonzero. Here the [signed
columns](betay.hpp) give zero scalar obstructions through 16
and zero $Sq^2$ columns through 15, all direct or empty.
Thus the subtraction preserves the longer lift and does not
change the product through 15. For the adjusted $m$ starting
at 12, the [mixed pinch test](eta68.md#a-mixed-test-in-degree-199)
excludes $N_{12}[16]$. Indeed the primary double columns on
$S(194,12)$ are $0,0,0,16,32$, so the retained top labels
$1,2,4$ give the literal pinch of $N_{12}[8,16,32]$.
Incoming columns from $S(195,10)$ are $8,16,0$ and do not
change bit 2. The [earlier scalar tests](../74-theory/b14.md#removing-the-first-two-grades)
also exclude $N_{12}[1,8]$ and $N_{13}[64]$.

Before changing anything at 13 let $r,t$ be the bits of
$N_{13}[8,16]$ respectively. On these remaining inputs, including
all corrections at 14 and 15, the simultaneous scalar tests in
$M(194,16)$ at units 2 and 1024 are
$$
                         r,\qquad t+p r
$$
for some $p$. Every measured interval is direct or empty,
and the contributing inputs are pairwise incomparable. Thus
the two tests on the lift through 16 force $r=t=0$.
Applying [the joint product calculation](eta68.md#using-the-product)
now gives the claim. The subsequent bottom subtraction at 13
requires only a lift through 15 and is made after using these tests.

The [checker](betay.py) uses the sphere window of
[the original eta calculation](../74-theory/b14.md#replay)
and the Moore window of [the parity test](../74-global/parity.py)
through span five. It checks all the earlier signed rows again in
these windows, so the grade-13 coordinates refer to the same choices
in the obstruction and product calculations.

    python3 -B math/75-h/eta68.py
    python3 -B math/75-h/betay.py
