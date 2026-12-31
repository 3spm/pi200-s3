# A calibration of the mixed column on the unit 8 at 19

Use the [finite EHP sequence](../74-theory/finite.md),
the [marked stable Hopf comparison](mixed_scalar.md) and the
[primary comparison diagrams](c20shift.md). Use $X,Y,Z,W$ in
ordinary degrees $200,199,201,202$ respectively, and $U,V$ in
stable stems $196,197$. These are original coordinates. Let
$$
                K_j=\operatorname{fib}(B_j
                 \xrightarrow{\text{projection}} B_{j-2}
                 \xrightarrow{F=\sigma H} L_{j-3}).
$$
The two blocks in physical degree 201 at grade $s$ are
$Z_s,V_{s-3}$. We use the signed diagram with
$$
                    [Sq^2]F(X_{18}[2])=0
                          \quad\text{on }V_{17}[1,2] .         \tag{1}
$$
This is the mixed gap-two coefficient in the chosen marked
coordinates. The [column checks](fz20.hpp) include (1).
We will obtain a test class through grade 22 with
$$
\begin{array}{c|ccc}
 &Z_{19}&V_{16}&[1],[2]\text{ of }V_{17}\\ \hline
 \text{input}&8&0&0,0\\[2pt]
 & [2]X_{23} &[16]X_{23}& [2]U_{20}\\ \hline
 \text{obstruction}&0&1&0
\end{array}                                                       \tag{2}
$$
Only the indicated coordinates are asserted. In particular the
$U_{20}$ bit is read on the marked obstruction before taking
its absolute stable image.

## Constructing the obstruction

Take $x$ from $X_{18}[2]$ through 20. Its connecting class $y$
starts on $Y_{21}[20]$ by [the unit column](../66-hidden19/)
and extends over the tail. At accelerated cutoffs $Jx$ starts
on $Z_{19}[8]$ and goes through 21. Its obstruction from 22
is $J y$, up to sign. The initial page-two symbol of $Jy$ is
zero. Choose an adjustment $\gamma$ on the terminal layer at
21 to lift $Jx$ through 22. In lambda coordinates it satisfies
$$
                        d\gamma=j y_{21}
$$
where $j$ denotes left insertion of $\lambda_1$, and $y_{21}$
here denotes the cocycle on the accelerated layer.

Write $D,G$ for the two homotopy entries from the first ordinary
block into the stable and second ordinary targets, respectively,
in [the six-block calculation](c20shift.md). Thus $D$ there is
called $K$. The symbols of $F\gamma$ and $R\gamma$ are respectively
$D(20)=0$ and $G(20)$ modulo unit 1 in $X_{21}$, also zero.
Indeed $H\gamma$ is a five-sphere cocycle with connecting class
$Y_{21}[20]$, by the [algebraic cone](../74-theory/lambda.md).
The choices of $\gamma$ change these two symbols by the
corresponding columns on $Z_{21}$, zero for the first and in the
line on unit 1 for the second. Thus $F\gamma$ is a first boundary
and $R\gamma$ has zero second obstruction by
[the ordinary columns](../44-doubling/ordinary28.txt).

Give $Jx$ the lift in the marked fibre coming from $HJ=0$.
The adjustment at 21 affects the stable condition through 20
only by $F\gamma$. Its first boundary is cleared by a change of
the null at stable grade 19. This leaves the marked obstruction
at physical grade 23 with zero stable symbol. To check the ordinary
component, the adjusted connecting class starts at 23. Its bit 16
is one by [the comparison at 20](at20.md#applying-the-comparison).
In the notation there the input has $(a,b,c')=(0,0,1)$, so the
right column reads one and the sum of left and right reads zero.
The adjustment at 21 is included in that readout.

For bit 2 apply $qH$ before returning along the
[comparison $c$](../74-theory/power.md). The unadjusted
connecting class is killed on the relative interval from 22 by
$HJ=0$. The adjustment contributes the connecting class of
$qH\gamma$ from 21. Its page-two class is the indicated $R\gamma$
under $c$. Since its second obstruction vanishes, the image is
zero through 23 on the interval from 22. Hence the initial class
of the ordinary obstruction at 23 is killed by $R$ on page two.
The comparison uses the image through 23 of classes from 23
extending through 24, with 22 adjoined. There are no second
boundaries from 21 in that image. The primary row of
$R:X_{23}\to Y_{23}$ reads precisely bit 2. This proves the
obstruction part of (2).


## Retaining the stable coordinate at 17

The marking and the split layers in the definition of $K$ matter
for this step. Work with the
[positive-gap images](../66-hidden19/#retaining-three-layers).
The lift of $Jx$ just constructed, before its adjustment at 21,
has zero stable component on the split two-layer interval
$K[19,20]$. Indeed the comparison $HJ$ gives a null from stable
grade 18 onward. The split over this two-layer interval uses
only stable grades 16 and 17. The adjustment at 21 and the
higher correction of the null do not affect these grades.

The assertion on a *two-layer* splitting need not be preserved
by passing to minimal representatives. To compare it with the
splitting in the signed calculation, use a right product as
follows. Choose a lift $x'$ of the restriction of $x$ to
$K[18,20]$ with zero stable component on the first layer.
It exists since the primary column of $F$ on $X_{18}[2]$ is
zero. More explicitly, on this interval $F$ sees only $x_{18}$
and its image at 17 is a first boundary. Null it using grade 16.
Take the right product in
$$
 Q_K(17;18,19;20)\xrightarrow{e}Q_K(18;19,20;21).
$$
In the minimal coordinates $ex'$ starts on $Z_{19}[8]$ with
zero $V_{16}$ component. Its $V_{17}$ bits 1 and 2 can both
be taken zero. In the cone of $\eta$ use the prescribed
ordinary input at 18, zero stable input there and zero auxiliary
on top at 18. The mixed contribution at 20 is (1). A stable
correction at 19 contributes by the primary right product on
$U_{16}$, which misses both bits. The ordinary correction at 19
has no primary incidence across the blocks. This uses the signed
cone evaluation on two layers. The possible path of two first
arrows across blocks is absent by the diagonal first matrix.
The cone gives a representative with the stated coordinates,
and a change from the adjoined layer at 18 may be cleared by
a connecting class over the full tail.

We next compute the difference between this right product and
the lifted left product. Write $r$ for right multiplication by
$\lambda_1$ in the free lambda resolution. On the accelerated
side choose the first symbol of $x$ to be a cocycle $v$ in the
class $X_{18}[2]$. Use $f=\sigma H$ on the lambda complex.
Take cochains $u,w$ such that
$$
             du=fv,\qquad dw=rv+jv .
$$
The first is the choice of null at grade 16 above. The second
exists by equality of the primary right and left columns. In the
split $K[19,20]$ the right product has stable symbol $ru$ at
17. For detail, the map defining the fibre between these three
layers factors as a map of single layers $f$ from 18 to 17.
On projecting to the first weights this map is linear in
simplicial vector spaces by the [restricted Lie
description](../74-theory/finite.md#the-accelerated-stages).
The use of the suspension parameter in stabilizing takes
the adjoint of a linear map at each parameter. Thus $f$ acts
separately on both cells of the cone of $\eta$. Null the lower
cell contribution $fv$ by $du$ as before and take zero upper
auxiliary at 18. The upper contribution from $f$ is zero, and
that from the first differential on $u$ is $ru$, by the free
lambda differential evaluated on the two cells. This uses no
cycle condition on $u$.
In the ordinary component change $rv$ to $jv$ using the
connecting class of $w$ on the adjoined $K$ layer at 18.
This adds $fw$ to the stable symbol at 17. The mixed contribution
is $f$ because on the three layers the map defining the fibre
factors from the first layer to the last. The remaining
difference starts at physical grade 20 and has stable symbol
$$
                             ru+fw .                          \tag{3}
$$
It is a cycle since $fr=rf$ and $fj=0$. The ordinary symbol of
this difference at 20 is unrestricted. The changes of $u,w$
add images from $r U_{16}$ and $F W_{18}$, both zero on the
tested coordinates.


## A primary calculation of the difference

In the [primary transfer](c20cone.md) take $i,p$ into and out
of the lambda resolutions and $S$ with $dS+Sd=1+ip$. Use the
ordinary and stable resolutions as appropriate. We may take
$v=i x_0$ with $x_0=X_{18}[2]$. Denote contraction on operations
against $\xi_1^2$ by a dot. It is a derivation because that
monomial is primitive. On the scalar cochains the contraction of
the lambda differential is $r$, and the contraction of the
minimal differential is the primary right product $e$. The two
comparison equations therefore give
$$
 d\dot i=ri+ie,\qquad \dot p\,d=pr+ep
$$
on the scalar complexes. These are also the two-cell Cartan
formulas of [the Moore comparison](../57-moore/#the-comparison-on-two-units)
with $Sq^2$ on the cone of $\eta$. The map $f$ projects a
leading letter and is scalar. Thus in $F=p f i$ we have
$\dot F=\dot p f i+p f\dot i$.

Take $u=S f i x_0$ and $w=\dot i x_0+S j i x_0$. Their
differentials are as required since $F x_0=0$ and
$e x_0=J x_0$. It follows that
$$
 p(ru+fw)=\dot F x_0 + p f S j i x_0+e p u.
$$
The last term misses the tested coordinates. The
[primary check](c19cal.py) gives
$$
                  \big[\dot F x_0+p f S j i x_0\big]_{1,2}=0.
$$
Here the two terms are computed on one system of comparison
maps, using $\delta(p f S j i)=FJ$. There is no assertion that
either summand vanishes separately.

Consequently the difference in (3) misses both tested bits.
It starts in physical grade 20, whose symbols are preserved
modulo first boundaries by the comparison. This compares the
two products in $Q_K(18;19,20;21)$. For the higher obstruction
use the image through 21 of the lift through 22. Its obstruction
at 23 on page two is taken modulo second images from physical
grade 21. Such changes at 21 do not affect the tests in (2)
except possibly other stable bits. In particular the
[projection](fz21.md#the-first-table) admits all corrections
at physical grades 21 and 22. Any connecting adjustment from
18 used to choose the calibrated representative through 20
extends to the tail. Thus one may use a signed representative
of the lifted left product with the two initial zeros in (2).

## Applying the table

Use [the initial table](fz21.md#the-first-table) with
$x_8=1$, $x_{16}=0$ and $v_1=v_2=0$. The obstruction
$[2]X_{23}=0$ gives $w_1+w_4=0$, and the obstruction
$[16]U_{19}=0$ then gives $w_{16}=0$. The test $[2]U_{20}=0$
with the calibrated coefficient $\kappa=1$ gives
$w_8+w_{16}=0$. Now the value one on $[16]X_{23}$ proves
$$
                              \alpha=1.
$$

## Replay

Run the two primary checks from the root with assertions enabled.

    python3 -B math/75-h/c19cal.py
    python3 -B math/75-h/c20shift.py

The first uses the two free comparison systems of
[the primary check at 20](c20cone.py), with positions from
188 through 202 and grades 15 through 23, retaining operation
degrees through nine. It checks the primary $R$ row at 23
separately. The second supplies the two upper-end calibrations
for the adjustment at 21.
