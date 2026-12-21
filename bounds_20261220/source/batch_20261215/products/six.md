# A six-cell pairing and its cancellation

Use the tower assumptions of [the product argument](../../lower_20261215/bockstein/detection.md) and binary masks in the project's bases. The filtration-nine symbol on the bottom of the six-cell complex below would yield test value 56. The natural three-cell extension contributes a second term of value 56. Their sum is zero. **This certificate adds no summand.** Run sh six.sh to regenerate the Tor tables and compare with [six.json](six.json).

## The complex exists

Work stably at two. Let \(K=C\eta\wedge C\sigma\). Extend \(\nu\) to \(v:\Sigma^3 K\to S^0\). The first two obstructions vanish since \(\nu\eta=\nu\sigma=0\), and the last is in stem 12, zero. Here and below use the [low sphere chart](six.json) and the [proof for νσ](../../lower_20261215/literature/right.md). By duality coextend \(\nu\) to \(w':S^{17}\to\Sigma^4 K\), using \(DK=\Sigma^{-10}K\) for Spanier–Whitehead duality.

The obstruction \(v\Sigma^{-1}w'\in\pi_{16}S\) vanishes. Indeed \(\eta v\) vanishes on \(\Sigma^3 C\sigma\) since \(\eta\nu=0\) and stem 12 is zero. Factor its suspended version through \(\Sigma^6 C\sigma\). Any such factor is a sum of a multiple of \(\nu\bar\nu\), with \(\bar\nu\) an extension of \(\nu\) over the sigma attachment, and a top pinch followed by an element of stem 14. This uses \(\pi_6 S=\langle\nu^2\rangle\). Thus \(\eta(v\Sigma^{-1}w')\in\nu\pi_{14} S\). But \(\eta\) is injective on stem 16 with visible products \(40\to49\), \(67\to75\) in filtrations 3 and 8. Of the stem-14 generators, \(\sigma^2\) kills \(\nu\) and \(\kappa\) has visible \(\nu\)-product \(42\to61\) in filtration 5. The subgroups intersect trivially. These row tests are reproduced from [the project chart](../../work/lower/stable.py).

Lift \(w'\) to \(w:S^{17}\to C(v)\), and take \(Y=C(w)\). Its cells in degrees \(0,4,6,12,14,18\) have indecomposables
\[
 0\xrightarrow{4}4,\quad 4\xrightarrow{2}6,\quad
 4\xrightarrow{8}12,\quad 6\xrightarrow{8}14,\quad
 12\xrightarrow{2}14,\quad 14\xrightarrow{4}18.
\]
Numbers on arrows denote square indices. All remaining squares follow by Adem. The subcomplex on the first three cells is denoted \(D\). See the [independent right lift](../right132/RIGHT_LIFT.md) for a filtration-five class of stem 69 on \(Y\) pinching to \(\sigma g_2\).

## The left bottom and a natural extension

Take the actual \(x_{62}\) of [the degree-62 construction](../../lower_20261215/root/scale/order.md#keeping-the-extension-in-filtration-eight). Its adjoint is \(u^\# w_4\), where \(u:P_{31}\to S^3\) extends \(k\nu\) and \(w_4:S^{63}\to P_{32}\) coextends \(\theta_4\). The [James calculation](../../lower_20261215/geometry/anu.md#two-james-calculations) writes \(2w_4\) as \(i\eta p w_4\) plus a multiple of \([i,i]\). The first term dies under \(u^\#\) since \(\nu\eta=0\). The second maps to the Whitehead square adjoint to the Samelson square of \(k\nu\). The latter factors through the smash square of \(k\nu\), which factors through \(E^{31}(k\nu):S^{62}\to S^{34}\). This is stable and zero by the [quadratic transfer](../../work/lower_ehp/transfer.md) applied in degree 28. Namely a space self-equivalence sends the stabilization of \(k\) to \(\bar\eta qk\), and \(\nu\bar\eta=0\) by stable stems 4 and 5. Hence \(2x_{62}=0\).

Choose an extension \(A:P_{62}\to S^3\). It has filtration 7 with zero top coefficient by the chart. Extend \(\sigma\) stably across \(\Sigma^7D\) to \(H\) by \(\sigma\nu=0\) and \(\pi_{12} S=0\). For this construction take the realization of \(D\) whose \(\tilde\eta\) lifts to \(D_6\) on cells \(6,10,12\) by \(\nu_6\eta_9=0\). Such a choice is compatible with \(v\) above by first choosing its restriction to \(C\eta\), then extending over the sigma cells. Choose \(w_5:S^{127}\to P_{64}\) coextending \(\theta_5\) by Freudenthal surjectivity. Its cone has bottom \(Sq^{64}\) by [the Moore coextension argument](../../lower_20261215/geometry/x61.md#the-next-symbol). Form
\[
 \Sigma^{133}D \xrightarrow{D_6\wedge w_5} \Sigma^{70}(D\wedge M)
 \xrightarrow{H\wedge M} P_{63} \xrightarrow{A^\#} BS^3 .
\]
The middle map is in the stable range and the other maps are actual. The adjoint gives \(B:\Sigma^{132}D\to S^3\).

## The numerical test

The [verifier](six.py) computes both primary connecting maps by evaluating each admissible word of the unstable differential on the two cones. The first cone has cohomology \(H^* C(H)\otimes H^* M\) with \(Sq^8\) into the new bottom. The second uses \(H^*D\otimes H^*C(w_5)\). The only nonzero first symbol is \(U(69,8)[1]\). The second, in filtration 9, has coefficients \((1,0,1)\) on degrees 132, 136, 138. In particular the bottom realizes \(U(132,9)[1]\) since degree 133 has no possible incoming source. The top coefficient is forced in this construction by the cross terms of the second cone.

For the independent pairing extend a primary input on any of the three free coordinates \(U(132,9)[1]\), \(U(138,9)[1]\), \(U(138,9)[2]\) across \(Y\) with all other coefficients zero. All three satisfy the primary cocycle condition. There is no lower-filtration input. The induced masks at \(U(201,14)\) are respectively \(2,2,36\), giving \(R\)-images \(56,56,0\).

For details of the finite multiplication, let \(F\) be the unstable resolution in the project, \(Q\) the stable right resolution of \(\mathbb F_2\) obtained by conjugating the minimal left resolution. In the double complex start at \(x_0=1\otimes g\) for each target generator. Solve \(d_Q x_i=(1\otimes d_F)x_{i-1}\) through \(i=5\) by [binary elimination](tor.inc). Project the \(F_9\) factor via the designated cocycle into \(H^*Y\). This is the usual lift of the induced Tor class, dual to composing the two Ext classes. The relevant terms of \(Q\otimes H^*Y\) in degrees 4 through 6 have dimensions \(4,4,6\), with ranks \(1,0\) for the two differentials. Every projected vector is zero or the cycle supported on the top cell paired with \(\sigma g_2\), so no unspecified lower-cell coefficient of the right lift enters. Independently all three filtration-ten coefficients in degree 157 have zero product with \(g_2\) in this target.

For any actual extension over \(Y\) of this particular \(B\) with its indicated filtration-nine restriction, the first two terms therefore cancel. An extension realizing a different top coefficient could change the result. The algebraic calculation does not establish such an extension.
