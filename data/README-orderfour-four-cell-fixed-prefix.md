# No realization with the fixed three-cell prefix and one more cell

This extends the four-cell obstruction in
[README-orderfour-four-cell-obstruction.md](README-orderfour-four-cell-obstruction.md).
Fix source cells in degrees $153,154,185,k$, where $186\le k\le200$,
and an apex in degree 201. Require the primary detector's squares
$Sq^1:153\to154$, $Sq^{32}:153\to185$, and $Sq^{16}:185\to201$.
None of these 15 cell shapes can realize those squares stably.
This does not rule out other prefixes, larger sources, or an
order-four class. The candidate count remains 754.

As before the bottom pair is a mod-two Moore spectrum, and the
degree-185 attachment $w$ pinches to $\theta_4$. Write $r=k-185$.
The cases $r=1$ and $r=8$ were proved in the linked note. Otherwise
collapse the bottom Moore pair and desuspend the degree-185 cell.
The upper quotient has the form $C(c:S^{15}\to A)$, with
$A=C(a:S^{r-1}\to S^0)$. Its bottom-to-apex $Sq^{16}$ is nonzero.
For all $r$ now in consideration the lower two-cell Steenrod module
of $A$ splits. Indeed the only possible positive operation is
$Sq^r$, and in the relevant patterns it is zero by the Adem
relations (finite replay below).

## Which gaps could cancel the sphere differential?

The attaching map $c$ has zero mod-two Hurewicz image; if $r=15$,
this follows from the apex and degree-15 cells having nonzero
mod-two cohomology. The usual filtration-one Adams invariant is
the extension of Steenrod modules in the cofiber of $c$. In the
split $E_2(A)$ its bottom coordinate is $h_4$ by $Sq^{16}\ne0$.
The only possible extra term is a filtration-one generator on
the degree-$r$ summand. There is such a generator only if
$16-r$ is a power of two, so $r=8,12,14,15$ in the current range.
If there is no such generator, naturality from the bottom sphere
gives $d_2(i_*h_4)=i_*(h_0h_3^2)\ne0$, since $i_*$ is injective
on $E_2$. This contradicts the existence of $c$.

The three remaining cases are:
* $r=12$: $a\in\pi_{11}^S$ has Adams filtration at least 5 at 2.
* $r=14$: $a\in\pi_{13}^S$ vanishes at 2.
* $r=15$: $a\in\pi_{14}^S$ must satisfy $wa=0$ by exactness in
  the cofiber of $w$. After pinching the bottom Moore spectrum
  this gives $\theta_4 a=0$. Since $\theta_4\sigma^2\ne0$ and
  $\theta_4\kappa=0$, $a$ is zero or $\kappa$, hence has filtration
  at least 4.

In all three cases the attachment therefore has filtration at least
4 and cannot supply the required off-diagonal $d_2$. Here is a
precise finite-tower justification. Let $H=H\mathbb F_2$,
$I=\operatorname{fib}(S\to H)$ and
$T_j=C(I^{\wedge(j+1)}\to S)$. The natural map $I^{\wedge4}\wedge
T_3\to T_3$ is null: the four layers of $T_3$ are $H$-modules
on which the map $I\wedge X\to X$ is null. In a cofiber sequence
$X\to Z\to Y$, if the powers $I^p$ and $I^q$ act trivially on
$X$ and $Y$, the map $I^q\wedge Z\to Z$ lifts to $X$; composing
with $I^p$ shows $I^{p+q}$ acts trivially on $Z$. Applying this
inductively proves the claim about $T_3$.
As $a$ factors through $I^{\wedge4}\to S$, $T_3\wedge a$ is
null. A choice of nullhomotopy there descends to every $T_j$ with
$j\le3$, giving compatible splittings of the truncated tower of
$A$ by the two sphere towers. These four layers suffice for the
$d_2$ out of filtration one. Its bottom component is still the
nonzero $d_2(h_4)$, regardless of the top component. This rules
out the last three gaps.

Stable inputs: [Rognes, Stable stems](https://www.mn.uio.no/math/personer/vit/rognes/papers/sss.pdf)
for the classical $d_2(h_4)$ and the low-stem filtrations;
[Xu, Section 4](https://arxiv.org/pdf/1410.6199#page=6) for
$\theta_4\kappa=0$; and [Wang–Xu, proof following Lemma 12.3](https://annals.math.princeton.edu/wp-content/uploads/annals-v186-n2-p03-p.pdf#page=67)
for the nonzero $\sigma^2\theta_4$.
Replay the finite Steenrod-module component from the repository
root: python data/replay-orderfour-fixed-prefix.py.
