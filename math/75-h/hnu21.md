# A stable ν comparison at filtration 21

Use the stable sphere notation $D_s,R_s,T_s,U_s,V_s$ for stems
$192,193,195,196,197$ respectively, with the original Lin basis
in the indicated coordinates. Write $\nu$ and $\eta$ on the right.

There is a stable class $a$ of degree $193$ on $[19,28]$ with
initial symbol $R_{19}[1]$. Its product $a\nu$ has a lift through
29, and on adjoining grades down to 16 agrees through 22 with
any class starting at $U_{21}[16]$ and lifting through 22. Thus a
source reducing to this symbol can be replaced through grade 29
by $a\nu$ plus a source starting at 23. The assertion does not
claim that $a$ extends through 33.

## Construction of a

The signed window is that of [the stable ninth test](estables.py),
in the unshifted placement. In the [check](hnu21.hpp) use the input
cells
$$
 R_{19}[1],\quad R_{22}[1],\quad R_{22}[4],\quad R_{24}[4].
$$
They form an antichain. In the scalar tests in $D$ through grade
28 the reached outputs also form an antichain, with direct or empty
intervals across. The last two columns give exactly $D_{24}[8]$
and $D_{26}[8]$ respectively. The first two sum to zero except
possibly on those same two cells and $D_{28}[4]$. Use the first
two and adjust by the last two to leave only the latter possible
output. This is a simultaneous
[joint projection](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
in the upward closure of the inputs.
Since the remaining obstruction at 28 is connecting, it lifts over
the tail. But the ordinary $d_2$ of $D_{28}[4]$ is unit 16 in stem
191 at grade 30. Thus that obstruction also vanishes.

## The low product

Choose $t$ on $[19,\infty)$ from $T_{19}[2]$ connecting from
$[15,18]$ by the
[stable removals](a29low.md#stable-lifts-starting-at-17).
Then $t\eta$ is zero on adjoining grade 16. Indeed the first
layer of the connecting preimage is killed by composition and one
can lift it off grade 15. This is the usual
[one-step shift](../66-hidden19/#retaining-three-layers).
Likewise $a\nu$ lifts off 19 and through 29, since precomposition
kills the initial symbol and pulls back the obstruction at 29
to zero.

Compute $a\nu+t\eta$ using the cone on
$(\nu,\eta):S^{196}\to S^{193}\vee S^{195}$.
On its top choose $V_{18}[1]+V_{18}[2]$ as an auxiliary input,
which changes the product only by a connecting class from 18.
The following are the nonzero scalar, $Sq^4$, or $Sq^2$ tests as
appropriate in $U$ through grade 21, including the secondary test
explained below.
$$
\begin{array}{c|cccc}
 &R_{19}[1]&T_{19}[2]&V_{18}[1]&V_{18}[2]\\\hline
 U_{20}[2]&1&1&0&0\\
 U_{20}[16]&1&0&1&0\\
 U_{21}[2]&1&0&0&1\\
 U_{21}[4]&1&0&1&0\\
 U_{21}[16]&1&0&0&0
\end{array}
$$

For this obstruction calculation the cone is used through 20, with
projection on the bottoms prescribed by $a,t$. Their extensions
over 21 exist. One may prescribe the stated top at 18, using zero
for freely chosen top inputs thereafter, and calculate the extension
obstruction on the top through 21. This obstruction represents the
sum of the two products modulo connecting classes. Indeed a partial
extension over the cone is a null of the sum on the corresponding
interval. Taking the obstruction to extending this null gives the
relative lift of that sum, with ambiguity precisely a change of
null in earlier grades.

More explicitly, the four inputs form an antichain. No input in
$R_{20}$ or $T_{20}$ precedes the tested outputs, so choices in
lifting the bottoms do not contribute. Among the reached outputs the
only relation is $z=U_{20}[8]$ below $y=U_{21}[16]$. Into $z$ the
only entry from our four inputs is the primary $q=Sq(1,1)$ from
$x=R_{19}[1]$, which evaluates to zero on the cone. Of the
intervals across, the only one with an intermediate cell is
$[x,y]$, with just $z$ in between. Thus all the direct tests can
be applied simultaneously, including the direct entries into $y$,
provided we use the same null at $z$ in evaluating the remaining
two-arrow interval. In particular the two pairs of cancellations
in grade 20 have no further track into $y$.

In this last interval the second primary is $b=Sq^1$. Put $c=Sq^3$,
so $cb=q$ and $bc=0$ in the Steenrod algebra. Use the binary lifts
of these letters in the signed algebra. Null $q$ on the bottom
generator by comparing it to $cb$ via $u(cb-q)$, then applying $c$
to a null of $b$ there. After applying $b$, comparison with $u(bq)$
gives the section correction
$$
 \mathcal A(b,cb-q)=b\,u(cb-q)-u(b(cb-q)).
$$
Indeed the null for $bc$ composed with $b$ is $u(bcb)$ by right
linearity. Evaluation and the null for $b$ commute with this track
by naturality. These are the
[signed section conventions](../23-prime2-compression/compression.md#the-four-grade-relation).
The [section test](hnu21.py) gives $Sq(1,1)$ for this correction,
hence zero $Sq^4$ component. Changing the null at $z$ acts by
$Sq^1$ from degree 196, zero on the cone. Consequently the entry
needed is exactly the signed secondary coordinate at $Sq^4$,
equal to one.

The remaining obstruction is therefore $U_{21}[16]$. Lastly the
[grade 22 removals](c20stable.md) exhaust that layer on adjoining
grades down to 16. This proves the stated agreement. The adjustments
are connecting classes over the entire tail, so one can subtract
them through 29 along with the product and move the difference to
grade 23.

## Replay

    python3 -B math/75-h/hnu21.py
