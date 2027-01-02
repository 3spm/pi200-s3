# An unrestricted Moore quotient at 23

Use the hypotheses of the [three independent pinches](joint24.md).
All endpoints are inclusive. Write $X_t=\pi_{200}B_t$,
$Z_t=\pi_{201}B_t$ for absolute ordinary stages in this note,
and $P_i=S^i\cup_2e^{i+1}$. Use $M_t=[P_{200},B_t]$,
with bottom restriction $i^*$ and top pinch $p^*$.
For $t\ge23$ form restriction images in the stage through 23,
$$
 M(t)=\operatorname{im}(M_t\to M_{23}),\qquad
 X(t)=\operatorname{im}(X_t\to X_{23}),\qquad
 Z(t)=\operatorname{im}(Z_t\to Z_{23}).
$$
For a finite group write $\ell$ for its binary log-order and
$K[2]=\ker(2:K\to K)$. Define
$$
 Q=M(29)/M(35),\qquad
 Q_0=\{[m]\in Q:i^*m\in X(30)\}.
$$
There is no restriction on the bottom in $Q$. The one defining
$Q_0$ uses a sphere lift just **one** layer beyond 29.

With $g=a+b$, $s=S_{30}$ and $\epsilon$ from
[the degree-198 test](t33.md), the formulas are
$$
 \boxed{\begin{aligned}
    \ell Q&=33-g,\\
    Q_0&\cong (\mathbb Z/2)^{3-h-\epsilon}
                       \oplus(\mathbb Z/4)^\epsilon,\\
    \dim Q_0[2]&=3-h,\\
    M(31)/M(35)&\cong (\mathbb Z/2)^{2-h+s}.
 \end{aligned}}                                               \tag{1}
$$
In particular the last two groups in (1) differ by the single
direction $1-s$. They are nested inside $Q$.
The formulas do not require determination of individual incoming
or extension coefficients. The numerical ranks are not yet known.

## The bottom restriction

Let $L$ denote the actual image in $X_{23}$. We have
$X(35)=L$ by the [cut decomposition](../74-theory/cuts.md).
The simultaneous tests $l,\xi$ of [the two-test calculation](xi.md)
on $X_{29}$ descend to $X(29)$ because both kill starts at 24
or later. Then
$$
 X(30)=X(31)=\ker l,\qquad L=\ker(l,\xi)\quad\text{in }X(29).
                                                               \tag{2}
$$
Indeed if $l=0$, the changes to lift through 31 may all start at 27.
If also $\xi=0$, the [common representative formula](../74-rank/shared.md)
gives an actual lift through 27 of the corrected prefix. In detail,
the class of this lift through 31 in the quotient by the actual
image is killed by two and hence projects to zero in the similar
quotient through 27. Conversely actual classes give both tests zero.
Thus for $x\in X_{29}$ with $x|_{23}\in L$, there is an actual
class matching $x$ **through 26**.

Any difference from 27 on through 29 has double zero on $[24,29]$.
In fact its double vanishes absolutely by
[the involution criterion](h30invol.md) and is supported on
$[28,29]$ before passage to the absolute group. The subgroup on
these two layers in $X[24,29]$ injects into the absolute stage.
To see this, first clear a symbol at 28 and then one at 29.
All incoming directions in either case are supplied by sources
from 24 onward by [the relative count](sat.md#the-relative-count).
This proves the assertion, including the choice of a Moore extension
of that difference which is zero through 23.

Consequently the subgroup $D$ of [the kernel description](joint24.md#one-quotient-at-23-measures-the-entire-loss)
is exactly the inverse image of $L$ in $M(29)$ under $i^*$.
Indeed subtract a relative Moore extension of the difference
just proved to be involutive. This changes the bottom through
29 to the actual restriction without changing the given map
through 23. Hence with $E=M(35)$
$$
          D/E=\ker\big((l,\xi)i^*:Q\to\mathbb F_2^2\big),
          \qquad \dim D/E=3-h .                               \tag{3}
$$

## Doubling on the quotient

For $m$ represented through 29 with bottom $x$, its connecting
image from 23 on $[24,35]$ has bottom the connecting class $y$
of $x$, adjoined from $[30,35]$. The Moore identity doubles this
map to the pinch of $ey$. The [intrinsic right product](xi.md)
gives $ey=\xi(x)u$ through 34 on this interval. Both terms lift
through 37 since $y$ is connecting. Their difference at 35
is a multiple of $2a_3$, by the terminal second columns and
[the full image calculation](joint24.md#the-full-image-from-30).
Consequently under the connecting injection
$Q\hookrightarrow [P_{199},B[24,35]]$ one has
$$
                       2[m]=\xi(x)\pi u.                      \tag{4}
$$
The element on the right when $\xi=1$ is nonzero by
[relative independence](joint24.md). Here (4) is an equality
of images in the target, whether or not $\pi u$ itself belongs
to the image of the injection. Equations (2) to (4) prove
$Q_0[2]=D/E$.

The image $i^*M(29)$ is $X(29)[2]$ by
[the involution criterion](h30invol.md). Its intersection
with $X(31)$ is precisely $X(31)[2]$. Thus $\dim 2Q_0$ is
the rank of $\xi$ on $X(31)[2]$. Since $\xi$ on $X(31)$ has
rank $A_{32}$ with kernel $L$, this rank is
$$
             A_{32}-\big(\dim 2X(31)-\dim 2L\big)=\epsilon .
$$
Indeed $2X(31)$ has rank $c_{18}+w$ and $2L$ has rank $c_{18}$
by [the calculation on the same lifts](t33.md#restricting-the-product),
where $w$ is the last excess of the integer projection.
The classification of finite abelian groups now gives the second
formula in (1).

## The unrestricted orders

It follows from (2) and (3) that
$$
 \ell Q=3-h+\ell X(29)[2]-\ell L[2].
$$
The length difference is $A_{30}+A_{32}-S_{18}$.
Indeed the difference before taking involutions is $A_{30}+A_{32}$.
By [the early calculation](erjoint.md) and
[the lift through 29](../../A_28.md), the rank of $2X(29)$
is $1-i_{18}$. To spell out the lift, every class through 27
can be adjusted from 22 onward to clear layers 28 and 29
since $A_{28}=A_{29}=0$ and the remaining images are supplied
from [22 and later](../60-targets15/#reading-the-signed-rows).
The changes preserve the double through 20. If $i_{18}=0$
this suffices to retain rank one, since a nonzero projected
double through 23 starts at 18 by the early calculation.
If $i_{18}=1$ the rank is already zero through 27 on projection
to 23.
The rank of $2L$ is $c_{18}$. This proves the difference using
$1-i_{18}-c_{18}=S_{18}$. Now the
[rank formula](../../H.md#a-sharper-rank-bound)
$g=30+S_{18}+h-A_{30}-A_{32}$ gives $\ell Q=33-g$.

For the last formula, $M(31)\subseteq D$. A bottom through 31
with zero double has $\xi=0$ by the
[common representative calculation](../74-rank/shared.md#a-common-representative-of-the-last-double).
Indeed with $\xi=1$ its double modulo the actual image would be
the nonzero class of $X_{31}[5]$. Under (3), extendibility of a
map through 31 is exactly vanishing of its connecting image on
$[24,31]$. There $\pi u=\pi v=0$ and $\pi w\ne0$.

For the last nonvanishing, if $w=2t$ on $[24,31]$, choose a
Moore extension through 29 using the null specified by $w$.
Its top obstruction at 30 has bit 1 one. Apply the
[normalized coevaluation](h30B.md#the-two-primary-readings)
to its image through 28, with any lift through 29.
The primary obstruction identity gives $l=1$ on this lift.
Here the identity is applied to a specified Moore map and
requires no assumption on the absolute incoming rank.
One may pass to the absolute tower before applying the operation.
The resulting class starts at 24, whereas $l$ vanishes on
all such starts by [the common projection](../70-grade21/).
This contradiction proves the nonvanishing.
The kernel on the plane $\langle\pi u,\pi v\rangle$ has
dimension $2-S_{32}-S_{34}$ by the
[absolute pinch test](../74-theory/cuts.md), proving (1).

## Only three images of a single Moore source

In fact both $h$ and $S_{30}$ can be recovered without a sphere
lifting condition or a specified class. For $M(29),M(31),M(35)$
as above set
$$
  d=\dim_{\mathbb F_2}\frac{M(29)}{M(35)+2M(29)},\qquad
  r=\dim_{\mathbb F_2}\frac{M(31)}{M(35)}.
$$
Then
$$
 \boxed{h=3-\left\lfloor\frac{d+r}{2}\right\rfloor,\qquad
     S_{30}=0\ \Longleftrightarrow\ d-r=2.}                  \tag{6}
$$
Here $r$ is local to this formula. It is unrelated to the
rank-one result at 21.

Indeed $d=\dim Q[2]$. The functional $l i^*$ on $Q[2]$
has kernel $Q_0[2]$. Write $\delta$ for its rank. If $s=0$,
the [involutive source with zero second test](h30xi.md)
gives a bottom through 29 with $l=1,\xi=0$. Take any Moore
extension through 29. By (4) its class in $Q$ is killed by two,
so $\delta=1$. We have proved
$$
 d=3-h+\delta,\qquad r=2-h+s,\qquad 1-s\le\delta\le1.
$$
Hence $d-r$ is 2 when $s=0$ and either 0 or 1 when $s=1$.
Equivalently $d+r$ is $6-2h$ or $7-2h$, proving (6).

| $r$ | $d=r$ | $d=r+1$ | $d=r+2$ |
|---:|:---:|:---:|:---:|
| 0 | $h=3$ | $h=3$ | $h=2$ |
| 1 | $h=2$ | $h=2$ | $h=1$ |
| 2 | $h=1$ | $h=1$ | $h=0$ |

In particular $h=0$ exactly when $Q$ needs four generators.
The data needed for (6) are two ranks in one finite Moore
group at cutoff 23. The larger of the two ranks is at most four.
No entries are asserted to be realized.

Run the [arithmetic check](quotient23.py) from the repository root.

    python3 -B math/75-h/quotient23.py
