# Simultaneous matching for finite stages

Use $A_s(n)$ for absolute degree $n$ through layer $s$ of the
ordinary minimal tower of the three-sphere. Write
$I_s(n)=\operatorname{im}(A_{s+1}(n)\to A_s(n))$.
We use the [finite EHP sequence](finite.md), the
[double suspension calculation](square.md), the
[power comparison](power.md) and the
[removal of the correction](../74-rank/correction.md).
These give a form of [Theorem W](../04-general-lemmas.md#theorem-w-filtered-adjacent-matching)
which counts classes that need not survive to the abutment.

For $t>s\ge1$ define
$$
 C_{s,t}(n)=\operatorname{coker}(A_t(n)\to A_s(n)),\qquad
 c^a_{s,t}(n)=\dim\operatorname{im}\big(2 F^a A_s(n)\to C_{s,t}(n)\big).
$$
Here $F^a$ is the kernel of restriction through layer $a-1$.
Write $F^a$ of the whole group for $a\le0$. Define
$$
 W=\operatorname{im}\big(F^a I_s(n)\to C_{s,t}(n)\big),
 \qquad
 k^a_{s,t}(n)=\dim\operatorname{im}
       \big((F^a I_s(n))[2]\to C_{s,t}(n)/2C_{s,t}(n)\big).
$$
Then there are simultaneous inequalities
$$
 \boxed{\begin{aligned}
 c^a_{s+1,t+1}(n+1)+c^{a-1}_{s,t}(n-1)
 &\le k^a_{s,t}(n)\\
 &\le \ell W-\dim 2W-c^a_{s,t}(n).
 \end{aligned}}                                                 \tag{1}
$$
The sharper term $k$ counts only involutions in the image group
that stay independent modulo doubles in the full cokernel. For
$0\le a\le s$ the term $\ell W$ is the rank of outgoing
differentials with source in degree $n$ in layers $a$ through
$s$ and target in degree $n-1$ in layers $s+2$ through $t$.
Indeed this is the rank lost between the images through $s+1$
and $t$ in $A_s(n)$, after restricting to $F^a$. The restriction
subtracts precisely the corresponding loss in $A_{a-1}(n)$
by projection.

There is also a version on a single absolute stage. Replace
$C_{s,t}$ by $A_s$ and omit $t$ from the notation. The same
inequalities hold, with $W=F^a I_s(n)$.

## Products on the image groups

In the comparison with the accelerated stages we transport $R$
back to the three-sphere by the zero-shift map $c$ of the
[power comparison](power.md). The left and right products $J,e$
act from $I_{s-1}$ to $I_s$, and $R$ preserves indices. For $e$
one can lift through $s$, apply the ordinary right product there
and use that it kills every single layer. This gives a well-defined
class in $I_s$. These constructions commute with projection.

We need $J(e-J)=0$ with its two shifts on the image groups.
Indeed
$$
                         E^2 e=E^2 J.
$$
To see this first work without the filtration shift at a fixed
accelerated stage. For $E^2 e$ the suspended Hopf map can be
applied on the two circle parameters of the double suspension.
This is the free extension on letters $x$ of the map sending
$w\in S^3$ to the letter $\eta_2(w)\wedge x$ in $F(S^4)$.
For $E^2 J$ the free extension uses the suspension parameters
of $E^2 E\widetilde\eta$. Both maps on letters
$S^2\to\Omega^3 F(S^4)$ have adjoints representing $\eta_5$,
so are homotopic. The sign of interchanging the parameters does
not matter on this class. Extend the homotopy freely with weight
one. For the shifted statement from $I_s$ take a lift through
$s+1$ and apply precisely this unshifted argument there. The
right product computed this way has the required value through
$s+1$ by the single-layer argument, and the left product factors
through stage $s$ by its weight-two extension. Applying $q$ and
using $q E^2=cJ$ proves $Je=J^2$ on image groups.

Put $D=e-J$. For $y\in A_s(n-1)$ let $y_0\in I_{s-1}(n-1)$ be
its projection. Then
$$
            J D y_0=0,\qquad R D y_0=2y\in I_s(n-1).
$$
Indeed $R J=0$ by the finite fibre sequence, and $R e=e R$
by naturality in the suspended parameter. For the last identity
one may represent $y_0$ by $y$ in the accelerated stages, and
apply $e$ there through $s$. A map of towers of the indicated
shift commutes with this evaluation of $e$. The finite formula
$e R=2$ gives the result, and the double through $s$ is
independent of the lift of $y_0$. This also explains the shifts
at the endpoint in this use of the power comparison.

## Proof of the inequalities

Choose representatives $x_i\in F^a A_{s+1}(n+1)$ for a basis
of the first space of doubles on the left, in the sense that the
$2x_i$ project to a basis. By [the involution lift](square.md)
choose $u_i\in (F^a I_s(n))[2]$ with $J u_i=2x_i$.
Similarly take $y_j\in F^{a-1} A_s(n-1)$ for the other space
and put $v_j=D(y_j)_0\in (F^a I_s(n))[2]$. Here $2e=2J=0$
and both products raise filtration by one.

Suppose a linear combination of these two lists belongs to
$2A_s(n)+\operatorname{im}(A_t(n)\to A_s(n))$. Both summands
are in $I_s(n)$. Apply $J$. It kills the first summand and takes
the second into the image from $t+1$. For this latter assertion
use the accelerated map through $t+1$ on any lift through $t$,
then project and use the positive-gap comparison. Since $Jv_j=0$
the $x_i$ test gives vanishing of the coefficients of the $u_i$.
Apply $R$ to the remaining relation. It kills the first summand
and preserves the image from $t$. This follows from the
[filtered doubling argument](../prime2-dec20/powerlift/)
and the same positive-gap comparison. As $R v_j=2y_j$, the
other coefficients vanish too. This proves the lower bound.

For the upper bound, $W[2]$ has dimension $\ell W-\dim 2W$.
Inside it the $c^a_{s,t}(n)$-dimensional image of doubles is
killed by reduction modulo $2C_{s,t}(n)$. Here we use
$2A_s(n)\subseteq I_s(n)$ and $4A_s(n)=0$. This gives (1).
Omitting the images from $t$ throughout proves the absolute
version.

## The two obstruction intervals

Use $a=0$ and the [two cokernel computations](../74-rank/relative.md).
In degree 199 one obtains
$$
 \begin{aligned}
 k^0_{26,30}(199)&\ge 2+A_{28}+c^0_{26,30}(198),\\
 k^0_{30,33}(199)&\ge A_{32}+c^0_{30,33}(198).
 \end{aligned}
$$
The first two contributions on the right concern adjacent
involutions which cease to lift through some layer in $28,29,30$
and $32,33$, respectively. Thus $a+b=24$ would require at least
three such independent classes in the first interval and one in
the second. On the other side in degree 201,
$$
 \begin{aligned}
 k^0_{27,31}(201)&\ge 2+A_{28}+c^0_{28,32}(202),\\
 k^0_{31,34}(201)&\ge A_{32}+c^0_{32,35}(202).
 \end{aligned}
$$
These are necessary conditions on finite group ranks.
They do not establish that the available ranks are insufficient.

## All adjacent doubles lift at the late cuts

Use $G=\pi_{200}(S^3)_{(2)}$ as in the [late cuts](cuts.md).
At one pair of adjacent cutoffs the finite comparison has a
stronger consequence. For $0\le a\le32$ we have
$$
 \boxed{\begin{aligned}
 2F^a A_{36}(201)&\subseteq
    \operatorname{im}(J F^a G\to A_{36}(201)),\\
 2F^{a-1} A_{35}(199)&\subseteq
    \operatorname{im}(R F^a G\to A_{35}(199)).
 \end{aligned}}                                               \tag{2}
$$
In particular **every** double in either finite group lifts all the
way to the corresponding actual group. The lift need not be a
double in that group.

To prove this write $I=I_{35}(200)$ and $L=\operatorname{im}(G\to I)$.
The late cuts give $I=L\oplus K$ with $K=F^{35}A_{35}(200)$
on the four terminal symbols $1,4,16,32$. Write $\pi$ for reduction
modulo $2A_{35}(200)$. Then
$$
        \pi K=\langle\pi 4,\pi 16,\pi v\rangle,\qquad
        v=1+4+16,\qquad \pi v\in\pi F^{32} L.
$$
Indeed $32$ is a double. Both $J$ and $R$ kill this symbol and
all other doubles at the cut. They kill $4$ too. For $R$ use
$RJ=0$ and the [terminal image](finite.md#rank-consequences-for-degree-200)
$J(Y_{34}[2])=4$ modulo $32$ in the absolute group. For $J$ use
the two primary columns into $Z_{36}$, with $Z$ denoting degree 201,
$$
              J(4)=0,\qquad J(16)=Z_{36}[16].
$$
Here the right side means the image of the layer symbol in the
absolute cut. The second differential from $Z_{36}[16]$ has bit
$32$ at $X_{38}$. This detects failure to lift through 38 in the
absolute group, since a change of lift at 37 has zero first
differential. On the other hand every double in $A_{36}(201)$
lifts through 38. Indeed the double of the obstruction in
$\pi_{200}P[37,38]$ is zero, since the primary $Sq^1$ column from
$X_{37}$ is zero.

Now each of the involutions $u_i,v_j$ in the absolute argument
for (1) has $J$-image either a double or zero. Neither can
therefore have a nonzero coefficient of $16$ modulo $\pi L$ and
$\pi 4$, since $J L$ lifts through every layer. This proves (2)
by applying $J$ to each $u_i$ and $R$ to each $v_j$. The
filtration bound holds since replacing $\pi v$ by a class
from $\pi F^{32} L$ preserves any prescribed start at most 32.
For a larger start the conclusions with $a=32$ still hold.

There is a simultaneous bound for all $a$ between 20 and 35.
With $S_t,h$ as in the [joint count](../74-global/) and
$\chi=\dim\langle\pi v\rangle$, put
$$
     m_a=\dim 2F^a A_{36}(201)+\dim 2F^{a-1} A_{35}(199).
$$
Then
$$
 \boxed{m_a\le
 \begin{cases}
     h+1-z_{23}+S_{21} &20\le a\le21,\\
     h+1-z_{23} &22\le a\le23,\\
     h &24\le a\le30,\\
     S_{32}+S_{34} &31\le a\le34,\\
     \chi &a=35 .
 \end{cases}}                                                \tag{3}
$$
In fact modulo doubles all the $u_i,v_j$ remain independent
after also dividing out $4$, by the very same two tests.
The available dimensions are therefore bounded by
$\dim(\pi F^a L+\langle\pi v\rangle)$. The [three Moore tests](cuts.md)
give the last three lines. For the first two, there is only one
allowance at 23 besides the one possible endpoint at 21 by
[§73](../73-doubles/#candidate-list), and a double at 21
does not contribute.

For $a=20$ the second line of (2) also gives
$$
 \dim 2F^{19} A_{35}(199)\le
    4-A_{28}-A_{29}-A_{30}-A_{32}.
$$
Indeed $R F^{20}G\subseteq F^{28}\pi_{199}S^3_{(2)}$ by §73
and the right side is the [adjacent count](../74-outgoing/)
from 28 through 35. Thus $a+b=24$ requires $2F^{19} A_{35}(199)=0$,
$\dim 2F^{20} A_{36}(201)\le 1-z_{23}$ and $m_{24}=0$.
The high values of these ranks are still unknown.

The two terminal $J$ columns and the obstruction at 38 are checked
by running `python3 -B math/74-theory/left.py` and
`python3 -B math/74-theory/cuts.py` from the repository root.
