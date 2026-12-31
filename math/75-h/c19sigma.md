# The first two coordinates after stabilization

Use the notation of the [shifted comparison](c20shift.md)
and the [right product calibration](c19cal.md).
Here $X,Y,Z$ denote ordinary degrees $200,199,201$, and
$U,V,W$ denote stable stems $196,197,198$. Write $E$ for
stabilization on the ordinary block, $F$ for $\sigma H$,
$R$ for the ordinary $L_1H$ comparison and $h$ for the
stable $\eta$ comparison. We use original coordinates.
The symbols $\dot E,\check E$ denote contraction of the primary
coefficients of $E$ against $\xi_1^2,\xi_1$ respectively.
In the marked fibre for $E$ these are mixed gap-two entries.
All projections here are on units 1 and 8 at $W_{18}$, in
that order.

For $x\in\{X_{18}[2],X_{18}[4]\}$ we have
$F x=0$ on scalar cochains. Take the homotopy $T$ from
the [six-block calculation](c20shift.md#transferring-the-comparison),
retaining only the four blocks $B,U,X,W$. Its scalar on $x$
lands in $V_{17}$. Put $\epsilon_x=0,1$ for the respective
inputs. Then
$$
   hT x+\dot E(Rx)+\epsilon_x\check E x
       =\left(0,\epsilon_x\left([32]E X_{18}[4]+[32]E Z_{20}[16]\right)\right).
                                                               \tag{1}
$$
The two stable scalars on the right are in $V_{18}$ and
$W_{20}$ respectively.

## The lower null

We explain the meaning of (1) before choosing primary gauges.
Use $\rho=L_1H$, $f=\sigma H$, $g=\sigma$ and $\ell=L_1$
on the free lambda resolutions. These commute with the
differentials, and $g\rho=\ell f$.
For a cocycle $v=i x$ representing $x$ choose $u$ with
$d u=fv$. For $z$ starting on the right product $v\lambda_1$,
the initial null of $f z$ may be chosen as $u\lambda_1$.
The corresponding initial null of $g\rho z$ is
$\ell u\lambda_1$.

For detail on the change of ordinary representative, choose
$u=S f i x$ and $w=S\rho i x$, using the two contractions
of the [primary transfer](c20cone.md). We have
$$
 d w=\rho i x+i R x,\qquad
 d(\ell u+g w)=g i R x .
$$
Using $w\lambda_1$ on the ordinary block changes the
representative from $(\rho i x)\lambda_1$ to $(i R x)\lambda_1$
and the null to $(\ell u+g w)\lambda_1$. On passing to the minimal
resolutions the symbol of the null on the lower cell is
$p(\ell u+g w)=T x$. Its right product contributes $hT x$
on the upper cell, by the primary action of $\eta$ on stable
cohomology classes. More explicitly, right contraction of the
comparison $p$ satisfies $\dot p\,d=pr+hp$ on scalar cochains,
where $r$ is right multiplication by $\lambda_1$. The correction
of $(i R x)\lambda_1$ to $i e(Rx)$ uses $\dot i(Rx)$.
Thus the stable bit in minimal coordinates is
$$
 p r(\ell u+g w)+p g\dot i(Rx)
       = hT x+(\dot p g i+p g\dot i)(Rx)= hT x+\dot E(Rx).
$$
The use of right contractions with noncycles is as in
[the calibration at 19](c19cal.md).
The interpretation in the signed diagram therefore uses the
choice of mixed coefficient $\check E x$ in that diagram,
moving the last term on the left of (1) to the other side.

## Independence of gauges

The right product $e(Rx)$ is $h_0x$, equal to
$\epsilon_x X_{19}[8]$. Consider a homotopy $P$ changing
the primary $E$. On scalar cochains the change of $T$ is
$P R$, as follows by triangular conjugation of the four blocks.
The change of the left side of (1) is
$$
 hP R x + hP R x + P e(Rx)
       +\epsilon_x(h_0 P x+P h_0 x).
$$
This is zero on the tested bits, since
$h_0:W_{17}\to W_{18}$ misses both.
A homotopy on $R$ changes $T x$ by an image from $E X_{17}$.
A homotopy on $F$ or a change of $u$ gives an image from
$h U_{16}$. Both images miss units 1 and 2 of $V_{17}$,
and the two $h$ rows from $V_{17}$ to $W_{18}$ are precisely
those bits. A homotopy on $h$ contributes by $F x=0$.
A homotopy on $T$ does not affect its scalar.
An additional change of the preceding ordinary null acts by
$E Z_{18}$, also zero. Thus one may work with normalized
comparisons and then use (1) in any marked gauge.

## Finite test

Use the $B,U,X,W$ positions of
[the shifted comparison](c20shift.md#transferring-the-comparison)
with $188\le n\le201$, $17\le s\le24$ and operation
degree through eight. We keep the same three primary systems
as there. For $E$ at ordinary grade 16 the inputs are left free.
The additional [stable columns](estables.md) include the
grade-17 differential into grade 16. Only the dimensions and
outgoing columns are needed at the added grade-16 cells.
Among the added cells at grade 16 only those in $W$ at
stems 199 through 201 are used, and only for the grade-17
stable differential after the comparison $E$ or $T$.
No incoming columns to those grade-16 cells are needed by
the four-block equations. As in the six-block test, new
comparison entries beyond the calibrated ceilings are free.
Normalize the three primary comparisons, and solve
$\delta T=ER+hF$. The [test](c19sigma.hpp) checks (1) by
reducing products in the resulting system. It also checks
the scalar columns and primary rows used in the gauge argument.

Run from the root with assertions enabled.

    python3 -B math/75-h/c19sigma.py
