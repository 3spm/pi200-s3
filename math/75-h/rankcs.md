# The rank at 19 after the lift on 12

Use [the rank notation](dr17.md), the columns in [the calculation at
20](dr20.md) and its hypotheses. Use the
[lift of $Z_{18}[12]$ through 34](sigcross.md). All intervals have inclusive endpoints. Write
$K_s=\ker(V\to C_s)$ in coordinates $\pi u,\pi g=\pi v$, and let
$L$ be the column space in (2) of the calculation at 20. Thus
$$
 L=\langle (k,0),(b_0,0),(b_1,0),(t_8,\theta_8),
                                  (t_{16},\theta_{16})\rangle.
$$
Only the two ordinary starting bits on $X_{19}[1,16]$ remain.
Set
$$
 E=\{(p,q):cq=0,\quad a_1p+a_{16}q=0\ \text{if }\alpha=0\}.
$$
Then there is a well-defined linear map $\Phi:E\to V/L$ with
$$
 \boxed{\quad r_{19}=\dim L+\operatorname{rank}\Phi,\qquad
     d_{19}=r_{19}+
       \begin{cases}2&\alpha=1,\\ \sigma&\alpha=0.\end{cases}\quad}
$$
In particular, when $\theta_8=\theta_{16}=0$, any relation with
nonzero $v$ coefficient from 19 requires a **nonzero** pair in
$E$ on units $1,16$ of the half. If $a_1=c=1$ and $\alpha=0$,
there is no residual test at all and $r_{19}=\dim L$.

## Three incoming halves

Write $X[i,j], Z[i,j]$ for ordinary homotopy in degrees 200 and 201.
Take $z\in Z[13,18]$ whose initial symbol is zero or $Z_{13}[40]$.
Then in this **relative** group
$$
                 2z=\epsilon Z_{18}[12]+d Z_{18}[128].
$$
To check this, use the [ordinary placement](compat.md) for the
Moore extension on $P_{201}$. Allow **all** bottom changes from
14 through 17. In particular the lift of [§72](../72-incoming19/)
transfers here by its initial symbol and its ordinary obstruction
at 19 alone. The changes in [the placement](../../A_28.md#a28T14)
and the extra change at degree 186 leave $Z_{13},X_{19}$
unchanged. No higher signed coordinate of that lift is transferred.

Write $z_0,u',v',w'$ for the coefficients of $Z_{13}[8]$,
$Z_{14}[16]$, $Z_{14}[8]$, $Z_{15}[1]$. The scalar tests on
$X_{16}[4],X_{17}[2],X_{17}[4]$ read $u',u'+v'+w',u'+v'+z_0$,
so $u'=0$ and $v'=w'=z_0$. Use auxiliary $z_0 W_{13}[2]$.
At $Z_{15}[8],Z_{16}[8],Z_{17}[1],Z_{18}[2]$ the resulting
readings are $0,u',u'+v'+w',u'+v'+w'$. All other readings
through 17 vanish except possibly $Z_{17}[4]$. Clear it using
$W_{14}[2]$. At 18 bit 1 vanishes, bits 4 and 8 agree, and
bit 128 reads just the coefficient at $Z_{17}[2]$.

The [joint check](rankcs.hpp) includes the three scalar tests,
all upper tests through 17 and units $1,2,4,8,128$ at 18.
The contributing inputs are minimal, the reached outputs form
an antichain and all intervals across are direct or empty. Thus
the [projection rule](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
allows these choices on the given bottom. As in [the right
product calculation](erqk.md), clear 32 by the connecting
representative of $W_{13}[1]$ corrected at 17 by $W_{14}[2]$,
then 16 and 64 by $W_{15}[1],W_{16}[2]$. The same check verifies
the columns. They preserve the asserted zeros and equality of 4
and 8. This gives the displayed formula by the Moore cofibration.

The direct check also gives a lift from $Z_{17}[2]$ through 19
whose double through 18 is $Z_{18}[128]$. Add this lift if
necessary, without changing the obstruction at 19. Use the
following three sources through 18.

* $Z_{16}[1]$ hits $X_{19}[2]$.
* $Z_{16}[16]$ hits $X_{19}[4]$.
* The source of §72 hits a mask in $\langle2,4,8\rangle$ with bit 8 set.

Take their connecting classes $y$ on $[19,37]$. Each $2y$ is
the connecting class of $2z$ and vanishes through **34** by
the lift of 12 on $[18,34]$ included into $[13,34]$.
By exactness it comes from $[35,37]$. Its symbol at 35 there
therefore belongs to the second kernel
$\langle 2,8,64,32\rangle$. The first three are second images
from 33. On $[19,35]$ the fourth is $2a_3$ for the lift on
$X_{33}[128]$ by [the terminal calculation](../74-theory/cuts.md#two-kinds-of-temporary-doubles).
Thus, **on $[19,35]$**, subtract $a_3$ from $y$ if needed
to get $2y=0$ in the ordinary group with the initial symbol
unchanged. The three resulting involutions span the incoming
symbols at 19. No lift of the modified halves through 37 is needed.

## Exhaustion and the residual map

For $(p,q)\in E$ use a half $x\in X[19,35]$ with those two
coordinates at 19 and $2x=\lambda u+\mu g$. Define
$\Phi(p,q)=(\lambda,\mu)\bmod L$.

First check independence. Subtract two such equations for the
same $(p,q)$. The two coefficients on the right can be reduced
modulo two by changing the difference of the halves by $u,g$,
preserving its symbol at 19. That symbol belongs to
$\langle2,4,8\rangle$. Subtract the three involutions as needed,
retaining the exact ordinary equation through 35.
The new half comes from $x'\in X[20,35]$. Its doubled equation
on $[20,35]$ may acquire a connecting term from $Z_{19}$.
But $2x'$ vanishes there through 31. Indeed remove $x_0,x_1$
as in [the exchange](v20.md#assembly). Their doubles vanish
through 31 by [the two columns](dr20.md), the connecting lift
at 22 has zero double on adjoining 20, and every remaining start
at 23 has zero double through 31 on adjoining 22. Hence that
$Z_{19}$ term lifts through 31, so its symbol is in
$\langle6,8,16\rangle$ by [the raw count](z19lift.md). After
pinch it gives only the last two columns of $L$, since 6 lifts
through 34. Its connecting class has a long lift, so the
same terminal calculation kills its pinch through 35. The residual
relation lies in $K_{20}\subset L$.
This proves independence.

Necessity of $(p,q)\in E$ follows since an actual lift through 35
has $D=\xi=0$ and the restrictions of these rows at 19 are as in
[the lower endpoint calculation](dr17.md#through-19-and-18).
Here $\xi$ kills later starts
[for either value of $\alpha$](xi.md#the-two-tests).
For existence, lift the prescribed symbol through 29 and take
a Moore extension from 19 by [the relative lift argument](h30B.md#removing-starts-from-18-on)
and [the involution criterion](h30invol.md). This gives
$\xi i^*=0$. If $\alpha=0$ it has $D i^*=B=0$ as well.
If $\alpha=1$ adjust the two latter bits by a map from 20
with $\xi i^*=0$, possible since $g_{20}=2$. By [the kernel
calculation](dr.md#the-two-tests-at-30) the connecting image
from the prefix through 23 into $C_{24}$ is $\pi(\lambda u+\mu g)$.

Here the resulting half can keep the specified bottom through 23.
Its bottom obstruction vanishes, so lift the bottom through 35.
Lift the null of its double specified on the prefix by the Moore
map, starting at twice this lift. The endpoint in the fibre
$B[24,35]$ is an ordinary class whose pinch is that connecting
image, up to sign. This is the path description of the Moore
connecting square. The discrepancy from $\lambda u+\mu g$
is therefore a double in that fibre. Subtract its half from
the lift. A change of sign is absorbed in the same way since
the pinches are killed by two. This supplies $x$ as required. Addition of halves
proves linearity and every relation in $K_{19}$ arises this way
modulo $L$. The formula for $d_{19}$ now follows from $g_{19}$.

Run `python3 -B math/75-h/rankcs.py` at the root with assertions enabled.
