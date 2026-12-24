# Calibrating the Moore lift of the lowering operation

**Supplementary draft.** The finite checks compare scalar coefficients. The geometric normalization still needs independent review and is not used in the numerical bounds or the conditional test in carry.md.

Use the tower and primary comparisons in [the filtered construction](README.md), with the geometric nullhomotopy specified there, before changing the lift by a top pinch. Write L for this lift. It sends a class in Aₙ to a map out of Pₙ₋₁, with Pⱼ the mod-two Moore space having bottom sphere Sʲ. Its lower-cell map is R. Use G for the matrix of the extra scalar coordinates.

**Result.** For the indicated geometric choice one has G(198,13) equal to the identity. Thus if β realizes the second unit of U(198,13), then Lβ starts at filtration 13 with pure top 2. The pinch-corrected lift Lβ − βp is in filtration 14. One must keep this correction when using an identity that depends on the geometric lift.

## A low-dimensional calibration

Set K = S², A = ΩS³ with bottom inclusion i from K, and h = H₂ mapping A into ΩS⁵. The map q from ΩS⁵ to S³ restricts on the bottom to η₃. We use the James model, in which h is trivial on K, and its restriction to the second word stage collapses K and has degree one on the smash quotient. These facts follow directly from taking the ordered pairs of distinct letters. The equivalence between the free-group and James models preserves the bottom inclusion and ordered-pair map, as in the original comparison.

Evaluate L on η₃ = Eη₂. The input representing the adjoint of η₃ is iη₂ from the 3-sphere into A. The null that defines the Moore extension has the following parts.

1. The precomposition by a degree-two map of the source of iη₂ is changed to pointwise squaring in A, then to the map on A induced by a degree-two map of K.
2. Naturality puts this last map inside h as degree four on the 4-sphere. The null of the degree-four composite with the extension of η₃ is used there.

The second part is constant on iη₂ because h kills K. In the first part there is a homotopy in A with endpoints i(η₂ ◦ 2) and i(2 ◦ η₂). It determines a class in π₄(A,K), by coning the two boundary copies of the source in the relative homotopy construction, or equivalently by taking the track relative to the endpoints in K. Its boundary is, up to sign, 4η₂ − 2η₂ = 2η₂. Here the degree-two map on the target of η₂ multiplies the Hopf invariant by four and the map on its source multiplies it by two.

The pair (A,K) is 3-connected, with its first relative cell in dimension four and subsequent cells in dimensions at least six. Relative Hurewicz therefore identifies π₄(A,K) with a copy of the integers localized at two. The attaching map of the fourth cell is the Whitehead square on the 2-sphere, equal up to sign to 2η₂. This also follows directly by folding the two axes in S² × S² to form the second James stage. The indicated track is a generator, independent of any choice of homotopy. Its image under h is a generator in π₄ΩS⁵. Application of q now gives

    L(η₃) = η₃ p  on P₃.

For precision about the track, one may take the relative adjunction π₄(A,K) = π₁(Map_*(S³,A), Map_*(S³,K)) at the constant map. Translate the path by the negative of its starting point using the suspension cogroup operation of S³. The new initial point contracts within K, the new endpoint gives the difference of the two classes in π₃K, and the path under h is unchanged up to homotopy.

The adjoint construction of L on ΩA is natural on precomposing its parameter sphere by η₂. On the top sphere of P₄ this gives η₄. Consequently

    L(η₃²) = η₃² p  on P₄.

The class η₃² is nonzero of order two and has primary symbol the unique unit of U(5,2), by the Hopf column out of U(4,1). The pure top after pinch still has that symbol. Indeed U(4,2) vanishes, the first boundary from U(5,1) vanishes, and earlier incoming sources are empty. Hence G(5,2) on that unit is one.

Run **python3 -B calibrate.py**. It repeats the geometric comparison equations with coefficient bound 12 and stage bound 17. Precisely the same free scalar occurs on G(5,2) and the diagonal of G(198,13), with no off-diagonal entries on the latter. This proves the assertion. At (198,13) there is no incoming primary top column from U(198,12), and the lower-cell value on 2 vanishes by [the comparison](README.md).

## The actual comparison modulo a pinch

Write x = Hβ and let x̄ be any extension of x across Pₙ, in high degrees. Such extensions exist because 2Hβ = 0. Then Lβ differs from q x̄ by a top pinch of an involution, meaning a class killed by two. This assertion concerns actual homotopy, without a bound for the filtration of the chosen x̄.

Here is a verification. Work after the adjunctions that replace ΩS⁵ by Z = Ω³S⁵ and q by g = Ω²q, so that the needed nullhomotopy of g ◦ 2 is available on the entire space. Indeed [Theriault, Lemma 3.2 and the preceding fiber diagram](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/A91D310265DC90779CC2A34CAFDED0F0/S0008439500021172a.pdf/div-class-title-2-primary-exponent-bounds-for-lie-groups-of-low-rank-div.pdf#page=8) identifies the second power on Z with (ΩE²)(Ωφ). The composite g(ΩE²)(Ωφ) is null by the upper fiber row.

On Z the looped degree-four map is homotopic to the fourth power on each finite subcomplex. To see it, apply the Hilton–Milnor splitting to the pinch into four copies of the target sphere, evaluated on the triple suspension adjoint of the inclusion of the subcomplex. After folding, the six pair terms contribute the same composition with the Whitehead square of the 5-sphere and hence cancel. Indeed projection onto each ordered pair of summands gives the same two-summand pinch, and the square is killed by two by the graded sign rule. The three-letter bracket on the generator vanishes by the graded Jacobi identity since three is a unit at two. Every bracket of larger length vanishes as well. Brackets of two squares reduce to three-letter brackets by Jacobi, and longer words contain a vanishing bracket. The four singletons give the fourth power by adjunction.

The homotopy in the first part of the construction takes place before applying q, so it gives a path from twice the adjoint of x to the looped degree-four map applied to that adjoint. Append the preceding comparison to obtain a path to four times the adjoint of x. Transport the prescribed final null along this comparison. Replace it by the null of (g ◦ 2) ◦ 2 obtained from the null of g ◦ 2 above. The change is measured by a single map on the suspension of the finite subcomplex evaluated on the suspended adjoint of x. The subcomplex can contain both the image of the sphere and a null of its double, by cellular approximation and compactness. This change is killed by two since the adjoint of x is. If needed one can do this on a finite subcomplex of a CW model throughout.

Choose a null of twice the adjoint of x. The square obtained by applying the nullhomotopy of g ◦ 2 to this chosen null identifies the replacement track, relative to its endpoints, with g applied to twice the chosen null. Thus the whole replacement comes from an extension x̄ under q. Finally any two extensions differ by v p and 2qv = 0, so the claim holds for every extension.

In particular the congruence of [the possible half argument](../projective/half.md) applies to the original Lβ. Indeed its change under a top correction d p is J²d, which is a double whenever 2d = 0, by [the EHP calculation](../identities/power.md). The coefficient β in the correction βp is an element of order four if it realizes the specified symbol, so this invariance does not justify dropping the correction.

Also, in actual homotopy,

    J²(Lβ) = p* D²β.

For q x̄ this follows by applying J once to the formula Jq = η₃². Its proof by the James splitting applies on the suspended Moore source as well. Thus J²q x̄ = η₃³ E x̄ = 2ν′ E x̄. Here the right factor is a suspension, so composition distributes. The Moore identity turns this double into the top pinch of (ν′ E x)η = eDβ = D²β. A top correction d p with 2d = 0 contributes the pinch of J²d, hence zero.

None of this forces β to survive. The primary operation h₀ at U(200,14) has output line 256. In particular a pure top with mask 256 at U(200,15) becomes a primary boundary on the Moore source, and its disappearance there is insufficient to prove that it is an actual double.
