# An independent lift in filtration 13

Use the notation and comparisons of [the construction in filtration 12](../LOWER.md). Write \(X_n=\pi_n(S^3)_{(2)}\), \(X=X_{200}\) and \(U(n,s)\) for the second page in absolute degree \(n\) and filtration \(s\). The first basis element has mask 1.

**Input.** The [survival proof](../collective/scale61proof.md) and the [order and extension proof](../root/scale/order.md) supply \(x'\in X_{61}[2]\) with symbol 1 in \(U(61,8)\). Then the compatible construction applied to \(x'\) yields an order-two element \(b'\) with symbol 1 in \(U(200,13)\). Together with the old filtration-12 element and the high split element it gives a split \(C_2^3\).

## From 61 to 131

Use the corrected \(x'\) from the order proof, so \(q(x'\eta)=0\) and the [degree-62 factorization](../root/core/proof.md) applies. Choose its extension \(A'_0:P_{61}\to S^3\) in filtration 8 using the [representative of the unique line](../root/scale/order.md#keeping-the-extension-in-filtration-eight) at \(U(62,7)\). Now correct the top by the [degree-70 identity](../global/y_exact.md), preserving filtration 8. As in [the first construction](../LOWER.md#1-the-two-null-relations), \(C'=A'_0\sigma_M:P_{68}\to S^3\) satisfies \(C'\nu_M=C'\eta_M=0\). Precomposition by \(\sigma_M\) raises filtration by at least one. The bottom \(x'\sigma\) has symbol 1 at \(U(68,9)\) since the primary column is \([1]\) and \(U(69,s)=0\) through \(s=7\).

Take a Moore coextension \(w:S^{131}\to P_{68}\) of \(\theta_5\). The filtration-9 representative of \(C'\) is unique on \(P_{68}\) since \(U(69,9)=0\). Its bottom coefficient is 1. The cone of \(w\) has [bottom \(Sq^{64}\)](../geometry/x61.md#the-next-symbol), and the primary column from \(U(68,9)\) to \(U(131,10)\) is \([1]\). Thus \(A'=C'w\) has symbol 1 there. There is no incoming differential since \(U(132,s)=0\) through 8. Commuting \(\eta,\nu\) past \(w\) uses dimensions at most \(134=2\cdot68-2\), giving \(A'\eta=A'\nu=0\).

## All extensions over the two Hopf cells

Let \(W=S^{131}\cup_\nu e^{135}\cup_\eta e^{133}\) with \(C_\nu\) the two-cell subcomplex. Take any extension \(B':W\to S^3\) of \(A'\), and any right lift \(L:S^{200}\to W\) of \((y,-\gamma)\) from [the degree-65 construction](../literature/nu65.md). The right symbol has filtration 3. As shown [for the same complex](detection.md#the-two-leading-classes), the projection to its 135-cell is an isomorphism on this second-page group, with basis \(h_1^2h_6,h_2h_5^2\) on the sphere.

The coefficient sequence and the first filtrations \(9,11,10\) for degrees \(131,133,135\) put \(B'\) in filtration 10. A term in filtration 9 would restrict nontrivially to its bottom, which has no incoming boundary there. At filtration 10 every change preserving the bottom comes from \(U(135,10)\) of dimension two, as \(U(133,10)=0\). Right products from this top group with \(h_2 h_5^2\) and with \(h_1^2h_6\) both have columns \([0,0]\). Thus all top choices give the same answer on both right inputs.

Use first the lift with all free top coefficients zero. The \(\eta,\nu\) columns from \(U(131,10)\) vanish so this defines a primary cocycle. The following are the raw products into \(U(200,13)\cong\mathbb F_2^6\), with columns in the free resolution's computed right bases.

| Bottom mask at \(U(131,10)\) | \(C_\nu\) | \(W\) |
|---|---|---|
| 1 | \(1,0\) | \(1,0\) |
| 2 | \(0,0\) | \(0,0\) |
| 3 | \(1,0\) | \(1,0\) |

For mask 1 or 3 the right kernel pinches to the line \(h_1^2h_6\). As \(h_2h_1=0\), the primary coextension of \(h_1\) over \(\nu\) followed by \(h_1h_6\) supplies this line. After pairing the coextension we are in \(U(136,11)\), where the \(h_1h_6\) product has four zero columns. By associativity and naturality the line lies in the kernel for either complex, hence it is the whole kernel by the table. In particular, any right symbol with top \(h_2h_5^2\), even after addition of \(h_1^2h_6\), gives mask 1. Addition of the other left bottom direction does not change it either.

The [three connecting maps](detection.md#why-the-primary-product-detects-an-actual-composite) apply unchanged with left filtration 10 since \(200+13<2(131+10)\). Therefore the product represents the actual \(B'L\). All possible incoming sources \(U(201,s)\), \(s\le11\), vanish. An actual representative cannot support an outgoing differential. Hence \(B'L\) has exact filtration 13 and mask 1.

## Order and independence

Choose \(y\) [killed by \(\eta\)](../literature/extend_eta.md) and use the [compatible \(B'\)](../collective/extend.md). The doubling formula only needs the same degree-62 decomposition and the corrected top obstruction, both obtained above. It gives \(2B'L=d\,vN\theta_5 y=0\) by the [paired obstruction](../root/extend/threecells.md) and the [degree-73 calculation](../collective/extend19.md). Put \(b'=B'L\).

By [Theriault, Proposition 3.4](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/A91D310265DC90779CC2A34CAFDED0F0/S0008439500021172a.pdf/2-primary-exponent-bounds-for-lie-groups-of-low-rank.pdf#page=8) we have \(2X\subset X_{199}\eta\). This uses only the factorization on homotopy groups, as in [the project argument](../../work/exponent/README.md#geometric-restrictions-on-a-possible-order-four-summand). Now \(X_{199}=F^{12}X_{199}\), and the primary \(\eta\) columns out of \(U(199,12)\) are \([32,0]\). Thus every double lies in \(F^{13}X\) and its symbol there lies in the span of mask 32.

If a sum of the three classes is a double, first compare filtration 12, forcing the coefficient of the earlier filtration-12 class to vanish. Next compare filtration 13. Mask 1 is independent of mask 32 and there are no incoming boundaries, so the coefficient of \(b'\) also vanishes. The old high-filtration generator is already split. This proves independence in \(X/2X\). All three representatives have order two and hence split off \(C_2^3\).

Run **python3 -B scale13.py** after **sh detect_W.sh** to rebuild the two product matrices and check the other primary columns. The [saved certificate](scale13.json) records the filtration thresholds, both free inputs, all top corrections and the test modulo doubles.
