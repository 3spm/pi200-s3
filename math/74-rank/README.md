# Computing the doubling rank from the adjacent EHP maps

Work at two and in high degrees. Write $A_n=\pi_n(S^3)_{(2)}$,
$C_n=\pi_n(S^5)_{(2)}$, $K_n=A_n[2]$, $B_n=2A_n$ and
$\ell U=\log_2|U|$. Use $b_n=\dim B_n$ and $a_n=\dim K_n/B_n$.
Take the [EHP and bundle maps](../prime2-dec20/identities/power.md)
and the [Hopf identities](../prime2-dec20/identities/operations.md)
of the project. Thus $H$ is the second James–Hopf map, $q$ is the
connecting map of the $SU(3)$ bundle, $Jx=\eta_3 Ex$, $e$ is right
composition by $\eta$, $D=e-J$, $R=qH$ and $JR=eR=2$.

In degree 200 there is also an [exact finite test](finite.md).
The rank of $(Hx)\eta_{200}$ in a single cokernel of the two
functorial stages for $SU(3)$ and $S^5$ is $b_{200}$.
An [alternative using four finite images](cuts.md) expresses
both $a$ and $b$ using only the adjacent groups in degrees
198 and 199 on $S^3$ and 200 and 201 on $S^5$.
A [pair of simultaneous obstruction ranks](flags.md) computes
both parameters in eleven binary coordinates below filtration 35.
The [primary product calculation](products.md) isolates six of these
coordinates, including the one removed in [§74](../74-global/).
The [two relative cokernels](relative.md) have combined doubling
rank $2+A_{28}+A_{32}$. At [rank one](../74-global/rank-one.md), $a+b=25$ requires their
direct sum to be $(\mathbb Z/4)^4\oplus(\mathbb Z/2)^7$.
The [comparison through the full tail](shared.md) puts the same
two tests into one restriction map. Its kernel on the obstruction
groups is exactly the subgroup killed by two.
The [finite power identity](correction.md) removes the correction
from $eR=2$ on the accelerated stages by collecting the mixed
brackets in the Hopf insertion.
Applying it to [seven pinches at three cutoffs](joint.md) gives
$g\ge25+t_{27}+t_{31}+t_{35}$. Equality at 25 would require all
seven pinches to vanish. The [Hopf images through 21](prefix.md)
give the reverse bound $g\le28+t_{27}+t_{31}+t_{35}$ and force
$2F^{20}G_{32}=0$.

The [stable Moore calculation](h4.md) is a supporting result
about the incoming images at $M(195,20)$. The fifth differential
on $M(196,15)[6]$ pairs to zero with the test $[25]$. The proof
uses the Moore lift of $\sigma^2$ and a signed calculation on its
two successive Hopf cones. This result alone does not decide $r$.

## A single matrix for the generator count

Use the 2-local EHP sequence for the two-sphere, identifying its
high homotopy groups with those of the three-sphere by the Hopf fibration.
The relevant exact sequence is
$$
 C_{n+1}\xrightarrow{\phi_{n+1}} A_{n-1}
 \xrightarrow{J} A_n\xrightarrow{H} C_n
 \xrightarrow{\phi_n} A_{n-2}.
$$
Put $I=\ker\phi_n$, $V=\operatorname{im}\phi_{n+1}$ and
$I_0=I\cap q^{-1}V$. Form the homomorphism
$$
 M_n\colon C_{n+1}\oplus C_n\longrightarrow A_{n-1}\oplus A_{n-2},
 \qquad M_n(w,v)=(\phi_{n+1}w+qv,\phi_n v).
$$
Let $m=\ell\operatorname{im}M_n$ and $p_j=\ell\operatorname{im}\phi_j$.
Then
$$
 \boxed{\begin{aligned}
 b_n &= m-p_{n+1}-p_n,\\
 a_n+b_n &=\ell A_{n-1}+\ell C_n-m .
 \end{aligned}}                                                     \tag{1}
$$
In particular the maps needed in (1) have no $A_n$ as source or target.
The three image sizes are measured by log-order, even if the images
have exponent greater than two.

Indeed $HA_n=I$, $B_n=JqI$, $\ker J=V$ and $HK_n=I_0$. Consequently
$$
 b_n=\dim\frac{qI}{qI\cap V},\qquad
 a_n=\dim I_0+\dim\frac{A_{n-1}}{V+qI}.
$$
For the second formula apply $H$ on $K_n/B_n$. Its kernel is
$JA_{n-1}/JqI$. All these dimensions are binary since $2H=2J=0$.
Projecting $\operatorname{im}M_n$ onto the second coordinate gives
image $\operatorname{im}\phi_n$ with kernel $V+qI$. This proves (1).
In particular $b_n=0$ exactly when every $qv$ with $\phi_n v=0$
belongs to $\operatorname{im}\phi_{n+1}$.

## Separating the contributions to the rank

Let $H_4\colon C_n\to\pi_n(S^9)_{(2)}$ be the next second James–Hopf
map. Let $\nu_4$ be the quaternionic Hopf map and $\nu_5=E\nu_4$.
Set
$$
 P=B_{n-2}\cap\phi_n(\nu_5 E\pi_{n-1}(S^7)_{(2)}).
$$
There is an exact sum of three nonnegative ranks
$$
 \boxed{\displaystyle
 b_n=\dim J^2 K_{n-2}
   +\dim\frac{P}{P\cap 2(\ker J^2|_{A_{n-2}})}
   +\dim\frac{H_4 I}{H_4 I_0}.}                                  \tag{2}
$$
Here $J^2$ means the composite of the two successive maps.

To prove it put $L=Jq=(\eta_3^2)_*$ as in the
[left multiplication calculation](../prime2-dec20/identities/power.md).
Filter $LI=B_n$ by $L(E^2 K_{n-2})$ and $L(I\cap\ker H_4)$.
Since $\phi_n E^2=2$ and $q E^2=J$, the first term is $J^2 K_{n-2}$.
The top quotient is $H_4 I/H_4 I_0$ by $\ker(L|_I)=I_0$.

For the middle step use 2-local EHP at the four-sphere and the
quaternionic Hopf fibration to get
$$
 \ker H_4=E\pi_{n-1}(S^4)_{(2)}
          =E^2 A_{n-2}+\nu_5 E\pi_{n-1}(S^7)_{(2)} .
$$
Indeed the connecting map of $S^3\to S^7\to S^4$ retracts suspension
up to sign, since the bundle is classified by the bottom inclusion
$S^4\to BS^3$. Its kernel is the image of $\nu_4$.
The [low identities](../prime2-dec20/identities/operations.md)
$\eta_3\nu_4=\nu'\eta_6$ and $\eta_3 E\nu'=0$ give
$\eta_3^2\nu_5=\eta_3 E(\eta_3\nu_4)=0$. Hence
$$
 L(I\cap\ker H_4)=J^2\{y\in A_{n-2}:2y\in P\}.
$$
The map $2y\mapsto J^2 y\bmod J^2K_{n-2}$ on $P$ is well defined
and has kernel $P\cap 2(\ker J^2|_{A_{n-2}})$. This proves (2).

## A simultaneous test for the extreme pairs

Specialize to $n=200$, with $G=A_{200}$ and $a=a_{200}, b=b_{200}$.
Use the [filtration and endpoint bounds](../73-doubles/). Put
$$
 W=F^{24}G,\quad T=F^{37}G,\quad
 Y_0=J^{-1}W,\quad Y_1=J^{-1}T,\quad
 h=\dim\frac{W+B_{200}}{T+B_{200}} .
$$
By $2W=0$, $h$ counts the surviving dimensions at the last three
possible endpoints unused by doubles. The split high involution
is removed by $T$. We have
$$
 \boxed{\begin{aligned}
 h&=\dim\frac{HW}{HT}+\dim\frac{Y_0}{Y_1+(Y_0\cap qI)}\\
  &\ge\dim\frac{HW}{HT}
      +\dim\frac{(D,J^2)Y_0}{(D,J^2)Y_1}.
 \end{aligned}}                                                    \tag{3}
$$
Indeed $H$ induces a surjection from the quotient defining $h$
onto $HW/HT$. Every class in the kernel has a representative in
$W\cap\ker H=JY_0$ after subtracting an element of $T$.
For $y\in Y_0$, $Jy\in T+B_{200}$ exactly when
$y\in Y_1+qI$, by $JqI=B_{200}$. Intersect with $Y_0$.
The joint map in the inequality vanishes on $qI=RG$ by
$DR=0$ and $J^2R=2J=0$. The joint rank accounts for any overlap
between the two tests.

In fact the [periodic detector](../03-structural-adams/evidence/seed.md)
is nonzero on $HT$. Here we use the
[filtration of the detected class](../03-structural-adams/03-application.md#3-a-second-obstruction-from-the-filtration-of-a-split-class)
and the fact that $T$ has order two. Thus $\dim HT=1$ and
$T\cap \operatorname{im}J=0$. In particular
$Y_1=\ker J=V=\phi_{201}C_{201}$ and
$(D,J^2)Y_1=(eV,0)$.

For clarity, let $S_t$ count surviving dimensions at each of the five
endpoints unused by doubles, and put $S=\sum S_t$. Denote the five
additional incoming ranks in increasing order by
$(d,k,j,p,q')=(i_{18},i_{21},i_{30}-1,i_{32},i_{34})$.
Thus $S_{30}+S_{32}+S_{34}=h$ and $S_t$ plus the corresponding
additional incoming rank and $c_t$ is one. By the
[adjacent quotient count](../74-outgoing/) we have
$a+b=29-U+S$ with $U=\sum_{13\le t\le35}z_t-17$.
The [shared rank bound](../68-rank21/#numerical-consequence) gives
$U+c_{21}\le4+p+q'+d$. The [rank calculation](../74-global/rank-one.md)
gives $r=1$, so $U\le2+p+q'$. Write $g=a+b$. Substitution yields
$$
 a\ge 22+2h+2S_{18}+2S_{21}+d+k+j,\qquad
 g\ge25+S+(1-p)+(1-q'),\qquad b\le5-h .
$$
In particular **$a\le23$ or $b=5$ forces both $HW=HT$ and
$(D,J^2)Y_0=(D,J^2)Y_1$**.

## Exact projection at a fixed high rank

The [49-pair checkpoint](../74-global/pairs.csv) has 1,125
[refinements](../74-global/signatures.csv) with $r=1$.
The projection of these refinements at $h=0,1,2,3$ is exactly
$$
 \boxed{\begin{aligned}
 0&\le b\le5-h,\qquad a\ge22+2h,\\
 25+h+\max(0,h-1)&\le g\le\min(30+h,34-b-\mathbf{1}_{h=0}).
 \end{aligned}}
$$
For the lower bound on $g$ use
$(1-p)+(1-q')\ge S_{32}+S_{34}=h-S_{30}$.
For the upper bounds use $U\ge S_{18}$ and $U\ge1-S_{30}$,
with $g=29-U+S$ and $S\le5-b$.
The [integer check](check.py) verifies the reverse inclusion for
this projection. These are feasible rows of the count, with no
assertion about realization by homotopy groups.

| Exact $h$ | Minimum $g$ | Maximum $g$ | Number of pairs |
|---:|---:|---:|---:|
| 0 | 25 | 30 | 30 |
| 1 | 26 | 31 | 26 |
| 2 | 28 | 32 | 18 |
| 3 | 30 | 33 | 11 |

Thus $g=25$ requires $h=0$, $S=0$ and $p=q'=1$.
In the other direction $g=33$ requires $h=3$.
In the following counts the rows give lower bounds on $h$
and the columns give lower bounds on the sum in (2).

| $h$ at least | 0 | 1 | 2 | 3 | 4 | 5 |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 40 | 31 | 22 | 14 | 7 | 2 |
| 1 | 31 | 23 | 15 | 8 | 3 | 0 |
| 2 | 20 | 14 | 8 | 3 | 0 | 0 |
| 3 | 11 | 7 | 3 | 0 | 0 | 0 |

## Why the operation identities alone leave the ranks open

There are elementary algebraic models for arbitrary direct sums of
filtered cyclic groups in $A_n$. They obey the stated sphere operation
identities, EHP exactness in the displayed sequence and the ordinary
Moore exact sequence. They prescribe no adjacent chart data.

For a cyclic factor of order four use $A_{n-1},A_n,A_{n+1}$
generated by $y,x,z$ of orders $2,4,2$. The nonzero values are
$$
 Rx=y,\quad Rz=2x,\quad ey=Jy=2x,\quad ex=Dx=z .
$$
Set $N=0$. For a jump $(s,t)$ one may put $y$ anywhere in $[s,t-1]$
and $z$ in $[s+1,t]$, so $R$ preserves and $e,J,D$ raise filtration.
For any of the allowed jumps of [§73](../73-doubles/), choosing
$y$ at $s$ for $s<20$ and at 28 otherwise also gives the two
high-filtration implications there for $R$ and $2$.

Take $C_{n-1},\ldots,C_{n+3}$ generated by $h_y,h_x,h_z,v,w$
of orders $2,2,2,4,2$. Set $Hy=h_y$, $Hx=h_x$, $Hz=h_z$ and
$$
 \phi v=x,\quad\phi w=z,\quad E^2y=h_z,\quad E^2x=2v,\quad
 qh_x=y,\quad qh_z=2x .
$$
For the right product on $C$ set $eh_x=h_z$ and $ev=w$.
All omitted values are zero. These maps give the exact EHP sequence
above and $\phi E^2=E^2\phi=2$, $qE^2=J$, $qH=R$.
For an order-two factor take $A_n,C_n,C_{n+2}$ cyclic of order two
with $H$ and $\phi$ the respective isomorphisms, all else zero.

In both cases the ordinary Moore exact sequence is realized by
$E_m=(A_{m+1}/2A_{m+1})\oplus K_m$, with inclusion of the first
factor and projection to the second. The Moore doubling rule holds
since $eK_m\subseteq B_{m+1}$. The diagonal action of $e$ on
$E_{n-1}\to E_n$ has two independent images per order-four factor,
in agreement with the [Moore test](../prime2-dec20/identities/structure.md).
The map $u\mapsto(0,Ru)$ lifts $R$ to $E_{m-1}$ on $A_m$.

These models only delimit the conclusions from those identities.
They make no assertion of topological realization or compatibility
with the primary matrices of the project. A nonzero rank in (2)
or (3) would give a numerical exclusion. No such positivity is
assumed here.

Run `python3 -B math/74-rank/check.py` to verify the two finite
models, the cutoff arithmetic and the conditional counts.
