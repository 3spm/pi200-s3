# Audit of the Moore comparison and residual ranks

This checks the indexing and deductions in **omega2.md** and **paired.md**.
The calculation below assumes the original minimal resolutions are correct.

## Degrees and scalar entries

In the programs write \(N\) for the absolute unstable stem and \(s\) for its
filtration. These coordinates mean relative stem \(N-3\) in the unstable sphere
and actual stem \(N-4\), filtration \(s-1\) in the Moore spectrum. The degree
of either free generator after the shifts in **omega2.md** is \(N+s-2\).
Thus the comparison coefficient from a Moore generator \(x\) to a sphere
generator \(p\) has degree \(N_x-N_p\). Testing its chain equation at a sphere
generator \(z\) of filtration \(s-1\) uses
\[
 d=N_x+1-N_z,\qquad \text{excess}\le N_z+s-3.
\]
The coefficient of \(c(\partial x)\) at \(z\) has the Moore differential on the
left. The coefficient of \(\partial c(x)\) has the sphere differential on the
right. These are exactly the two product orders in **compare.cc**. Both
differentials have positive degree, so a test through \(d=w\) requires only
comparison coefficients through \(w-1\). The retained scalar block is indexed
by Moore row and sphere column. It already has the orientation of the Ext map.

The homotopy normalization is harmless. At each source generator \(x\), the
accessible changes \(\partial K(x)\) come from the next sphere filtration and
have exactly the degrees used by the gauge routine. The companion term
\(K\partial\) only changes later source filtrations. Both changes preserve the
scalar block. Thus one may zero all the selected pivot coordinates by
induction in increasing source filtration.

The Moore formula in **moore.cc** follows by writing \(b_g=g\otimes b\) and
\(u_g=g\otimes u\) in the diagonal free-module basis, with \(Sq^1b=u\).
For a Milnor operation \(a\),
\[
 ag\otimes b=a\,b_g+\kappa(\xi_1,a)\,u_g,\qquad
 ag\otimes u=a\,u_g.
\]
Contraction decreases the first exponent by one when positive, with
coefficient one. Consequently an original degree \(w+1\) term may contribute
a retained cross term of degree \(w\), as handled in the program. A canceled
bottom maps to zero in the quotient. Its paired top is replaced by the rest
of its differential. Any previously recorded top substitution at the same
degree is updated by the new elimination. Only the current top sources can
still have a positive-degree coefficient landing on one of the new pivots,
so projecting them a second time suffices. Computing through depth plus one
is necessary to find the canceled tops at the last requested depth.

For the homotopy-uniqueness argument, the sole possible obstruction lies in
internal degree 6 of the unshifted stable resolution. In that degree the first
two differentials of the Moore lambda complex have ranks 2 and 4, with
dimensions 2 and 6 at their respective sources. Both obstruction groups vanish.
The orientation also agrees with [Baer, Theorem 2.5 and (2.5)](https://arxiv.org/pdf/2609.23984).

## Projection at the missing stem

Let \(R=\nu_2(N+1,f)\) and let \(h\) be a row vector with \(hR=0\).
Regard \(h\) as a linear combination of the Moore generators for the chain map.
Its comparison has no unit term. At the missing stem the degree-one chain
equation reads
\[
    (h H^M_{f-1})\nu_2(N+1,f-1)=hR H^U_{f-1}=0,
\]
where \(H\) is multiplication by \(h_0\). This proves the descent used in
**edge.inc**. The degree-\(d\) equation with \(d\ge2\) is at
\(N_z=N+2-d\). All same-stem Moore terms go through \(Sq^1\) times the
comparison of the descended vector. All same-stem sphere terms multiply the
vanishing unit. Every other term involves either the known interior system
or a positive-degree unknown of degree at most \(d-1\).

One may assign independent loose coefficients to each descent level and
initial slot, reusing them for the preceding comparison in the next equation.
These are necessary equations for any actual annihilator. In a contradiction
certificate the loose coefficients cancel separately for every slot. Holding
the chosen scalar rows in a slot fixed and varying the initial \(h\) now gives
a linear functional of \(h\), with coefficients depending on the common
interior solution. It vanishes on every actual annihilator by the same
equations. Its representing column therefore lies in the image of \(R\).
If elimination leaves only constant bits, the column is known numerically.
Independent such columns count toward rank. If a contradiction gives no new
constant column, the tested subspace still cannot consist entirely of
annihilators. This warrants exactly one extra rank in the fallback test.

The ordinary system imposes no pivot on the loose variables. Its projected
relations are necessary even if the band has extra solutions. An arbitrary
single solution of such a band would not certify a lower rank. The minimum
rank calculation in **ranks.py** correctly ranges over the affine solutions
when the number of free directions is small, and otherwise uses a quotient
by the span of all varying rows.

For reproducible checks, record the filtration of \(z\) as well as its stem,
index and operation coordinate in a chained certificate. The internal
generator ID already specifies all four. Require the Moore source file to
cover the extra stem, \(N+1-4\), and the full operation width for both
resolutions. The supplied file q198.res covers the extra stem for \(N=200\).

## Two inexpensive improvements

* \(h_0^2=0\) on Moore Ext. The bottom part is a cokernel of \(h_0\) and the
  top projection lands in a kernel of \(h_0\). Thus the first multiplication
  lands in the bottom and the second kills it. Check double descent on the
  standard basis. At the first descended level one may omit all loose terms
  corresponding to the second descent and stop. If the first descent map
  itself is zero, stop immediately with no preceding loose term. Apply the
  same rule in the contraction. More generally a rule that depends on an
  individual mask requires a fresh argument before the extracted mask may
  be counted as an image column.
* Pair the chain equation with \(\xi_1^d\), \(d=2^i\). This element is
  primitive, so positive times positive terms disappear. Whenever
  \(d\le N+2-d+f-3\), the columns of
  \(h_i^M\nu_2(N+2-d,f-1)\) lie in \(\operatorname{im}\nu_2(N+1,f)\).
  For \(N=200\) the tests \(d=32,64\) fit and \(d=128\) does not fit
  through \(f=42\). To obtain the two extra degrees cheaply, perform the
  same Moore unit cancellations in the quotient retaining only the unit and
  indecomposable squares. The cross coefficient for \(Sq^d\) reads the
  original Milnor term dual to \(\xi_1^{d+1}\).

## A cycle-space version of the paired estimate

Use relative stems and the ordinary raw final-cycle spaces \(Z\) in \(E_2\)
coordinates. For \(m=s-3\) put \(J=\operatorname{im}(\pi_{196}M_{s-1}\to
\pi_{196}M_m)\). With \(\nu\) in the appropriate bidegree let
\[
 D^*=\sum_{f\ge s}\dim(\ker\nu_f\cap Z^U_{197,f})
 +\sum_{a\ge s-2}\dim V_{198,a}/(Z^V_{198,a}+\operatorname{im}\nu_a).
\]
Then \(\ell F^sU\le\ell J+D^*\). At each target this follows by counting
the map on raw cycles. At the sources the excess of the Moore outgoing
codimension over the unstable one is at most the dimension of the second
quotient, since \(\nu Z^U\subseteq Z^V\). As in **paired.md**, every
outgoing test of length at least two from an included source lands in the
target interval. Ordinary incoming boundaries, including those from below
the truncation, are raw permanent cycles at a source. Thus valid upper
bounds for the summands are
\[
 \dim U_{197,f}-\operatorname{rank}
 \begin{bmatrix}\nu_f\\ d^U_{2,\mathrm{out}}\end{bmatrix},
 \qquad
 \dim V_{198,a}-\operatorname{rank}
 \begin{bmatrix}\nu_a & d^V_{2,\mathrm{in}}\end{bmatrix}.
\]
Only concatenate matrices whose bases have been aligned. The two losses
can be applied together. Each direct-sum rank must include its comparison
rank just once.

With the actual map on truncated towers, the stronger generator estimate
\(gF^s U\le gJ+D^*\) follows as well. Indeed, in the target cycle count
the omitted codimension of the map on cycles dominates the codimension of
the map on final quotients. Iterating over filtrations bounds the length of
the actual kernel by \(D^*\). The same argument using only the ordinary map
on abutments gives
\[
 gF^s U\le \ell J+D^*-\ell(2F^{s-1}\pi_{196}M).
\]
Here the map on final quotients uses the ordinary stable subgroup instead.
This latter version does not transfer hidden doubles in \(J\) that vanish in
the ordinary Moore group. The stable tower compatibility needed for the
stronger version is discussed separately.
