# A simultaneous lifting estimate using powers of two

This argument uses the same restriction to vector spaces, polynomial degree bounds, principal fiber models and convergence assumptions as the earlier **work/lower/criterion.md**, §§2–4. It applies also to the pulled-back towers in **work/lower_forced/c/second_high.md**. Use spectra localized at two and \(H=H\mathbb F_2\). A polynomial filtration means the tower of fibers of the maps to the polynomial stages of smaller degree. All assertions about these filtrations can be made after truncation in the finite range needed. We use homotopy-coherent maps and derived tensor products.

## 1. Weight doubling for infinite loop spaces

For a decreasing filtration \(F\) indexed from zero let
\[
        (D F)^r= F^{\lceil r/2\rceil}.
\]
There is a natural filtration-lowering comparison \(c:F\to DF\). In the category with the usual filtered tensor product this reindexing is strong symmetric monoidal. In fact it is left Kan extension along the additive function \(j\mapsto 2j\), which can also be checked on objects placed at individual filtration levels and then by colimits. It commutes with limits by the explicit reindexing formula. Write \(D\) here only for the reindexing, independently of the fourth-layer notation in other files.

Let \(X\) range over connective spectra and \(I=\mathrm{fib}(S\to H)\). Give
\[
       C(X)=H\wedge\Sigma^\infty_+\Omega^\infty X
\]
its augmentation ideal filtration as an augmented commutative \(H\)-algebra. The map \(C(I\wedge X)\to C(X)\) factors naturally
\[
          C(I\wedge X)\xrightarrow{c} DC(I\wedge X)
                      \longrightarrow C(X)                       \tag{1}
\]
as a map of **filtered coaugmented coalgebras**. We justify the multiplicative and diagonal compatibilities since a statement only about images of homotopy classes would be insufficient.

The underlying lifting argument is the one-step case of [Kuhn, Theorem 1.2 and §§2–3](https://arxiv.org/pdf/1403.7501). For an augmented commutative algebra \(R\) write \(F(R)\) for its derived augmentation filtration. On a free algebra on \(M\) this is the sum of the symmetric powers of degrees at least the filtration index. On general algebras resolve by free algebras and realize. The construction commutes with sifted colimits, since the free algebra and every homogeneous power do. Its first graded quotient is the derived indecomposable module \(QR\). Its higher graded quotients are the corresponding homotopy symmetric powers of \(QR\), by the same realization. The second filtration term as a nonunital algebra is the fiber of the augmentation ideal mapping to the square-zero algebra of \(QR\). The statement is true for a free algebra and survives realization by exactness on the underlying modules.

A map of filtered algebras \(DF(R)\to F(R')\) is specified by a map of nonunital algebras from the augmentation ideal of \(R\) to the second filtration term of \(R'\). For the free algebra this follows from its generator being placed in filtration two. The general mapping-space assertion follows by resolving the source by free algebras. Thus a map \(R\to R'\) with a nullhomotopy of its map on derived indecomposables supplies the lift, by the derived indecomposables and square-zero adjunction.

For \(R=C(X)\) its derived indecomposables are \(H\wedge X\) by [Kuhn, Theorem 2.13](https://arxiv.org/pdf/1403.7501#page=17) and extension of scalars. The transition from \(I\wedge X\) is naturally null there, using the unit splitting after smashing with \(H\). This gives (1) as filtered algebra maps in the functor category. These natural transformations also preserve the coalgebra structures induced by the diagonals of spectra. Indeed the two functors take direct sums of spectra to coproducts of augmented filtered algebras. Before filtering this is the product formula for infinite loop spaces. For the filtration it follows from \(F(R\otimes R')=F(R)\otimes F(R')\), first on free algebras and then by realization. The tensor on the right is the filtered tensor, also the coproduct of augmented commutative algebras. A natural transformation between such functors is compatible with all the coproduct comparisons by naturality on the inclusions of the summands and the universal property of their coproduct. Naturality on the diagonal into the direct sum now gives the compatible diagonal maps, including all coherences.

If \(X(V)\) is homogeneous of positive polynomial degree \(d\), use the filtration above with generator weight \(d\). This is its polynomial filtration after extension to \(H\). Indeed the graded terms are homogeneous of degrees \(rd\), and the remaining augmentation filtration at level \(r\) has connectivity growing at slope at least \(rd\) in the variable. For this last assertion use the free simplicial resolution: each free generating module in that resolution has the lower connectivity bound of the original augmentation ideal, and its powers of exponent at least \(r\) multiply the slope by \(r\). Thus the maps from the original functor to the truncated filtrations are polynomial approximations by the same connectivity criterion as in the earlier proof. The tensor comparisons show this identification respects the diagonal. Multiplication of the weights by \(d\) commutes with reindexing by \(D\). In particular the universal Adams transition on every homogeneous infinite loop input has (1) in polynomial weights.

## 2. Pullback along the successive attachments

For a pointed space functor \(Y\) in the project write \(C(Y)\) now for the coaugmented \(H\)-linear suspension spectrum with its polynomial filtration. As in **work/lower/criterion.md**, the fiber of a map to a simply connected infinite loop target has coalgebra the pullback over that of the target from the unit. This applies to the filtered coalgebras as well. The normalized cobar in cosimplicial degree \(j\) has at least \(j\) positive-degree target factors, so the totalization is finite in any fixed quotient by high weights. Filtered tensor products give the product formula by the homogeneous layer rule and connectivity estimate. Thus the same calculation is valid after base change and reindexing by \(D\).

Suppose transitions \(a:A'\to A\) and \(b:B'\to B\) admit weight-doubling lifts \(\widehat a:DA'\to A\), \(\widehat b:DB'\to B\) in filtered coaugmented coalgebras. For a filtered coalgebra map \(h:A\to B'\) consider the commuting square with rows \(ha:A'\to B'\) and \(bh:A\to B\). The induced map between the pullbacks over the unit also admits such a lift. The square from the reindexed first row to the second uses \(\widehat a,\widehat b\). It commutes by
\[
 bh\widehat a=\widehat b\,c_{B'}h\widehat a
     =\widehat b\,Dh\,D\widehat a\,c_{DA'}
     =\widehat b\,D(ha)
\]
since \(c_{DA'}=Dc_{A'}\). These are the structural homotopies of the reindexing and the given factorization, hence compatible with lowering the input via \(c\). This proves the assertion on pullbacks. Importantly the map \(h\) itself only has to preserve polynomial degree.

For a pulled-back Adams tower through the previous layer this factorization of the square is exactly the use of one lower target stage in forming the actual homotopy fiber. If the available attachment goes from source stage \(i\) to target \((i-\ell)_+\), take the fiber over target \((i-\ell-1)_+\). Each transition for \(i>\ell+1\) factors through the intermediate arrow from the preceding source to the higher target. Consequently the resulting tower still has weight-doubling lifts above that threshold. This induction uses natural filtered maps before evaluation, chosen on the universal towers; the target lifts use the homology-null transition obstruction argument in the functor category.

## 3. The diagonal count

Any transition admitting a lift (1) induces a null map after \(H\)-extension on a band of weights \([2^j,2^{j+1})\). Indeed on the initial weight the lift lands already in weight \(2^{j+1}\). This remains true if the upper end of the band is truncated. Hence in the diagonal construction of **work/lower/criterion.md**, §4, each entire band can be used as a single quotient. If the inductive threshold is \(c\), and degrees are measured in units of the starting homogeneous layer, the next target of degree \(2^m\) needs only \(m+1\) bands. The diagonal takes bands in decreasing order from indices \(j+c,j+c+1,\dots,j+c+m\). Its transitions are homology-null by the usual intermediate pushout factorization, and therefore the resulting loss is \(c+m\).

Starting from the already proved special two-step construction with losses one and three, this gives losses
\[
              1,\quad 3,\quad 7,\quad 12,\quad 18,\quad\ldots
\]
for the subsequent attachments. If that special construction is omitted the corresponding sequence is \(1,4,8,13,19,\ldots\). Each estimate bounds the positive-gap obstruction in exactly the sense of the original filtered argument. The proof does not supply loss five for the third attachment. Its first number beyond the two-step construction is seven.
