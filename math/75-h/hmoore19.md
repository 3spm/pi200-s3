# A relative Moore lift from the last unit at 19

Use the [filtered sign argument](../74-outgoing/finite-hopf.md)
and the ordinary and accelerated comparisons of
[the stable test](v.md). Suppose $x$ has degree 200 on the
three-sphere tower from 19 through 29 with symbol $X_{19}[16]$.
Write $L$ for the stable tower and use the original Lin coordinates
$T_s=S(195,s)$, $U_s=S(196,s)$, $V_s=S(197,s)$.
Set $M=S^{195}\cup_2 e^{196}$.

There is a map $m:M\to L[19,28]$ whose bottom is zero at 19 and
agrees absolutely through 27 with $\sigma H x$. Thus its absolute
right product with $\eta$ agrees through 28 with $\eta\sigma H x$.

## Primary Moore comparison

The sign argument gives a comparison with Moore target after looping
and stabilizing. On the [positive-gap images](../66-hidden19/#retaining-three-layers)
this gives
$$
 Q(18;19,28;29;S^{200})\longrightarrow
 Q_L(17;18,27;28;M).
$$
Its restriction to the bottom cell is the stabilized Hopf comparison.
In minimal sphere coordinates let $F,G$ be the primary matrices to
the bottom and top. If $d,d'$ are the sphere primary matrices and
$V'$ is $d'$ contracted against $\xi_1$, the equations are
$$
                   d' F=F d,\qquad d' G=Gd+V' F.
$$
Indeed apply the [two-cell Cartan rule](../prime2-dec20/powerlift/#necessary-matrix-equations)
to the stable target, including changes of basis and scalar cancellations.
This gives two copies of its minimal resolution, retaining $V'$ from
the bottom to the top. The input in degree $n$ has layer degree $n-2$
after the loops. The check takes $n\ge130$ and operation degrees
through 12 and 11 respectively, with the spare degree for the
contraction. Thus all the equations are in the linear range.
The stable output $S(k,s-1)$ is indexed at ordinary degree $k+5$
on the bottom and $k+4$ on top.

The [linear check](hmoore19.py) imposes no seed conditions.
On $X_{19}[16]$ it gives bottom zero and top supported on
$U_{18}[4,8]$. Choose such a representative through 28.
A first boundary at 18 can be removed using a connecting class
from 17, preserving the image and extending over the tail.

## Removing the top

Write $a$ for the top bit 4 at 18. Since the bottom is zero there,
take its symbol $t$ at 19. The top obstruction at 20 is the sum
of $h_0t$ and the second image of the top at 18. The
[signed check](hmoore19.hpp) gives the five columns
$$
 \begin{array}{c|rrrrr}
  &T_{19}[1]&T_{19}[2]&T_{19}[4]&U_{18}[4]&U_{18}[8]\\\hline
  T_{20}&2&4&32&32&0.
 \end{array}
$$
Thus $t=a T_{19}[4]$.

For the simultaneous removal use the suspension of $M$ and the
two bottom inputs $U_{15}[16]$, $U_{16}[2]$, with zero top inputs.
Here are the scalar outputs in $T$ through 19 and the $Sq^1$
outputs in $U$ through 18 except $U_{18}[8]$, omitting zero rows.
$$
 \begin{array}{c|cc}
 &U_{15}[16]&U_{16}[2]\\\hline
 T_{18}[8]&1&1\\
 T_{19}[4]&1&0\\
 U_{17}[16]&1&1\\
 U_{18}[4]&1&0
 \end{array}
$$
The [joint projection](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
applies in both tables. The contributing inputs and reached outputs
form separate antichains with only direct or empty intervals across.
The sum gives a Moore class through 17 whose bottom extends through
18. Its connecting class on $[18,28]$ has zero bottom at 18, top
$4$ modulo $8$ there, and bottom $4$ at 19. Indeed use the same
extension of the bottom through 18 in the table. Its next symbol
is independent of the choice there since the sphere primary
scalar is zero.

Subtract this connecting class if $a=1$. The remaining top at 18
is a multiple of $8$. The inputs $V_{15}[8]$, $V_{15}[64]$ have
zero scalar columns through 17 and their sum gives exactly $8$ at
$U_{18}$, again by direct projection. Subtract their connecting
class on the top via the pinch as needed. This leaves a class from
19 with the required zero bottom symbol. The changes are absolute
zeros. The final assertion follows by the
[one-step shift of right products](../66-hidden19/#retaining-three-layers).

## Replay

    python3 -B math/75-h/hmoore19.py
