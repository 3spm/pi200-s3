# Geometric elimination of the four-distinct-cell primary detectors

The primary sieve checked 3,609,594 source degree sets and 7,376,320
formal modules after the word-support and adjacent Hopf restrictions.
The apex is degree 201. This is the same bounded range of source
degrees 102 through 200 as the earlier search; it makes no claim
about sources outside that range.
The sieve finds 694 modules admitting an apex mask 2, on 465
four-distinct-cell degree sets. In each, the degrees are
$(153,153+\ell,185,185+r)$ for $1\le\ell\le31$ and $1\le r\le15$,
and the squares $Sq^{32}:153\to185$ and $Sq^{16}:185\to201$ are
nonzero. The replay checks these assertions. None of those formal
modules has a stable realization. This does not address degrees outside that range, repeated
source degrees, more cells, or the existence of an order-four class
in the homotopy group. The candidate count is still 754.

## Restricting the lower three-cell skeleton

Its translated degrees are $0,\ell,32$. For $\ell=1$, if $Sq^1$
on the first pair is nonzero, the
[fixed-prefix obstruction](README-orderfour-four-cell-fixed-prefix.md)
already excludes the whole source. If $Sq^1$ is zero, the first
pair is a Moore spectrum of degree $m$ divisible by four. Every
projected top attachment is in $\pi_{30}^S$ and lifts to the
mod-two Moore spectrum, since the 2-primary 30-stem has exponent
two. The comparison from the mod-two Moore spectrum has even
degree on the bottom and degree one on the top. The mapping-cone
argument of the [degree-186 proof](README-orderfour-four-cell-obstruction.md)
then gives $Sq^{32}=0$ across the outside cells.

For all $\ell>1$ the bottom two-cell Steenrod module is split
in the surviving patterns. The filtration-one invariant of the
last attachment then has bottom coordinate $h_5$ by nonzero
$Sq^{32}$. As in the fixed-prefix argument it needs a top
filtration-one term to cancel the classical nonzero
$d_2(h_5)=h_0 h_4^2$. This is only possible when $32-\ell$ is a
power of two, i.e., at $\ell=16,24,28,30,31$. In the first four
cases the middle attachment is in stable stem $15,23,27,29$,
respectively, all of filtration at least four at 2. The four-layer
tower splitting from the fixed-prefix proof applies again; the
bottom $d_2$ cannot cancel.

For $\ell=31$ the middle attachment belongs to stable stem 30,
so it must be $\theta_4$; if zero, projection to the bottom
two-cell quotient contradicts Hopf invariant one. Moreover, the
degree-184 to degree-185 $Sq^1$ is nonzero. Otherwise dualize this
three-cell skeleton: the shifted dual has degrees $0,1,32$,
with zero $Sq^1$ and nonzero outside $Sq^{32}$, the case already
ruled out. Duality preserves this outside square since the
difference between $Sq^{32}$ and its conjugate is decomposable;
the only possible cross term uses the degree-31 operation on
the lower pair, which vanishes by the Adem relations. The replay
then leaves a single formal module, with $r=15$ and nonzero
$Sq^1:200\to201$.

## The last module cannot attach its apex

The lower three-cell skeleton is $Y=C(u:S^{184}\to C\theta_4)$,
where $pu$ is degree two after rescaling by an odd unit. For
a degree-200 attachment $v:S^{199}\to Y$, let $a$ be its degree-185
pinch in $\pi_{14}^S$. If $a=0$ or $\kappa$, it has filtration
at least four, so in the upper two-cell quotient the four-layer
splitting rules out the required outside $Sq^{16}$ as before.
If $a=\sigma^2$, exactness requires $ua=0$ in $C\theta_4$,
but $ua$ is the bottom image of the filtration-four bracket
$\langle\theta_4,2,\sigma^2\rangle$. The kernel of bottom
inclusion is $\theta_4\pi_{15}^S$, in the filtration-seven
indeterminacy. Thus $ua\ne0$.

Finally, if $a=\sigma^2+\kappa$, collapse degree 153 in $Y$,
giving the Moore spectrum on cells 184 and 185. The image of $v$
pinches to $a$, so its double is the bottom inclusion of
$\eta a=\eta\kappa$. This is nonzero by Moore exactness:
$\eta\kappa$ is not a double in the stable 15-stem. In filtration
5 it is independent of the $h_0$ multiple of the sole
filtration-4 generator, and no class occurs below filtration 4.
Therefore $2v\ne0$. The apex attachment projects to an integer
degree $m\equiv2\bmod4$ on cell 200 by its nonzero $Sq^1$.
Exactness would force $mv=0$, contradicting $2v\ne0$ at 2.

Stable inputs: [Rognes, Stable stems](https://www.mn.uio.no/math/personer/vit/rognes/papers/sss.pdf)
for $d_2(h_5)$ and low stems, [Isaksen–Wang–Xu's stable-stem tables](https://pmihes.centre-mersenne.org/item/10.1007/s10240-023-00139-1.pdf)
for the higher low-stem filtrations, and
[Xu, Theorem 3.1 and Remark 3.2](https://arxiv.org/pdf/1410.6199#page=5)
for the last Toda bracket.

Run python data/replay-orderfour-four-cell-exhaustive.py from the
repository root to reproduce the full primary enumeration. The
default is the four-cell run. The thousands of real homotopy
groups are not enumerated by this script; it enumerates formal
cohomology modules on the stated finite range.
