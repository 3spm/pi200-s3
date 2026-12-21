# Correcting both Hopf actions in degree 201

Use the project hypotheses, particularly the suspended finite-source and pair-track calculations in `work/differentials`, the comparison and stable-chart inputs of `lower_20261215/LOWER.md`, and the actual identity \(eR=2\) of `power.md`. Unless indicated otherwise, older references below are relative to `lower_20261215` in the full project. The finite test is

```
python3 -B corrected201.py /path/to/full-project
```

Here \(X_n=\pi_n S^3\) at two, \(F^s\) is the ordinary filtration, \(T_s\) retains levels through \(s\), and \(U(n,s)\) is the project second page in absolute degree. Let \(M=S/2\), \(P_j=\Sigma^j M\), with bottom \(i\) and pinch \(p\). The Moore comparison is denoted \(q:X_n\to\pi_{n-4}M\), its height-one localization by \(B\), and \(J_1=L_{K(1)}S\). We also use the stable adjoint of \(q\) on suspended Moore sources. This comparison is distinct from the connecting map in the power identity.

## Statement and low-dimensional input

Start with the order-two class \(x\) of symbol 1 in \(U(62,7)\) and the extension \(A:P_{62}\to S^3\) used in `lift201.md`. Write \(x_{61}\) for the degree-61 class there. That calculation gives
\[
                D_A=A\eta_M-x_{61}\nu p\in F^{10}[P_{63},S^3].
\]
**Low input.** Choose \(A\) as in [the two-suspension calculation](suspend5.md). Then the symbol of \(D_A\) at filtration 10 can be represented by a pure top vector in the span of mask 2 in \(U(64,10)\). There is no bottom term since \(U(63,10)=0\). The bit 1 coefficient would give mask 2 on the fifth sphere in absolute degree 67, filtration 11. The fifth-sphere incoming-boundary calculation, which uses [the hidden doubling argument](h4.md), excludes this coefficient by comparison with the filtration bound on \(E^2(A\tilde\eta\eta)\).

There is an actual order-two element of \(X_{201}\) with symbol 1 in \(U(201,12)\).

## Ingredients from the adjacent degrees

We give details of the new row identifications. For comparison ranges use the paired argument in `root/core/proof.md` and `collective/extend19.md`. The initial bounds in adjacent degrees are the first \(f\) with \(5f>n+13\), and for pages 2, 3 and 4 update
\[
        (i,j)\mapsto (\max(i,j+r),\max(j,i-r)).
\]
At the resulting high thresholds the stable fifth page is final by the Chang comparison used in those proofs. In particular the stable image of an ordinary source cannot be an earlier boundary if it supports a specified later nonzero differential. Conversely an ordinary cycle mapping to a nonboundary stable survivor cannot be hit. All vector masks here are binary with first coordinate 1.

* The generator of \(U(43,8)\) gives a class \(v\) of order two. There is no incoming source and the outgoing targets in degree 42 from filtration 10 onward are removed as in `bockstein/k42.md`. A proposed third differential to \(U(42,11)\) would hit a line supporting a fourth differential. Primary doubling is zero. The two degree-one coefficients on the next correction to \(U(43,10)\) are zero, with no two-arrow paths, so \(2v\in F^{11}\). The degree-43 lines at 13, 16, 18 are respectively removed by an outgoing fourth differential and the fourth and third differentials from \(U(44,12)\) and \(U(44,15)\), all by the one-dimensional Moore comparisons. Thus \(F^{11}=F^{19}\) and localization is injective there. But \(\pi_{39}(J_1\wedge M)\) has exponent two since \(\pi_{38}J_1=0\), so \(2v=0\). Choose a Moore extension \(\bar v\). It starts at filtration 8 since the two cell groups have no lower terms.
* There is an actual \(x_{57}\) of symbol 1 in \(U(57,9)\). Its comparison is the permanent Moore line at \((53,8)\), and its second differential is zero. The target \(U(56,12)\) maps to a nonboundary permanent line. The lines at 13 and 15 support the differentials in `root/core/proof.md`, and 18 is hit from \(U(57,15)\) by a third differential on the one-dimensional comparisons. Higher targets are excluded by the paired comparison. Right multiplication twice by \(\nu\) gives mask 1 in \(U(63,11)\), by the two columns \(1\) and \((1,0)\).
* Put \(b_0=u\kappa\), where \(u\) has symbol 1 at \(U(56,9)\) as in `root/core/proof.md`. Its primary product is 1 at \(U(70,13)\). The product of \(v\) with \(\bar\kappa\) is 1 at \(U(63,12)\). These are the degree-14 and degree-20 filtration-four products recomputed by the checker. Both dimensions are within the product range of `bockstein/detection.md`. The hidden \(\eta\) calculation on \(U(70,13)\) has coefficients \((0,1)\) to \(U(71,15)\) with no two-arrow paths, no carry and no next primary column. Thus \(b_0\eta\) has raw symbol 2 there.
* In fact \(X_{70}=F^{13}\), and every \(b\in X_{70}\) has \(b\nu\in F^{16} X_{73}\subseteq X_{72}\eta\). The first assertion follows from `geometry/zeta.md`, and the second from the zero primary column at 13, the empty line at 15 and `collective/extend19.md`. There is a representative \(r\in F^{14} X_{72}\) for the factor.
* In degree 71 the projections through level 14 of elements in \(\pi_{71}T_{15}\) all come from actual elements. In particular the lines at 9, 10 and 12 are representable, allowing the zero representative for an incoming boundary. The line at 8 supports a second differential and the one at 11 receives one from \(U(72,9)[2]\). The other three lines have zero second differential. At target 13 the comparison is a nonbottom permanent line, with no stable incoming on that vector, by `geometry/zeta.md`. At 16 the only ordinary second cycle is mask 1, detected on the permanent bottom line by the same comparison. The ordinary lines at 17, 19 and 20 each map isomorphically to stable sources of third or fourth differentials. Higher targets are excluded by the paired comparison, as in `global/y_exact.md`. These target arguments work even if the candidate source is itself invisible stably. Subtraction of successive representatives gives the asserted lifting statement through 14. We will also use that \(U(71,12)\nu=U(74,13)\) on the primary page.
* By `bockstein/scale71.md`, \(q\) is injective on \(F^{16}X_{71}\), with its filtration-16 line identified with the permanent \(M(67,15)\) singleton, and localization detects \(F^{17}\). The cofiber records of \(S\to M\to\Sigma S\) at this singleton show that \(ipq\) carries it to a nonzero class of exact filtration 15 in \(\pi_{66}M\). Specifically the pinch sends basis 0 to basis 0 in \(S(66,15)\), and inclusion sends that basis to 1 in \(M(66,15)\), both with zero filtration shift.

We need one further vanishing.

## The complete high subgroup in degree 74

We claim \(F^{14}X_{74}=0\). The second differential at 14 is nonzero. The rank-two fourth differential at 15 and the fourth differential at 16 are proved in `collective/extend19.md`. Filtration 17 is empty.

There are two lines at filtration 18. They map isomorphically to \(M(70,17)\), which has incoming third and fourth differentials. We identify the two ordinary sources for them without guessing any change of Moore basis.

1. The comparison on \(U(75,15)\) is mask 2 in \(M(71,14)\). The two surviving labels in the minimized resolution are top labels 29 and 31. As explained in `collective/extend19.md`, these are the free coordinates on the kernel of \(h_0\) on \(S(70,14)\), and mask 4 in the three sphere coordinates is \(h_1\) times the sole class of \(S(69,13)\). Thus the pinch of mask 2 is exactly this product. In Lin coordinates that sphere generator is 119, and the two Moore basis elements have pinches \(g^2\Delta h_2^2\) and \(h_1\cdot119\). The required line is therefore basis 1, supporting the stated third differential.
2. The comparison on \(U(75,14)\) is mask 4 in \(M(71,13)\), entirely bottom, with retained labels 33, 34, 35. The only retained top label in \(M(72,13)\) is 33, so mask 4 is outside the kernel of \(h_0\) on the corresponding sphere coordinates. In Lin notation the three sphere monomials are 127, 126 and \(g^2n\). Their \(h_0\) products are two independent classes and zero. The primary \(h_2\) product of mask 4 in the Moore resolution vanishes. Lin’s relations show that it vanishes on 127 and \(g^2n\) after bottom inclusion, while \(h_2\cdot126\) is a nonzero Moore basis element. Consequently mask 4 contains 127 and omits 126, up to the possible \(g^2n\) term. The latter term is hit by a third differential. The 127 line supports the fourth differential.

Both ordinary second differentials vanish. For the source at 14 the third target is empty. The target at 18 has no ordinary incoming second differential. The indicated stable outputs are independent in consecutive quotients, forcing both arrows by naturality.

The line at 19 maps isomorphically to a third-differential source. At 20 and 21 the incoming arrows come from the two lines of \(U(75,17)\) with isomorphic Moore comparison, whose two second differentials are zero. In the third target at 20 there is no earlier boundary, since the only possible source \(U(75,18)\) compares isomorphically to a fourth-differential source. For the fourth target at 21 the third differential from that same source at 18 is zero by injectivity at the target (the possible ordinary second source at 19 is absent). Hence the same source at 18 gives the incoming fourth differential at 22, where the only earlier competitors are absent or have zero second differential. From 23 onward the paired comparison applies, with no stable survivor. This proves the claim.

## Reducing the Moore obstruction to the top cell

Choose \(A\) with \(B(A)=0\) as a stable map \(\Sigma^{58} M\to J_1\wedge M\). To justify this choice, first correct \(x\) by a class in \(F^{20}X_{62}\) using the isomorphism to the localized group in `global/y_exact.md`. The correction is killed by two by high injectivity. It admits a Moore extension vanishing through level 10. Indeed any extension through level 19 is purely top because its bottom is zero there. Its top class can be lifted to an actual degree-63 element through level 10. For this, all later obstructions would hit \(U(62,s)\) for \(s\ge20\), excluded by the paired comparison. Subtract the resulting pinched class. After this correction the localized map on \(A\) factors through its source pinch. Subtract a further pinched element from \(F^{20}X_{63}\), which maps onto \(\pi_{59}(J_1\wedge M)\) by the same page-five surjectivity argument for degrees 62 and 63. There are two high Moore lines, at filtrations 29 and 30, agreeing in order with that localized group. These changes preserve the low input.

Now \(x\eta\sigma=0\) by `global/y_exact.md`: the localization of \(x\) vanishes and hence the correcting coefficient there is zero. Thus
\[
                 A\eta_M\sigma_M=\chi p,\qquad \chi\in X_{71}.
\]
The adjoint of \(pq(A):\Sigma^{58}M\to\Sigma S\) corresponds by Spanier–Whitehead duality to an element \(a\in\pi_{58}M\). Dualizing the source pinch as bottom inclusion gives
\[
                  ipq(\chi)=\pm a\eta\sigma\in F^{32}\pi_{66}M .
\]
Indeed \(a\) starts at 9, so \(a\eta\) is at least 10 in \(\pi_{59}M\), and the stable product calculation of `geometry/zeta.md` applies. Also \(B(\chi)\) lies in \(2\pi_{67}(J_1\wedge M)\) by exactness. In fact this double subgroup is zero. By the localized Moore identity its elements are \(i\eta\) on \(\pi_{66}J_1[2]\), and \(\eta\) sends the order-two group \(\pi_{66}J_1\) to elements killed by two in the cyclic order-eight group \(\pi_{67}J_1\), all divisible by two.

For the comparison with \(b_0\), note that \(pq(u)\in F^8\pi_{51}^S\). The lines there in filtrations 8 and 9 have actual lifts through the pinch of \(C\eta\) by the permanent classes in stem 53 with Lin monomials \(53,1,2\) and \(13,1,15\). Their pinches are \(h_2\cdot53\) and \(g n\). The next sphere lines in stem 51 start at filtration 25, whereas stem 52 has none that high. It follows by subtraction that \(\eta pq(u)=0\), and hence \(ipq(b_0\eta)=0\). Also \(B(b_0)=0\) since \(\pi_{14}J_1=0\).

We next show
\[
             \chi p\equiv b\eta p\pmod{F^{16}},\qquad b\in\{0,b_0\}.
\]
By `collective/k13.md`, \(q(x)\eta\) is in filtration at least 12 in Moore stem 59. At \(U(63,11)\) the comparison has columns \((0,1)\) into a nonboundary permanent line. Thus the only possible symbol of \(x\eta\) there is a multiple of mask 1. Subtract the matching \(x_{57}\nu^2\), then the matching \(v\bar\kappa\) at filtration 12, allowing zero coefficients throughout. There is no line at 13. This proves
\[
                     x\eta=e_0 x_{57}\nu^2+d_0 v\bar\kappa\pmod{F^{14}} .
\]
The notation \(e_0,d_0\) here denotes binary choices. This use of raw symbols is valid even if a matching class is an incoming boundary.

Take \(D\) extending \(\nu^2\) in filtration two with \(D\sigma_M=0\), as in `literature/right.md`. Form
\[
          Y=A\eta_M-x_{61}\nu p-e_0x_{57}D-d_0\bar v\bar\kappa_M .
\]
Its bottom lies in \(F^{14}\), and the whole map starts at 10 with the same symbol as \(D_A\). All subtracted terms vanish on precomposition with \(\sigma_M\), by the cited right actions and \(\nu\sigma=0\).

## Two partial corrections

We calculate \(Y\sigma_M\) through level 15. Only \(Y\) through level 14 matters, by the one-step shift in `batch_20261215/transfer/PROOF.md` in the full project. For the subtractions below we use representatives that lift through 15. Once the lift exists, all choices give the same product through 15 because the final layer is a mod-two GEM and the right action is cohomologically zero. Precomposing a pinched class therefore just gives the pinch of its ordinary product.

At 10 the allowed top mask 2 is the \(\nu\) product of mask 1 at \(U(61,9)\). That class has a representative through 14. Its second differential is zero. To check the third, use \(U(58,8)\nu=1\) at \(U(61,9)\). The former has zero second differential, and its third differential can only have mask 1, or zero, in \(U(57,11)\), since the second column detects a nonboundary permanent line and the source compares to a permanent line. The first column has zero \(\nu\) product. The fourth target at \(U(60,13)\) is hit by a third differential from \(U(61,10)\), by the one-dimensional comparisons. The fifth target at \(U(60,14)\) maps to a nonboundary through the fifth page, while the source comparison is zero. This proves the lifting claim. Multiply this partial representative by \(\nu\) and pinch. This lifts through 15 and its \(\sigma_M\) product vanishes there. Indeed \(\nu\) extends across the cone of \(\sigma\) and the extension itself is cohomologically zero, so the extended composite lifts one more step. Subtract as needed. Under the weaker alternative in the statement one may also subtract the pinch of \(x_{57}\sigma\) here.

At 11 the pure top generator is the \(\nu\) product of the sole line in \(U(61,10)\). Choose a representative \(t:S^{61}\to T_{12}\) since its second differential vanishes. We claim that \(t\nu\) admits a lift through 15 whose \(\sigma\) product is zero through 14, with mask in the span of 2 at 15.

For the claim choose \(a_0:\Sigma^{63}C_\sigma\to S^{60}\) extending \(\nu\). The obstruction to lifting \(t\) through 15 is a map
\[
       o:S^{60}\longrightarrow \mathrm{fib}(T_{15}\longrightarrow T_{12}),
\]
obtained by the boundary homomorphism. The obstruction to lifting \(t\Sigma a_0\) is \(o a_0\) by naturality. The cone of \(a_0\) has cells 60, 64 and 72 with \(Sq^4\) followed by \(Sq^8\), so its bottom-to-top functional is \(\xi_2^4\). Indeed the reduced coproduct is \(\xi_1^8\otimes\xi_1^4\), with no primitive ambiguity in degree 12. The first coordinate of \(o\) lies in the singleton \(U(60,13)\). The primary arrow on this cone is zero into \(U(63,14)\) and \(U(71,14)=0\). The two secondary entries from \(U(60,13)\) into \(U(63,15)\) and the first coordinate of \(U(71,15)\) are zero when evaluated on \(\xi_1^4\) and \(\xi_2^4\), respectively. Both have no two-arrow paths, as checked by the same calculation as `root/extend/threecells.md`. The primary ambiguity from \(U(60,14)\) is zero on both entries, and the middle-cell ambiguity from \(U(64,14)\) has zero \(\sigma\) column. Thus the obstruction is zero through 14 and at 15 can be represented entirely on the top cell by a multiple of mask 2.

Equivalently, choose the lift of \(t\Sigma a_0\) to 14 specified by this representative, then lift its bottom restriction through 15. The obstruction to extending the latter over the top cell is exactly the stated mask at 15. Here we use the relative path description of the obstruction. A homotopy into the last layer for the boundary map supplies the lift to the preceding stage, and the zero bottom component supplies the lift on the bottom cell. Restriction of that lift along the attaching map represents the last obstruction. This proves the claim. Subtract the pinch of the resulting bottom map as needed.

The remaining map starts in filtration 12, with bottom still zero through 13. The single pure top at 12 is hit by the second differential from \(U(65,10)\), so it may be removed also on the Moore source by pulling back a boundary through the pinch. At 13 subtract the pinch of a representative of \(U(64,13)\) through 15, available since its second differential vanishes. The primary \(\sigma\) product is zero. Again there are no two-arrow paths to the first coordinate of \(U(71,15)\) and the secondary coefficient evaluated on \(\xi_1^8\) is zero. The next primary column is zero.

Finally the remaining filtration-14 Moore symbol has zero primary \(\sigma_M\) product on the first coordinate of \(U(71,15)\). On the top input this is the ordinary zero column. On the bottom input the Cartan functional is \(\xi_1^8\xi_1\) in the cone \(C_\sigma\wedge M\), and the indicated primary matrix entry has low bit zero. There is no \(U(70,15)\). Together these computations give the desired congruence since \(b_0\eta\) realizes mask 2.

By exactness on \(P_{70}\) the difference \(\chi-b\eta\) is a double through level 15. Any such double is the projection of an actual double. Indeed lift its half through level 14 by the degree-71 argument above. The possible difference on the last layer is killed by two. Subtract the resulting actual double, obtaining \(\chi'\in F^{16}X_{71}\) with unchanged pinch. Neither the subtracted double nor \(b\eta\) changes the two vanishing tests, since \(ipq\) kills doubles and the localized group has exponent two. The filtration-16 line is excluded by \(ipq(\chi')\in F^{32}\). Localization now gives \(\chi'=0\). We conclude that
\[
       C=A\sigma_M-bp:P_{69}\longrightarrow S^3,
       \qquad C\eta_M=0,\qquad C\nu_M=-r\eta p
\]
with \(r\in F^{14}X_{72}\) as above. The same conclusions hold when \(b\) is replaced by \(b+Rd\) for an arbitrary \(d\in X_{71}\), changing \(r\) accordingly. Indeed \((Rd)\eta=2d\) by the power identity and \(2p=0\).

## An actual extension with controlled double

Put \(T=\operatorname{cofib}((\nu,\eta):S^3\vee S^1\to S)\) with pinches \(p_\nu,p_\eta\). For an arrow \(a:D\to E\) of spectra define
\[
 V(a)=\mathrm{fib}\big(D\wedge T\xrightarrow{a\wedge\eta p_\nu}\Sigma^3 E\big).
\]
Here the last map applies the pinch to \(S^4\) and then \(\eta\) to \(S^3\). Equivalently, attach the two cones to \(D\vee\Sigma^2 E\) by the columns \((\nu,\eta a)\) and \((\eta,0)\). For \(a=p:P_{69}\to S^{70}\), the preceding identities give a map
\[
               C_+:V(p)\longrightarrow S^3
\]
restricting to \(C,r\) on the two initial summands. This is a map in spaces, with nulls chosen as below. Write \(X\) for its restriction to \(S^{69}\wedge T\) along the bottom inclusion with the standard null of \(pi\).

Use the \(y\) killed by \(\eta\) in `literature/extend_eta.md`, and a right lift \(L:S^{201}\to\Sigma^{132}T\) with pinches \((y,-\gamma)\) from `bockstein/detection.md`. It lifts further to \(\widehat L:S^{201}\to V(1_{S^{132}})\) since \(\eta y=0\). Let \(w:S^{132}\to P_{69}\) be the Moore coextension of \(\theta=\theta_5\) used in `lift201.md`. The square with horizontal arrows \(w,\theta\) from \(1_{S^{132}}\) to \(p\) gives
\[
         f:V(1_{S^{132}})\longrightarrow V(p),\qquad z=C_+ f\widehat L .
\]
We may realize these maps in spaces. For \(f\) the source has dimension 136 and the target starts at 69, so stabilization is bijective, including on the groups needed for its restrictions and sums. The right lift is well within the suspension range. The spaces and the smaller auxiliary maps above are also available by Freudenthal, using suspended models of the attaching maps.

The symbol of \(z\) is 1 at \(U(201,12)\). Here are the details of the modification to the primary calculation in `lift201.md`. On the two initial spheres the left factor \(C_+f\) is \(A\sigma_M w-b\theta\) and \(r\theta\), respectively. The corrections have filtration at least 15 and 16. Its filtration-9 symbol therefore vanishes on the extra sphere of dimension 134, and is pulled back from \(\Sigma^{132}T\) by the coefficient exact sequence. On that quotient its restriction to the \(\nu\) cone is specified uniquely by the bottom, since \(U(136,9)=0\). Any ambiguity on the \(\eta\) cell contributes nothing since the pinch to that sphere is \(-\gamma\) of filtration at least 5. For the right factor the extra sphere has stem 67 with zero Ext through filtration 3. The other three cells have no Ext in filtrations less than 3, as in the original right lift. Thus \(\widehat L\) has filtration at least 3 and its symbol projects to that of \(L\). Naturality of the primary pairing now gives precisely the product in `lift201.md`, with no earlier incoming source.

For the double, use that \(V\) is additive on the stable arrow category, since it is the fiber of a natural transformation between exact functors. A map from an identity arrow to \(p\) is determined by the first map of the square, including its homotopy data. The reason is that the choice of the other map together with a specified path to \(pw\) is contractible. By the Moore identity \(2w=i\eta\theta\). Thus the doubled square factors through the arrow \(S^{69}\to0\), first by \(\eta\theta\), then by \(i\) with the standard null of \(pi\). Applying \(V\) gives the stable equality
\[
       2f=(i\wedge 1_T)\eta_T(\theta\wedge1_T)\mathrm{pr}
          =(i\wedge1_T)\lambda\theta p_\nu\mathrm{pr}.
\]
Here \(\mathrm{pr}:V(1_{S^{132}})\to\Sigma^{132}T\), and \(\eta_T=\lambda\Sigma p_\nu\) as in `collective/extend.md`. In particular \(\lambda\) is a combination of \(\ell_\nu,\ell_\eta:S^5\to T\) pinching respectively to \(\eta\) on the \(\nu\) cone and \(\nu\) on the \(\eta\) cone. By the dimension inequality the equality is valid for the space representatives. Precomposition preserves sums into the group \(S^3\), and the coproduct sum on the suspended domain agrees with the target sum. Hence
\[
                      2z=X\lambda\theta y .
\]

## Freedom in the nulls

Choose the \(\nu\) null using the extension of \(\sigma\) over \(C_\nu\), smashed with \(M\), followed by \(A\). Use the homotopy \(b\nu=r\eta\) pulled back along the pinch to cancel the remaining two terms. On the ordinary bottom this latter homotopy is constant. Therefore \(X\ell_\nu=0\), since before applying \(x\) the intervening composite belongs to stable stem 12.

Start with any \(\eta\) null on the full Moore source. Its ordinary bottom gives a null of \(x\sigma\eta=x\eta\sigma\). Let \(G:\Sigma^{63}C_\sigma\to S^3\) be the corresponding extension of \(x\eta\). For \(a_\nu:S^{74}\to\Sigma^{63}C_\sigma\) pinching to \(\nu\), one has
\[
                        X\ell_\eta=G a_\nu .
\]
Indeed push out along \(\eta\) to the cone of \(\eta\sigma:S^{70}\to S^{62}\), as in `collective/extend.md`. The maps from the two coextensions agree in that cone since both pinch to \(\nu\) and their difference factors through \(\pi_{74}S^{62}=0\).

We can change \(G\) by any map \(d\in X_{71}\) pulled back by its top pinch. Replace \(b\) by \(b+Rd\) and choose the additional \(\eta\) null via the equality \((Rd)\eta=2d\) on the pinched sphere followed by the standard null of \(2p:P_{70}\to S^{71}\). On the ordinary bottom the first homotopy is constant. The second restricts to \(d\) up to sign. Explicitly, the cofiber sequence
\[
    S^{70}\xrightarrow{i}P_{70}\xrightarrow{p}S^{71}\xrightarrow{2}S^{71}
\]
identifies the quotient of \(P_{70}\) by \(i\) with \(S^{71}\). The extension of \(p\) over the cone on \(i\) is the identity of that quotient. The connecting null of \(2p\) restricted to \(i\) is the identity on the suspended bottom, up to orientation, by the next cofiber square. Equivalently, in the cylinder model of \(P_{70}=C(2)\), the null slides the bottom once along the suspension coordinate while the attached cone traverses that coordinate after the degree-two attaching map. Postcomposition by \(d\) gives the claimed change. Sign can be chosen by replacing \(d\) with its negative. The accompanying change of \(r\) preserves the \(\nu\) argument.

To finish, subtract from \(G\) the specified extension \(e_0 x_{57}\nu\bar\nu\) of the possible filtration-11 bottom, where \(\bar\nu\) extends \(\nu\) across \(C_\sigma\). Its value on \(a_\nu\) vanishes by \(\nu\langle\nu,\sigma,\nu\rangle=\nu\sigma^2=0\), as in `collective/extend.md`. The remaining bottom starts at filtration 12. We may put the entire remaining extension in filtration 12 by adjusting its top. In detail, its restriction through level 11 is purely top. At 8 the potential top is excluded by the second differential, or equivalently by choosing the null of the bottom through 11 and using its obstruction at 12. More directly, the only earlier top line at 8 supports that second differential already through level 10. At 9 and 10 the possible top lines admit actual representatives by the degree-71 argument. At 11 the top is a second boundary. Successive subtraction of these actual pinched maps thus leaves zero through 11.

Composition with \(a_\nu\) gives an element of \(F^{13}X_{74}\). The primary column \(U(71,12)\nu=U(74,13)\), together with representability in degree 71, allows one further adjustment of the top killing its symbol. If the source is an earlier boundary, the indicated product is itself zero on the final page and no adjustment is necessary. By \(F^{14}X_{74}=0\) the adjusted value is zero. We have obtained \(X\ell_\eta=X\ell_\nu=0\) and consequently \(2z=0\).

## Numerical consequence

With the notation of `adjacent.md`, the constructed \(z\) projects to the missing generator of \(Z/Z^\circ\) and has zero double. Therefore \(2Z=2Z^\circ\), so the correction \(c\) in that argument is zero. This gives
\[
                        a_{200}\ge 3+b_{199}+b_{201}.
\]
The particular element \(Rz\) has zero right \(\eta\) product by \(eR=2\). No positive lower bound for \(b_{200}\) follows from this element alone.
