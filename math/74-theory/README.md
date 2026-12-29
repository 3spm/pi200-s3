# A Moore comparison for two products before reduction mod 2

Write $A_n=\pi_nS^3_{(2)}$, $C_n=\pi_nS^5_{(2)}$,
$K_n=A_n[2]$, $B_n=2A_n$ in high degrees. Use the
[power](../prime2-dec20/identities/power.md),
[commutation](../prime2-dec20/identities/commute.md) and
[Hopf](../prime2-dec20/identities/operations.md) identities.
In particular
$$
 C_{n+1}\xrightarrow{\phi} A_{n-1}\xrightarrow J A_n
 \xrightarrow H C_n\xrightarrow{\phi}A_{n-2},
 \qquad E^2\phi=2,\quad qE^2=J,\quad R=qH,
$$
where $e$ is right multiplication by $\eta$ and $D=e-J$.
All results on mapping groups below concern actual spaces.
They make no assumption that EHP is exact at a finite Adams stage.
For the other versions see the [primary cone formula](lambda.md),
[finite exponent and image ranks](finite.md),
[power comparison on an obstruction quotient](power.md),
[two late cuts and three Moore classes](cuts.md),
[finite double suspension and involution lift](square.md) and
[simultaneous matching on obstruction intervals](matching.md).
For the last endpoint, see the [stable fifth differential](stable34.md)
and the [five-sphere obstruction to late halves](j34.md).

## An exact kernel identity

There is an equality **before** reducing products modulo two:
$$
 \boxed{x\in K_n\quad\Longrightarrow\quad eHx=E^2Rx.}       \tag{1}
$$
Consequently
$$
 \boxed{\ker(eH)=\ker(E^2R)=\{x:e x\in J A_n\}
        =\{x:D x\in J A_n\}.}                              \tag{2}
$$
The two operations in the first equality have equal ranks on
every subgroup, including every image filtration. Indeed
$q eH=q E^2R=2$, so vanishing of either forces $x\in K_n$.
Use (1) and $He=eH$ for the other equalities.

Here is a useful form of the homotopy fibre argument. Consider
a sequence of maps $\Omega V\to W\to U\xrightarrow f V$ with
$W$ the homotopy fibre. Use homotopy groups in abelian degrees.
Suppose $y\in\pi_j U$ has an extension
$v:S^j\cup_2e^{j+1}\to U$, and $fv=p^*t$ for
$t\in\pi_{j+1}V$, where $p$ pinches to the top cell.
Then there is a lift $z\in\pi_j W$ of $y$ such that
$$
       2z=\pm\partial t,\qquad
       \partial:\pi_{j+1}V\longrightarrow\pi_j W.
$$
Indeed represent $v$ by $y$ and a nullhomotopy of $y\circ2$.
A homotopy from $fv$ to $p^*t$ on the bottom gives a path
from $fy$ to zero and hence a lift $z$ of $y$. On the top disk
the same homotopy identifies $t$, up to orientation, with the
sphere obtained from the image of the chosen null and the path
on $fy$ precomposed by degree two. Trivializing the $U$ coordinate
of $2z$ by that null leaves exactly this sphere in the loop fibre.
If $2\partial=0$, the equality holds for every lift
and the sign does not matter.

Apply the argument to the fibre sequence of
$J:S^3\to\Omega S^3\langle3\rangle$ in the power calculation.
Its fibre in these degrees is $\Omega^2 S^5$, the map to $S^3$
is $\phi$ and $\partial=H$ under adjunction. Hence for an extension
$v$ of $y$ with $Jv=p^*t$,
$$
                   Ht=2z=E^2\phi z=E^2y.                    \tag{3}
$$
The equality uses $2H=0$.

For (1) take $P_n=S^n\cup_2e^{n+1}$, extend $x$ to
$u:P_n\to S^3$ and take $v=Ru$ on $P_{n-1}$.
Then $v$ extends $Rx$ and
$$
                      Jv=2u=p^*(ex)
$$
by the Moore identity $2_{P_n}=i\eta_n p$.
Now (3) proves (1). The same reasoning applies with any fixed
sufficiently suspended finite parameter on all spaces in the
argument, using the Moore factor for the displayed extension.

For clarity about the identity $JR=2$ on these sources,
$eR=2$ on them is proved in the
[Hopf operations calculation](../prime2-dec20/identities/operations.md#proposition-2-lifts-and-independent-checks).
Use $e$ there with the suspended Hopf map smashed with the
parameter. In the [commutation proof](../prime2-dec20/identities/commute.md)
the identity on each finite James stage can be pulled back
along the adjoint from the desuspension of the finite source.
The smash interchange gives this same $e$, and the James retraction
still proves injectivity of suspension into $S^3$. The other input
$2H=0$ follows from $E^2\phi=2$ and $\phi H=0$ after looping.
Thus $D=\nu'EH$ on these sources. The calculation of $Jq$ on
James summands is also an equality before precomposition by
the suspended adjoint. It gives $RD=JR$, and $RJ=0$ gives
$JR=Re=2$. We also use $DR=0$, which follows from $eR=JR$.

## What survives without a quotient on the five-sphere

Set $I=\ker\phi_n=H A_n$ and
$I_0=I\cap q^{-1}\ker J=H K_n$.
On $I$ put
$$
                     L=e,\qquad L'=E^2q.
$$
Then $L$ and $L'$ agree on $I_0$, and their common kernel
on $I$ is $I\cap q^{-1}\ker E^2$ by (1) and (2).
The difference defines an operation on *doubles*
$$
 \kappa:B_n\longrightarrow C_{n+1},\qquad
             \kappa(2x)=eH x-E^2Rx.                         \tag{4}
$$
Its image is in $2C_{n+1}\cap C_{n+1}[2]$. Indeed apply (1)
with a Moore parameter to the involution $p^*x$ on $P_{n-1}$.
This gives $p^*\kappa(2x)=0$ and the ordinary Moore sequence
identifies the kernel of $p^*$ with the doubles. The inclusion
in the involutions is immediate from $2H=2R=0$.
It follows also that $e\kappa=0$ since $2e=0$.

For any subgroup $U\subseteq A_n$ the following simultaneous rank
formula holds. Write $r_U=\dim(E^2R(U\cap K_n))$.
$$
 \dim eHU=\dim E^2RU=\dim 2U+r_U,\qquad
 \dim(eHU+E^2RU)=\dim 2U+r_U+
      \dim\frac{\kappa(2U)+E^2R(U\cap K_n)}{E^2R(U\cap K_n)}.       \tag{5}
$$
For the first equality apply $q$ and use (1) on its kernel.
For the second, the sum is generated by $E^2RU$ and
$\kappa(2U)$, and the latter lies in $\ker q$.

There is an alternative test with no $A_n$ in its source.
On $I$ the rank of $L-L'$ is a lower bound on $b_n=\dim B_n$.
It vanishes on $I\cap E^2 A_{n-2}$ because $eE^2=E^2e$ and
$E^2D=0$. This test may vanish even if $b_n>0$.

## The two squares have nested images

The formula $N x=\nu'E^3x$ gives a further identity on the *whole*
five-sphere group:
$$
 N\phi z=\nu'E(2z)=(2\nu')Ez=\eta_3^3Ez=J^2qz.             \tag{6}
$$
Here the first equality uses $E^2\phi=2$, the middle step uses
that $Ez$ is a suspension and the last one uses $Jq=(\eta_3^2)_*$.
The choice of generator $\nu'$ does not affect $2\nu'$.
Since $JR=2$, $RK\subseteq\ker J=\operatorname{im}\phi$.
Using $D^2=NR$ gives
$$
 \boxed{D^2 K_{n-2}\subseteq N(\ker J_{n-3})
             =J^2 q C_{n-1}\subseteq J^2 K_{n-2}.}             \tag{7}
$$
In particular $e^2 K_{n-2}\subseteq J^2 K_{n-2}$ too.
Thus the [earlier sum of the two square images](../prime2-dec20/identities/operations.md#what-can-be-counted)
is just the left square image. On the other hand,
$\kappa$ kills $J^2 K_{n-2}$. Indeed for $w\in K_{n-2}$
we have $E^2w\in I$ by $\phi E^2w=2w=0$.
Choose $Hx=E^2w$, giving $2x=J^2w$ and
$\kappa(2x)=(L-L')E^2w=0$.
Hence the following two ranks **can be added**:
$$
         b_n\ge \dim J^2 K_{n-2}+\dim(L-L')I.               \tag{8}
$$

There is a suspended expression for part of the second term.
Write $H_4:C_n\to\pi_n S^9$ for the next James–Hopf map.
Then
$$
 E(L-L')v=\pm[\iota_6,\iota_6]E^2 H_4 v.                    \tag{9}
$$
Indeed $E^3qv=\eta_6 E^2v$ by the
[comparison for $NR$](../prime2-dec20/identities/operations.md#proposition-1-a-pair-of-factorisations).
For $E(ev)-\eta_6 E^2v$ apply the
[calculation before desuspension](../prime2-dec20/identities/commute.md#a-commutation-formula-before-desuspension)
to $J(S^4)=\Omega S^5$ in place of $J(S^2)$.
Explicitly, on the suspension of a product of $k$ letters $S^4$
the evaluation gives the sum of the suspended projections and
the second Hopf map gives the sum over pairs of their smash products.
The singleton terms in the Hilton formula for the pinch composed
with $\eta_2$ cancel $\eta_6$ after smashing with the letters.
Each remaining pair gives $[\iota_6,\iota_6]$ on the two projections,
with the same sign since $S^4$ has even dimension. The suspended
product maps detect the identity by the same word stage splitting.
No desuspension of the resulting Whitehead product is used.
In the [three-rank formula](../74-rank/#separating-the-contributions-to-the-rank)
the rank of (9) on $I$ therefore bounds the *last* term from below.

## A secondary operation taking values in doubles

On $x\in\ker R_n$, extend $x$ to $u$ on $P_n$,
which is possible because $2x=eRx=0$. Write $Ru=p^*y$.
Then
$$
             p^*J y=2u=p^*ex=p^*e y .
$$
Applying $R$ to $ey-ex\in B_{n+1}$ gives $2y=0$.
Thus $e(\ker R_n)\subseteq J K_n$, since the remaining
ambiguity $B_{n+1}=JR A_{n+1}$ is already in $J K_n$.
The class
$$
       \delta_n(x)=D y\in B_{n+1}                             \tag{10}
$$
does not depend on the choices. Changing $y$ for a fixed $u$
adds a double and changing $u$ adds to $y$ an $R$-image
modulo doubles. Both are killed by $D$. This defines a homomorphism.
For $z\in K_{n-1}$ take an extension $w$ and put $u=ew$.
Then $R(ez)=0$ and $Ru=2w=p^*ez$. Hence $\delta_n(ez)=D^2 z$.
Its whole image is
$$
  \operatorname{im}\delta_n
    =D\{y\in A_n:p^*y\in R[P_n,S^3]\},
$$
since restricting any witness for $p^*y=Ru$ gives an element of
$\ker R_n$. The sum of this image with $J^2 K_{n-1}$ is contained
in $B_{n+1}$. No independence of those two images is implied.

## Simultaneous products of an arbitrary Moore lift

Write $E_n=[P_n,S^3]$. For any $x\in A_n$ choose $v\in E_{n-1}$
extending $Rx$, which exists because $2R=0$. Form
$$
 \Theta_n(x)=[(Jv-p^*ex,Dv)]
   \in(E_n\oplus E_n)/\{(p^*Jy,p^*Dy):y\in A_n\}.            \tag{11}
$$
A change of extension adds an element of the denominator.
This proves independence and additivity. If $2x=0$, choose an
extension $u$ of $x$ and take $v=Ru$. Then $Jv=2u=p^*ex$ and
$Dv=0$. Conversely the first bottom restriction of (11) is $2x$,
so $\Theta_n$ has kernel $K_n$ and rank $b_n$.

For $n=200$, (11) still has rank $b$ after projecting both
Moore components to any stage $T_{<s}$ with $s\ge35$ and
dividing by the projected denominator. Indeed the first bottom
restriction is the image of $2x$ at that stage, and
$B_{200}\cap F^{35}A_{200}=0$ by the
[endpoint theorem](../73-doubles/). This assertion uses projections
of actual maps throughout. It requires no functorial $R$ on
individual minimal stages.

## A filtered comparison in the adjacent group

Put $Y=A_{199}$, $G=A_{200}$ and $T=F^{38}G$.
The [endpoint calculation](../73-doubles/) gives
$T=F^{35}G$ of order two. In fact
$$
    T=e F^{38}Y,\qquad
    H T=E^2R F^{38}Y,\qquad \dim H T=1.                       \tag{12}
$$

To see this, use the
[detected generator](../03-structural-adams/evidence/seed.md)
$z=\nu'\eta_6 Ew$ with $w:S^{199}\to S^6$.
For $y=\nu'w$ we have $e y=z$. Indeed the two composites
$w\eta_{199}$ and $\eta_6 Ew$ become equal after two suspensions,
by the two orders for $w\wedge\eta_2$. They agree after one
suspension since the suspension on homotopy into $S^7$ is injective
by the H-space retraction. After postcomposing with $\nu'$ the
same retraction for $S^3$ gives the claim.

Use the [filtration-four choice of self-map](../03-structural-adams/evidence/filtration.md#choosing-the-self-map-and-the-seed-extension)
in $w$. The [unstable realization bound](../03-structural-adams/evidence/independence.md#a-realization-lemma-in-the-stable-range)
applies to the 23 maps $A_c$ for $c=15,23,\ldots,191$,
since $c+12\le 2c-2$. Thus $y$ has filtration at least $92$.
It is an involution because $w$ ends on the bottom inclusion
of $P_{199}$ in precomposition order. Since $H z\ne0$,
we have $e F^{38}Y=T$. Equation (1) gives $E^2R y=H z$,
and (2) gives equality of the two ranks on $F^{38}Y$.
This proves (12).

For $s=20,28,29,30$ define the ranks
$$
   \lambda_s=\dim E^2R F^sY-1
       =\dim\frac{H e F^sY}{H T}.                              \tag{13}
$$
The equality uses (2) and (12). In particular these can be tested
on $A_{199}$ with target $C_{200}$ via $A_{198}$, without any
calculation in the homotopy of the three-sphere in degree 200.
The operation $E^2R$ kills all $R$-images by (1):
$$
                      E^2R^2x=HeRx=H(2x)=0.                     \tag{14}
$$
It kills doubles as well. Set $Y'=F^{20}Y/F^{38}Y$ and let $P$
be the image of $R F^{20}G$ in $Y'$. This image is defined because
$RF^{20}G\subseteq F^{28}Y$. Thus
$$
 \lambda_{20}+\dim(P+2Y')\le\ell Y'.
$$

Write $S_t=1$ for state S in the
[projected signatures](../74-global/signatures.csv) and zero
otherwise. The following simultaneous bounds use the incoming ranks
$r,A_{28},A_{29},A_{30},A_{32}$ of the same signatures:
$$
 \begin{aligned}
 \lambda_{30}&\le\min(S_{34},1-A_{32}),\\
 \lambda_{29}&\le\min(S_{32}+S_{34},\lambda_{30}+1-A_{29}),\\
 \lambda_{28}&\le\min(S_{32}+S_{34},\lambda_{29}+1-A_{28}),\\
 \lambda_{20}&\le\min(1+S_{30}+S_{32}+S_{34},\lambda_{28}+3-r).
 \end{aligned}                                                  \tag{15}
$$
Indeed [§73](../73-doubles/#the-test-for-every-lift-from-28)
puts $e F^{28}Y$ in $F^{32}G$ and $e F^{30}Y$ in $F^{34}G$.
The [adjacent count](../74-outgoing/#counting-the-dimensions)
gives $F^{20}Y=F^{21}Y$, so $eF^{20}Y\subseteq F^{22}G$.
Besides $T$ and the last three endpoints, only one allowance at
23 remains in this interval. Since $H$ kills doubles, these give
the bounds on the target side of (15).

On the source side, the adjacent count gives the bounds $3-r$,
$1-A_{28}$ and $1-A_{29}$ for the lengths of the first three
intervals ending just before 28, 29 and 30, respectively. Beyond
30 the lone possible contribution comes from 32. In fact at 30 the
[removal by an $R$-image](../73-doubles/#finishing-the-comparison)
and the boundary account for the whole raw space, and (14) applies.
At 31 and from 33 through 37 all the raw cycles are already hit.
This proves the bounds in (15). The statements concern the actual
filtrations even when a remaining allowance is lost to a failure
of a raw cycle to exist.

For degree 200 the following are conditional upper bounds on the
number of pairs, imposing (15) on the [981 remaining refinements](../74-global/late_signatures.csv)
after [rank one](../74-global/rank-one.md) and [the late incoming bound](a29.md).
The columns give lower bounds for the sum of ranks in (8).

| Additional bound | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| None | 40 | 31 | 22 | 14 | 7 | 2 |
| $\lambda_{20}\ge1$ | 40 | 31 | 22 | 14 | 7 | 2 |
| $\lambda_{20}\ge2$ | 31 | 23 | 15 | 8 | 3 | 0 |
| $\lambda_{20}\ge3$ | 20 | 14 | 8 | 3 | 0 | 0 |
| $\lambda_{20}\ge4$ | 11 | 7 | 3 | 0 | 0 | 0 |
| $\lambda_{28}\ge1$ | 27 | 20 | 13 | 7 | 2 | 0 |
| $\lambda_{28}\ge2$ | 16 | 11 | 6 | 2 | 0 | 0 |
| $\lambda_{30}\ge1$ | 23 | 17 | 11 | 6 | 2 | 0 |

Run `python3 -B math/74-theory/filtered.py` from the project root
for the arithmetic. The positive rank in (12) has already been
subtracted in (13). No positive rank beyond that one has been
assumed for the unconditional list.
