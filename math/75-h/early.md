# The stable square in filtration 22

Use the sphere and chart hypotheses of the [terminal test](v.md),
including the chart's primary products. Numbers with five or fewer
decimal digits used as chart labels below refer to the bundled
staircase. We prove
$$
       \boxed{d_{12}\colon S(196,22)\longrightarrow S(195,34)
               \text{ has zero image}.}
$$
In fact every symbol in the source lifts through filtration 34.
Here a lift is relative to filtration 22, so an earlier incoming
boundary also supplies a lift. This removes filtration 22 from the
possible leading filtrations for the stable obstruction to the pinch.
The argument does not exclude sources starting earlier.

## The filtration used for the square

Use the ordinary mod-two stable Adams cosimplicial resolution
$E^\bullet$ of the sphere by smash powers of $H\mathbb F_2$.
Take the commutative filtered ring spectrum
$$
       R_p=\operatorname{Tot}(\tau_{\ge p}E^\bullet).
$$
The structure follows from the maps on connective covers under
smash and the lax symmetric monoidal structure on totalization.
Work equivalently with its graded ring over the graded sphere
polynomial algebra on $\lambda$ of degree $(0,-1)$. Multiplication
by $\lambda$ lowers $p$ by one. Write $H=R/\lambda$, $N=R/\lambda^2$.
Both quotients can be taken by base change along the corresponding
truncated polynomial algebra, with powers past the cutoff sent to
the basepoint of the graded monoid. Their underlying modules are
the cofibres of the indicated powers. A shift $[a,b]$ adds $a$
to the homotopy degree and $b$ to the grading.

We use the following indexing facts.
$$
   \pi_{n,p}H=S(n,p-n),\qquad
   d_j(R)=d_{j+1}(\text{Adams}).
$$
Indeed the layer is the totalization of the Eilenberg–Mac Lane
spectra on the degree-$p$ homotopy cosimplicial groups, with the
usual cobar product. Its degree-zero graded piece is $H\mathbb F_2$,
so $H$ is an $H\mathbb F_2$-algebra.

Here is the finite comparison for the indexing. Write $s=p-n$.
A lift through $p+d-1$ on $R$ and a lift through column $s+d$
in the ordinary totalization tower give the same possible leading
symbols modulo first boundaries. Use the common rectangle with
columns $s,\ldots,s+d$ and homotopy degrees $p,\ldots,p+d-1$,
taking columns by the fibre between partial totalizations.
The normalized cell in column $k$ and homotopy degree $t$ is
concentrated in degree $t-k$. For the column interval one can
discard $t<p$ without changing $\pi_n$ and lift back over
$t\ge p+d$ since those cells are at least $n$-connective.
For the row interval, columns below $s$ have degrees at least $n+1$
and columns above $s+d$ have degrees at most $n-2$. Thus the
rectangle maps onto $\pi_n$ of this row interval. The possible
leading ambiguity from the lower columns is precisely a first
boundary. These comparisons use finite row intervals, for which
the high-column tails tend to arbitrarily negative degrees.

For the differential take columns $s,\ldots,s+d+1$ and rows
$p,\ldots,p+d$. A lift on the preceding columns, restricted to
these rows, has obstruction in the last column at its top row.
Equally, it extends across the last column on the preceding rows,
whose last-column cells lie below degree $n-1$. The obstruction
to adding the top row then has the same representative at the
corner, up to sign. This is the connecting square of the two
restrictions. Passing to row homotopy takes the class modulo
first boundaries. In particular the first connecting map on $H$
is the ordinary $d_2$. For incoming images through length $d+1$
at $(n,p)$ one can also compare the kernels on the corner of
columns $s-d-1,\ldots,s$ and rows $p-d,\ldots,p$. Extra lower
rows have degrees at most $n$, extra upper rows at least $n+1$,
extra lower columns at least $n+2$, and extra upper columns at
most $n-1$. Thus the kernel on that corner agrees in the two
towers after taking first homology.

A second boundary $b$ always has a lift to $R$ annihilated by
$\lambda$, by the connecting map from $H$. We will also use
$$
    \ker(\pi_{n,p}N\to\pi_{n,p}H)
      = \lambda\big(\pi_{n,p+1}H/\operatorname{im}d_2\big).
                                                               \tag{1}
$$
These statements hold for the same reductions of any $R$-module,
with its own first connecting map.

## The root and its Moore extension

At $(196,22)$ the first three labels $12895,12896,12897$ are
respectively a second boundary, a fourth boundary and a permanent
cycle. The fourth is the square of label $1530$ at $(98,11)$.
Its root supports the chart arrow $d_6(1530)=1711$. Take a lift
$x\in\pi_{98,109}(R/\lambda^5)$ of the root and let
$y\in\pi_{97,114}R$ be its obstruction. In $H$ its symbol is zero
or $1711=gz$ where $z=e_0[B_4]\in S(77,13)$. Below one can use
$z=0$ in the zero case. Choose a lift to $R$ of the permanent
cycle $g\in S(20,4)$.

In fact $2y=0$ in $R$. The element $2x$ starts one layer higher.
In successive filtrations $12,13,14,15$ the available symbols
of stem 98 are as follows.

| Filtration | Second noncycles | Symbols lifting to $R$ |
|---|---|---|
| 12 | 1566 | 1565 |
| 13 | 1596 | |
| 14 | 1649 | 1647, 1648 |
| 15 | | 1679 |

Here $1565$ is a third boundary. All other entries on the right
are permanent cycles. In each row the noncycle would obstruct the
lift within the given interval. Subtract lifts of the other symbols
one row at a time. This lifts $2x$ to $R$ and proves the claim.
Thus $y$ extends to $\widetilde y\colon V[97,114]\to R$, with
$V$ the mod-two Moore spectrum, using free $R$-modules implicitly.
The extension in $H$ is unique since $S(98,16)=0$.
In particular it equals $g\widetilde z$, taking the extension
of $z$ with zero top component in the mod-two splitting of $V$.

## A representative of the square obstruction

For a module $A$ put
$$
   D(A)=S^1_+\wedge_{C_2}(A\otimes_R A)
       =\operatorname{cofib}(1-\tau\colon A\otimes_R A
                                      \to A\otimes_R A),
$$
with antipodal action on the circle and interchange $\tau$.
There is a multiplication $D(R)\to R$ from collapse of the circle.
This construction commutes with extension of scalars, and a scalar
shift by $\lambda$ on input gives $\lambda^2$ on output.

Here are details of a class $q$ in degree 195 of
$D(V[97,0])$, first constructed over the sphere. Use cells $a,b$
of dimensions 97 and 98 with $\partial b=2a$. Write $s$ on
a tensor for the suspended cells in the cofiber, with
$\partial(su)=u-\tau u-s\partial u$. The cycle
$$
                    s(a a)-b a
$$
is realized by a sphere on the 195-skeleton, by the cellular
boundary to the bottom sphere. Choose any such realization.
Set
$$
        Q=D(\widetilde y)_*q\in\pi_{195,228}D(R),
        \qquad w=\mu_*Q\in\pi_{195,228}R .
$$
Then $w$ is the obstruction to a lift of $x^2$ through grading 227.

To verify this, attach a cell $c$ of dimension 98 at grading 109
to the two cells at grading 114 by $\partial c=\lambda^5 a$.
Map this module to $R$ by $\widetilde y$ and the null of
$\lambda^5 y$ representing $x$. In its square $D$ the cells with
$c$ have grades 218 and 223, the others 228. Equivalently do this
construction first over the filtered sphere. At cutoff from below
218 the underlying cell attachment is $\partial c=a$, so the
three-cell spectrum is equivalent to $S^{98}$. Its $D$ is
196-connective, and $q$ on the part from 228 therefore bounds
a relative class in degree 196. Its coefficient on $c c$ is odd.
Indeed an integral cellular filling of the given representative is
$$
                   c c-s(c a)-b c .
$$
Two fillings differ, after adjustment on the part from 228,
by an absolute cycle. The degree-196 homology of the full $D$
is generated by $(b-2c)^2$, whose $c c$ coefficient is four,
and cellular boundaries have zero $c c$ coefficient. Mapping the
relative class to $R$ by multiplication now gives leading symbol
$x^2$ and obstruction $w$ as asserted.

## Factoring the obstruction at the two relevant gradings

Let $M$ be the cofiber of $g\colon R[20,24]\to R$, with
$j\colon R\to M$, and put $L=D(M)/D(R)$. We use the
two-step filtration of $L$ with submodule and quotient
$$
  B=R[21,24]\oplus R[22,24],\qquad
  T=V[42,48].
                                                               \tag{2}
$$
Indeed, in the tensor square the two mixed cells are interchanged,
giving the two cells of the free circle after applying $D$. The
last cell of the tensor square has interchange of degree $-1$,
giving the Moore spectrum. The connecting map $T\to\Sigma B$
on projection to the second summand is, up to sign, the top-cell
pinch followed by $g$. To see the coefficient, denote the new
cell by $e$, with attaching map $g$, and the two mixed cells by
$u=e\otimes 1$ and $v=1\otimes e$. The boundary of $e e$ in the
mixed pair is $(v-u)g$. Adding $(su)g$ kills this boundary.
The boundary of $s(e e)$ modulo twice this corrected cell has
mixed term $-s(u+v)g$, a single free-circle generator times $g$.
To see this at the level of spectra, before taking the circle
construction the mixed pair is coinduced from one cell. Thus
the equivariant attaching map is determined by its projection
to that cell, namely $g$ up to sign. It factors as $g$ on
the mixed cells after the coinduction unit. For the latter map
the claimed projection is the degree-one transfer just computed
on the top cell. The bottom cell is one dimension below the
target sphere, so the degree determines the map from the Moore
spectrum modulo two. The composite
$B\to L\to\Sigma D(R)\to\Sigma R$ is $g$ on the first
summand and zero on the second, using the splitting by circle
collapse.

The element $Q$ modulo $\lambda^2$ has a preimage
$$
                r\in\pi_{196,228}(L\otimes_R N)
$$
under the connecting map. We specify its reduction modulo
$\lambda$. Null $j\widetilde y$ modulo $\lambda$ by
$\widetilde y=g\widetilde z$ and the cone on $g$.
Such a null, including the chosen homotopy, is equivalent to a
factorization $j\widetilde y\simeq\lambda b$ in $M$. Applying
$D$ gives a null modulo $\lambda^2$ and hence the stated preimage.
Its reduction is obtained by applying $D$ to the chosen null
modulo $\lambda$. Indeed the factor $D(\lambda)$ is the scalar
$\lambda^2$, zero in the truncated monoid, compatibly with
reduction to the first quotient.

Coning $jg$ and applying $D$ defines a map
$$
             f\colon\Sigma D(R[20,24])\longrightarrow L .
$$
By the preceding choice, $r$ modulo $\lambda$ is the image under
$f$ of the suspended $D(\widetilde z)_*q$, with grading shifted
by 48. The two components of $f$ are defined over $R$. On the
bottom summand $R[41,48]$ it factors as $g$ into the first
summand of $B$, followed by inclusion. Indeed on the zero-skeleton
of the circle the null of $(jg)\otimes(jg)$ can contract just the
first factor, by deforming the diagonal path in the square of
the two nulls. Denote the other component of $f$ by $t$.

Over $H$ the two components of $D(\widetilde z)_*q$ are
$P(z)\in S(155,25)$ and $z^2\in S(154,26)$, where $P$ is the
degree-one operation of the circle on the square. Explicitly the
Moore top maps to zero, leaving the suspended tensor generator.
Projection by circle collapse gives $P$, and the projection to
the suspended summand gives the ordinary square. For a product
$ab$ the Cartan formula here is
$$
                    P(ab)=P(a)b^2+a^2P(b).
$$
This follows by using the same circle for the two squares and
then multiplying. In mod-two homology its degree-one diagonal
is the sum of the two primitive terms. The sign suspensions
are trivial over $H\mathbb F_2$.

We now show that the reduction of $r$ is a first connecting
image in the module $L$. Its two terms are the inclusion of
$gP(z)$ from $B$ and $t z^2$. The square $z^2$ is a second
cycle. At $(154,26)$ the labels are $7081,7082$, the first a
second boundary and the second a second noncycle. Thus the
term $t z^2$ is a connecting image by naturality.

For the other term write $z=e_0[B_4]$.

* $P(e_0)$ is zero or $m$ at $(35,7)$. The square $[B_4]^2$
  is a second cycle and hence in the span of $2992,2993$ at
  $(120,18)$. Label $2992$ is an $h_0$ multiple, so its product
  with $m$ belongs to the $h_0$ image at $(155,25)$, spanned by
  $7078$. Label $2993$ is $k x_{91,11}$. The product $m k$
  is killed by $h_1$, so at $(64,14)$ it belongs to the span
  of $679$. Multiplying that label by $x_{91,11}$ gives
  $7077+7078$.
* $e_0^2$ belongs to the span of $d_0 g$ at $(34,8)$.
  Multiplication by $g$ on $(121,17)$ lands in the span of
  $5060$, and $d_0$ on this label gives $7077+7078$.

Consequently $P(z)$ belongs to the span of $7077,7078$.
Their $g$ products are $10364+10365$ and $10364$ respectively,
the second images from $10176,10175$. This proves the assertion
on the reduction of $r$.

## Removing the last possible component

Subtract from $r$ the reduction of a connecting lift in
$\pi_{196,228}L$, annihilated by $\lambda$. This subtracts from
$w$ an actual first connecting image on $R$, again annihilated by
$\lambda$. Call the remainders $r'$ and $w'$. Now $r'$ has zero
reduction in $H$.

Project $r'$ to $T$ and then its top cell. The result is in
$\pi_{153,180}N$, reduces to zero in $H$, and is killed by $g$
by (2). By (1) the only possible generator of the kernel of
reduction is $\lambda$ times $7214$ at $(153,28)$, since the
other label $7213$ is a second boundary. Its product by $g$ is
$\lambda$ times $10571$, nonzero since the only second image at
$(173,32)$ is $10570$. Thus the top projection vanishes.
The remaining projection to $T$ comes from
$\pi_{154,180}N$ and its reduction on the bottom cell vanishes,
since multiplication by two in $H$ is zero. As $S(154,27)=0$,
(1) shows that the whole projection to $T$ is zero.

We can therefore lift $r'$ from $B$. In particular $w'$ modulo
$\lambda^2$ is $g u$ for $u\in\pi_{175,204}N$. The reduction
of $u$ belongs to the kernel of $g$ on $S(175,29)$. In order
$10364,\ldots,10368$ the products are
$$
                 0,\quad14822,\quad14821,\quad14823,\quad14825 .
$$
The kernel is generated by the second boundary $10364$.
Remove its connecting lift from $u$ if needed, and the corresponding
$g$ multiple from $w'$. The latter change is again an actual class
annihilated by $\lambda$.

The remaining reduction modulo $\lambda^2$ is $\lambda$ times
a $g$ multiple from $S(175,30)$. That image is spanned by
$15043$ at $(195,34)$, with nonzero second differential to
$15233$. It cannot represent the leading symbol of an actual
lift to $R$, even modulo second boundaries. Thus the remainder
vanishes modulo $\lambda^2$.

In all, $w$ differs from a class divisible by $\lambda^2$ by
classes in the kernel of $\lambda$. These are precisely
corrections to the obstruction from grading 227, by exactness.
They preserve the leading symbol at 218. The square therefore
lifts through grading 229. By the finite comparison with $p=218$
and $d=12$, this is a lift through ordinary column $22+12=34$.
In particular the obstruction at $(195,34)$, of grading 229, is
zero modulo earlier incoming images.

## Replay

Run `python3 -B math/75-h/early.py` from the repository root
to check the [chart data](early.py), including the monomials and
products used in the Cartan argument.
