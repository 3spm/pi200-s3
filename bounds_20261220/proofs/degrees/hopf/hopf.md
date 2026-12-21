# Removing the filtration-13 obstruction to a zero η product

Work at two with the project hypotheses on the unstable Adams tower, the comparison maps, finite-source operations and the stable tables. Let \(X_j=\pi_j S^3\). Write \(U(j,f)\) for the second page for \(S^3\) in **absolute** degree \(j\), and \(U_m(r,f)\) for that of \(S^m\) in **relative** degree \(r\). Thus \(U(j,f)=U_3(j-3,f)\). Brackets contain binary masks, with the first basis vector labeled 1. Let \(T_k\) retain levels through \(k\). Run **python3 -B check.py** in this directory. That command includes the subsidiary [five-sphere calculation](h473.md). The earlier steps have their own [degree checker](../check.py).

**Claim.** There exists \(x\in F^9 X_{76}\) of order two with symbol \(2\) in \(U(76,9)\) and \(x\eta\in F^{14} X_{77}\). In conjunction with [the higher-filtration corrections](../reduce77.md), one can preserve this symbol and order while achieving \(x\eta=0\).

## Through filtration 12

Start with [the actual second bit](../s76.md), corrected to order two by [the Moore argument](../ord76.md). Its \(\eta\)-product starts at 12 by [the cone calculation](../y170.md). The right \(\nu\)-columns on \(U(77,12)\) are \((1,0)\) into the one-dimensional \(U(80,13)\). This target has no incoming boundary. The second differential from \(U(81,11)\) is zero and the sole lower source \(U(81,10)\) lifts through level 16 by [the degree-81 construction](../nubit.md). Since \(\eta\nu=0\), the product \(x\eta\) therefore has only bit 2 available here.

Bit 2 is the right \(\eta\) of \(U(76,11)[2]\). This latter class is realizable. Its comparison to \(M(72,10)\) has mask 1 in the minimized resolution, with cell tags \((0,1)\). This is the unique bottom line, local index 1 in the stable database, permanent with no possible incoming differential. The ordinary second differential is zero. All ordinary higher targets in degree 75 are excluded as in [s76.md](../s76.md). In particular the target at 14 supports a fourth differential and that at 15 supports a third. The terms at 17, 18, 20 and 21 have disappeared by page five, 16 and 19 are empty, and the higher targets inject into the stable comparison where this source has zero differential. Subtract a representative if needed. Correct the order again by [ord76.md](../ord76.md), which changes \(x\) only from filtration 13 on. Henceforth
\[
               2x=0,\qquad x\eta\in F^{13}X_{77}.
\]

## Computing the James–Hopf coefficients

Use \(H:\Omega S^3\to\Omega S^5\), the second James–Hopf map. The first part of [the filtered comparison](../../../source/bockstein_20261214/R_comparison.md) gives its shift \(-1\) before the subsequent map into \(S^3\). Both looped sphere towers use the same comparison via the total filtration. In the argument for \(S^5\) one substitutes the reduced suspension \(S^5=\Sigma S^4\) for \(S^3=\Sigma S^2\). The weight estimate for \(H\), the total filtration and the comparison to the ordinary towers are unchanged. In particular \(H\) gives an ordinary spectral sequence map of shift \(-1\).

For precision, the code uses only necessary comparison equations. Transfer the layer maps to minimal coordinates by the scalar-pivot removal and inversion in the cited comparison. With the layer factors already looped once, an input at absolute degree \(n\) has degree \(n-1\). The operation on it is needed through excess \(n-2\), and the adjacent comparison squares are required through excess \(n-3\). The shift in the *indices* of the layers changes no excess bound. In dual coordinates, a generator of \(S^5\) at absolute degree \(m\) and filtration \(s-1\) maps into generators of \(S^3\) at absolute degrees \(n\le m\), filtration \(s\), with coefficients of operation degree \(m-n\). At \(s\ge3\) impose the comparison square in each degree \(d=m+1-n\) between 1 and 18 for \(n\ge4\). This uses the two ordinary minimal matrices, composing coefficients by Steenrod multiplication in the indicated excess range. Only entries of lower operation degree enter each equation, by minimality. Omitting the other equations weakens the test. There is no gauge fixing. The only normalization is \(H:U(6,2)\to U_5(1,1)\) nonzero by the low-dimensional EHP computation in the cited comparison. In fact \(H\) is surjective there and the filtration-three input can only land in filtration at least two, where the target vanishes.

The solver [hopf.cc](hopf.cc) uses these equations through absolute degree 79 and filtration 15. The forced scalar columns are
\[
       H:U(76,9)\longrightarrow U_5(71,8)\quad (2,4),
       \qquad
       H:U(77,13)\longrightarrow U_5(72,12)\quad (3).
\]
This obtains the required \(H\)-coefficients without identifying a geometric Goodwillie projection with the Moore comparison.

Let \(v=Hx\in F^8\pi_{76}S^5\). It has representative symbol 4, and \(v\eta=H(x\eta)\in F^{12}\), since precomposition by the suspended \(\eta\) commutes with the operation. There is a functional on \(U_5(72,12)\) given by ordinary stabilization at the second page, with columns \((1,0)\). It kills every incoming boundary in the **unstable** group. Indeed its stable target in stem 72, filtration 12 has no incoming differential through page four and survives to page five. The only possible unstable fifth source \(U_5(73,7)\) stabilizes to zero on the second page and there is no lower unstable source. Naturality gives the assertion. This uses no permanence claim for the stable target beyond page five. In particular, if \(x\eta\) has nonzero symbol at 13, the functional on the filtration-12 symbol of \(v\eta\) is one. We prove that it is zero.

## A representative through level 11

Use the finite-source obstruction calculation of [nubit.md](../nubit.md) and [the cone action](../../../source/bockstein_20261214/right_agent/right_source.md). We recall the relevant details. If a map through \(T_k\) has obstruction \(b\) at level \(k+1\), precomposing by a suspended cohomologically zero map gives a lift through \(T_{k+1}\). The obstruction through \(T_{k+2}\) is obtained by applying the primary cone operation to \(b\), on the two-level fiber over \(T_k\). It is read modulo any primary image from the preceding level. For an ordinary sphere in minimal coordinates that latter image is zero. The same two-level calculation gives the leading symbol after precomposition. All right maps below can be desuspended in the indicated high-dimensional stable ranges.

Put \(C=S^{65}\cup_\sigma e^{73}\) with top pinch \(p\). Choose
\[
    t:S^{76}\longrightarrow C,\qquad pt=\nu .
\]
This is possible by \(\sigma\nu=0\). Also \(t\eta=0\), since \(\nu\eta=0\) and the remaining possible term is in \(\pi_{77}S^{65}=\pi_{12}^S=0\). Exactness here is in the stable range. Consequently there is an extension \(\bar t:S^{76}\cup_\eta e^{78}\to C\), still zero on reduced cohomology. We use the low stable relations as in [the earlier stable calculation](../../../source/lower_20261215/literature/right.md).

Take the ordinary symbols
\[
      u=U_5(68,7)[1], \qquad a=U_5(60,8)[2].
\]
The data give
\[
        d_2u=U_5(67,9)[1]=a\sigma,\qquad u\nu=U_5(71,8)[4].
\]
The symbol \(a\) lifts through level 11. Its second differential vanishes. It is \(U_5(53,7)[2]\sigma\) with the left factor a second cycle and the \(\sigma\)-action on \(U_5(52,10)\) zero, so its third differential vanishes as well.

Use this bottom lift on \(S^{65}\). Through level 10 it extends to a map \(B:C\to T_{10}S^5\) starting at filtration 7 with leading top coefficient \(u\). Indeed the composite of the bottom with \(\sigma\) starts at 9 with symbol \(a\sigma=d_2u\). It is therefore null through level 9, and there is no next term since \(U_5(67,10)=0\). In choosing the nullhomotopy, the level-9 obstruction is canceled by the filtration-7 top coefficient \(u\). More explicitly, take the extension problem relative to zero through level 6. The ordinary top through levels 7 and 8 contributes its \(d_2\) at 9, while the bottom starting at 8 contributes its primary \(\sigma\) there. These sum to zero. With the chosen bottom through 11 the remaining obstruction at 11 to extending \(B\) is a pure top
\[
                     b\in U_5(67,11),
\]
a one-dimensional space. It can be read with this bottom fixed.

The composite \(D=Bt\) admits a lift through level 11 with \(D\eta=0\) there, by using \(B\bar t\) and the one-step shift. Its filtration-8 symbol is \(u\nu=4\), since \(pt=\nu\). Its obstruction at 12 is \(b\nu\), with column 4 on \(U_5(67,11)\). Indeed the level-11 obstruction is represented by the pure top above, and on pulling back the two-level obstruction along \(t\) the relevant cone operation is precisely that of \(pt\). The value is independent of the last ordinary level-11 choice, by minimality.

## Removing the filtration-9 ambiguity

Thus \(v-D\) starts at filtration 9 through \(T_{11}\) and has zero \(\eta\) there. By [h473.md](h473.md), every incoming boundary in \(U_5(72,11)\) is zero. The cone calculation for \(S^{76}\cup_\eta e^{78}\) gives the first coordinate in this group as the second coordinate of \(U_5(71,9)\), with no other contribution. In detail, the primary \(\eta\) is zero at 9. In the minimized cone resolution the two pure top columns have zero second differential, and the four bottom columns have top values \((0,1,0,0)\) modulo the image of \(\eta\) from filtration 10. That image is exactly the second coordinate. Consequently bit 2 in the filtration-9 difference must be zero.

Remove bits 4 and 8 by altering \(B\) through level 10 by pure top terms at filtration 8. Indeed both classes of \(U_5(68,8)\) have zero second differential and their \(\nu\)-columns are \((8,4)\). This can change \(b\), and we use its new value. The argument with \(\bar t\) still gives \(D\eta=0\) through level 11.

The remaining possible bit 1 equals \(q\sigma^2\) for
\(q=U_5(57,7)[3]\), by the two successive \(\sigma\)-matrices \((1,2)\) and \((1,0)\). It has a representative \(Q'\) through level 12 with \(Q'\eta=0\) there. To see this, \(d_2q=0\) and \(d_3q=0\). Suspension to \(S^6\) has columns \((8,8)\) on the source and \((2,4)\) on \(U_5(56,10)\), with zero incoming second differential at that suspended target. Thus \(q\) lifts through level 10. Extend \(\sigma^2\) across the \(\eta\) attachment on \(S^{76}\), using \(\sigma^2\eta=0\). This extension to \(S^{62}\) has stable filtration at least two. In its cone the only possible cross-cell operations starting at the target have degrees 15 and 17. The first is decomposable with no intermediate cell, and the second is decomposable with only the first as a possible intermediate value. Thus the primary extension of Steenrod modules splits. By [the finite-source factorization](../../low/suspend5.md) with \(d=62,D=78,v=2\), realize the map by two cohomologically zero transitions. Pull back \(q\) across these, gaining two levels on the entire two-cell source. The bottom symbol is the iterated \(\sigma\) product, by the ordinary composition rule for the restriction \(\sigma^2\). This gives \(Q'\) as claimed. Use \(Q'=0\) if no such adjustment is needed.

## The last obstruction

The difference \(w=v-D-Q'\) through level 11 now starts at 10 and has \(w\eta=0\) through 11. The full ordinary second-differential computation gives zero on all three coordinates of \(U_5(71,10)\). Thus \(w\) lifts through level 12. This conclusion holds for the given level-11 choice because the primary differential on an ordinary sphere is zero. Since \(v\) and \(Q'\) also lift, \(D\) lifts and \(b\nu=0\). The nonzero column calculated above forces \(b=0\).

It follows that \(B\) itself extends through level 11. Using \(\bar t\) again, choose \(D\) through 12 with \(D\eta=0\) through 12. This replacement can change the level-11 coefficient, which has no effect on the filtration-10 symbol of \(w\) or on \(w\eta\) through 11. Recompute \(w=v-D-Q'\) through 12 using this choice.

The primary \(\eta\)-columns on \(U_5(71,10)\) are \((0,2,0)\). Since \(U_5(72,11)\) has no incoming boundary, only bits 1 and 4 remain possible for \(w\). On both corresponding bottom lifts the \(C\eta\) second differential is zero on the top quotient. The full ordinary calculation already gave zero on the bottom. In other words, there is a lift of each bottom symbol through the three levels 10–12 extending over \(C\eta\). Changing that representative at level 11 changes its product only by the primary columns \((0,2)\) on \(U_5(71,11)\). Hence \(w\eta\) in filtration 12 is represented by a multiple of bit 2, modulo incoming boundaries. This proves that the stabilization functional annihilates the symbol of \(v\eta\), because both subtracted terms have zero \(\eta\) through 12.

The functional takes value one on \(H(U(77,13)[1])\). Thus \(x\eta\in F^{14}X_{77}\), proving the claim. Apply [reduce77.md](../reduce77.md) for the actual zero product.
