# Order-two lifts from the degree-eight sphere stages

Continue with the assumptions and notation of **hopf_split.md**, in particular the stage EHP convention and the power-map identity. Put
\[
 S_i^m=P_{2^i}I(S^m),\quad
 U=\pi_{200}S_3^3,\qquad Y=\pi_{200}S_3^5.
\]
Here \(S^m(i)\) denotes the layer spectrum of arity \(2^i\). Write \(a_2=\eta_3\eta_4:S^5\to S^3\), and \(a_{2,i}\) for the induced map of the stages. Write \(P_j=S^j\cup_2 e^{j+1}\).

## A stronger zero on the fourth layers

The homogeneous map induced by \(a_2\) is zero on both
\[
 \pi_{199}S^5(4)\longrightarrow\pi_{199}S^3(4),\qquad
 [P_{199},S^5(4)]\longrightarrow[P_{199},S^3(4)].
\]
As before, square brackets on the layers denote stable maps.

To check this, the stable Adams second-page rows, specifying only nonzero filtrations and dimensions, are

| Sphere | Absolute degree 199 | Absolute degree 200 |
|---|---|---|
| \(S^5(4)\) | \(4\mapsto1\) | \(3\mapsto2\) |
| \(S^3(4)\) | \(0,3,5\mapsto1\) each | \(4\mapsto3\) |

The filtration-five term on \(S^3(4)\) at degree 199 survives, by the stable Gray calculation of **work/higher/lower/stage.md**, §4. The map on homogeneous spectra raises filtration at least two by the two separate homology-null Hopf actions in **hopf_split.md**. This proves vanishing on the bottom spheres.

For either layer \(L\), apply the ordinary stable Adams sequence to the function spectrum from \(P_{199}\) into \(L\). The bottom restriction fits into a short exact sequence on cohomology modules because the attaching map is two. The associated Ext exact sequence bounds the second page for \([P_{199},L]\) at each filtration by the sum of the two ordinary rows above. Thus the source starts in filtration at least three. The target has no terms above filtration five. In filtration five its bottom restriction injects on the second page since the ordinary top row there is zero. This remains injective on later pages because the ordinary bottom target receives no boundaries. By convergence the bottom restriction is injective on the full filtration-five subgroup. The image of the proposed Moore-source map lies there and restricts to zero, proving its vanishing. The filtration estimate is valid for this finite source by smashing both homology-null maps with its Spanier–Whitehead dual.

## Lifting criterion

For every \(y\in Y\), the class \(a_{2,3}y\in U\) lifts to \(X=\pi_{200}S^3\). For every \(y\in Y[2]\), it lifts to \(X[2]\). These statements do not require \(y\) itself to lift to the five-sphere.

Indeed use naturality of the arity-16 fiber sequences under \(a_2\). The obstructions for \(y\) and for any Moore extension of it belong respectively to the two groups on the left above. Explicitly, use the maps of loop spaces to the fiber, with source \(S^{199}\) or \(P_{199}\). The fiber is the infinite loop space of the homogeneous spectrum by the missing intermediate layers at the two odd spheres. Both obstructions are killed by the vertical map, giving lifts through stage four. Restriction to the Moore bottom produces an element killed by two at that stage. The isomorphism \(\pi_{200}S^3\to\pi_{200}S^3_4\) then suffices, so no compatibility issue for the top cell of the Moore extension remains.

The same lifting assertion holds for any based map \(f:S^m\to S^3\) of odd spheres with zero stabilization. Its arity-16 homogeneous map is null by the homogeneous formula, since the tensor-power functor applied to a stable nullhomotopy yields an equivariant nullhomotopy. This also works at each earlier transition. More generally, composing several such maps gives one stage of lifting per factor, provided all intermediate spheres are odd. Start with a sphere or Moore class at the lower stage, apply one factor and lift through the following stage, then repeat. The projections back to the initial stage are the indicated composites by naturality.

## Joint rank test

Let \(B\subseteq U[2]\) be the sum of any collection of images proved to have order-two lifts by this criterion. For example the choice \(B=a_{2,3}(Y[2])\) uses no other sphere. Let \(q:X\to U\) denote the restriction. Write \(J=h(X)\) and \(J_*\subseteq Y[2]\) as in **hopf_split.md**. Naturality gives
\[
 q(2X)=a_{2,3}J\subseteq a_{2,3}J_* .
\]
Consequently
\[
 \boxed{a\ge d\big(B/(B\cap a_{2,3}J_*)\big),\qquad G\ge dB.}
\]
Choose independent representatives in this quotient and take their order-two lifts. A relation modulo doubles in \(X\) would project into \(a_{2,3}J_*\), proving independence. In the one-map test the expression for the split rank becomes
\[
  d\left(Y[2]/(J_*+\ker(a_{2,3}|Y[2]))\right),
\]
where the dimension applies to the whole quotient. Replacing \(J_*\) by the larger \(Z[2]\) is safe and uses just the degree-eight stages. Here \(Z\) is the kernel of the stage EHP map \(Y\to\pi_{198}S_3^3\). A nonzero value on \(2Y\) under \(a_{2,3}\) would independently give an element of order four by the ordinary lifting assertion, since \(2a_{2,3}y=q(2x)\) for any lift \(x\).

These counts may overlap the known split classes, so the resulting bounds combine by taking a maximum unless additional independence is shown. The remaining ranks concern actual degree-eight homotopy maps. No second-page support count is substituted for them.

## Replay

The degree rows are checked by **hopf_check.py** against the supplied stage data. The factorization of doubling is used only in the split quotient, so the lift assertion also applies without it.
