# Two split summands of order two in π₂₀₀(S³)

14 December 2026, New York. Under the project comparisons and stable inputs below,
\[
 \boxed{a\ge2,\qquad a+b\ge2,\qquad a+2b\ge2.}
\]
Each of these lower bounds rises by one from the starting region. The new class has order two and is nonzero modulo doubles, independently of the known split class. The bound \(b\ge0\) is unchanged. The first three sections only require detection. The last section proves order two for a compatible choice of representatives.

## Scope

Let \(X_n=\pi_n(S^3)_{(2)}\) and \(X=X_{200}\). Write \(F\) for the ordinary mod-two unstable Adams filtration and \(U(n,f)\) for the second page in **absolute** degree \(n\) and filtration \(f\). Each mask denotes a vector with the first generator as bit 1. Write \(M=S/2\), \(P_j=S^j\cup_2e^{j+1}\), with bottom inclusion \(i_j\) and pinch \(p_j\). A subscript \(M\) denotes smashing a stable sphere map with \(M\), suspended to the indicated dimensions.

We use the project's [primary and secondary tower comparisons](../work/differentials/tracks.md), the [looped comparison](../work/exponent/comparison.md), the [Moore comparison](../work/highvanish/omega2.md) in the same filtration, convergence and the [split class](../work/lower_ehp/seed.md). The [total filtration comparison](../bockstein_20261214/R_comparison.md) explains the project convention. Inputs include the [Lin–Wang–Xu data](https://zenodo.org/records/14875701) with [Notations 3.5 and 3.6](https://arxiv.org/pdf/2412.10876#page=13) and [Wang's tables](https://github.com/pouiyter/morestablestems/tree/280a6c0d9b9d20dabbbf5b32ab807943cb64b123) for a specific stable relation. The replay checks finite arithmetic. The geometric steps have written proofs.

## 1. The two null relations

The [secondary test](geometry/x61.md), with the [specified mixed James lift](literature/kD.md) and [geometric order calculation](geometry/order_full.md), gives an actual \(x\in X_{61}\) with symbol 1 in \(U(61,7)\) and \(2x=0\). The intermediate estimates for the double in the test note can be omitted.

For one input, here is an alternative verification of \(\pi_{24}^S\nu=0\). The [27-stem comparison](literature/right.md#the-20-stem) gives injectivity of \(\pi_{27}^S\to\pi_{27}j\). In the connective real K-theory fiber sequence the entire \(\pi_{24}j\) comes by the boundary from \(ko_{25}=C_2\), since \(\psi^3-1\) is injective in degree 24. Right multiplication by \(\nu\) kills that source since \(ko_{28}\) is torsion-free. The boundary commutes with stable precomposition.

Apply the [correction lemma](collective/k13.md#correction-lemma) to subtract a class killed by two in filtration at least 20. Retain the name \(x\). Its symbol is unchanged, \(2x=0\), and \(q(x\eta)=0\) for the [Baer comparison](https://arxiv.org/pdf/2609.23984#page=5) \(q:X_n\to\pi_{n-4}M\). The [degree-62 factorization](root/core/proof.md) proves
\[
 x\eta=e\,u\nu^2+d\,v\bar\kappa,\qquad u\in X_{56},\quad v\in X_{42}[2],
 \quad e,d\in\{0,1\}.
\]
That proof compares actual homotopy groups in high filtration using [Chang's theorem](https://arxiv.org/pdf/2009.02834#page=10), ruling out all higher remainders.

Choose extensions \(A_0:P_{61}\to S^3\) and \(\bar v:P_{42}\to S^3\) of \(x,v\). The [right-action calculation](literature/right.md) gives \(D:P_{62}\to S^{56}\) extending \(\nu^2\) with \(D\sigma_M=0\), and gives \(\bar\kappa\sigma=0\). These are in stable range even on the Moore top cells. By exactness for \(P_{62}\), for some actual \(\zeta\in X_{63}\),
\[
             A_0\eta_M=e\,uD+d\,\bar v\bar\kappa_M+\zeta p_{62}.
\]
The [degree-63 calculation](geometry/zeta.md) gives \(\zeta\sigma\in F^{17}X_{70}\). The [exact correction](global/y_exact.md) gives \(z\in F^{20}X_{62}\) such that \(\zeta\sigma=z\eta\sigma\), allowing \(z=0\). Adjust \(A_0\) by \(z p_{61}\) with the sign dictated by pinch. The bottom stays \(x\), and the adjusted \(\zeta\) satisfies \(\zeta\sigma=0\). Thus \(A_0\eta_M\sigma_M=0\) on \(P_{69}\).

Put \(C=A_0\sigma_M:P_{68}\to S^3\). Graded commutation and \(\sigma\nu=0\) give \(C\eta_M=C\nu_M=0\). Its bottom \(x\sigma\) has nonzero symbol in \(U(68,8)\) by the primary product and the absence of incoming sources. Both dimensions of \(P_{68}\) start in filtration 8.

Take a Moore coextension \(w:S^{131}\to P_{68}\) of the order-two Kervaire class \(\theta_5\). By [the last step of the secondary test](geometry/x61.md#the-next-symbol) the bottom square in its cone is \(Sq^{64}\), giving \(A=Cw\) exact filtration 9 and symbol 1 in \(U(131,9)\). Precomposition by \(\eta,\nu\) commutes past \(w\) to the respective Moore actions, up to sign. These are stable identities with target \(P_{68}\) and domain dimension at most \(134=2\cdot68-2\), so Freudenthal gives the actual identities. Therefore \(A\eta=A\nu=0\).

## 2. Reaching degree 200

Let \(W=S^{131}\cup_\nu e^{135}\cup_\eta e^{133}\). The two null relations give an extension \(B:W\to S^3\) of \(A\). The [degree-65 proof](literature/nu65.md) supplies actual stable classes \(y\) detected by \(h_2h_5^2\) and \(\gamma\in F^5\pi_{67}^S\) with \(\nu y=\eta\gamma\). That proof permits a high correction to \(y\). The cofiber sequence gives a lift \(L:S^{200}\to W\) pinching to \((y,-\gamma)\), realized in spaces in the Freudenthal range.

The [joint product calculation](bockstein/detection.md) shows for **every** such \(B,L\) that \(BL\) has symbol
\[
                  (1,1)\quad\text{in }U(200,12)\cong\mathbb F_2^2.
\]
In brief, \(B\) has its unique leading symbol in filtration 9 and the lift has a unique symbol over the specified top class in filtration 3. The product matrix has columns \(3,0\) in the computed basis, with kernel the line over \(h_1^2h_6\). Thus the required symbol has mask 3. The matrix is checked using both the two-cell subcomplex and the three-cell complex. All possible incoming sources \(U(201,f)\), \(f\le10\), vanish. A representative arising from an actual map lifts through the tower, excluding an outgoing differential. Hence \(BL\in F^{12}X\setminus F^{13}X\).

## 3. Counting the generator

The [old split generator](../work/lower_ehp/seed.md) can be taken in \(F^{93}X\) by the [archived argument](inputs/independence.md). Even the elementary bound \(F^{24}\) suffices. In the seed construction each of the 23 Moore self-maps shifted by eight is zero on reduced mod-two homology by degree, as is the seed map \(P_{16}\to S^3\). Each raises filtration by at least one, by lifting successively past the mod-two GEM layers.

Moreover \(U(200,f)=0\) below 11 and the sole generator in filtration 11 has zero \(Sq^1\) coefficient into filtration 12. Thus \(2X\subset F^{13}X\) by the Moore connecting formula. In particular \(BL\) is indivisible. Its residue in \(X/2X\) lies outside the span of the old split generator, whose residue is nonzero. This gives
\[
 \dim_{\mathbb F_2}X/2X\ge2,\qquad \log_2|X|\ge2.
\]
Under the project's exponent-four description this gives \(a+b\ge2\) and \(a+2b\ge2\). At this point the order of \(BL\) is still open.

## 4. The extension to two split factors

First choose the right correction in the degree-65 argument using [the \(C\eta\) pinch](literature/extend_eta.md). This ensures **both** \(\nu y=\eta\gamma\) and \(\eta y=0\) in homotopy, retaining the same symbol of \(y\). Keep \(L\) over this pair.

Write \(T=\Sigma^{-131}W\) in spectra, so \(T\) has cells in dimensions \(0,2,4\). Choose \(B=C_+ f\) using the [compatible extension calculation](collective/extend.md). Here \(C_+\) extends \(C\) over \(P_{68}\wedge T\) and \(f\) is a space representative of \(w\wedge 1_T\). Freudenthal gives existence in dimension 135. Equality of the stable formulas for \(2f\) gives equality after one suspension, which suffices by adjunction into \(S^3\simeq\Omega BS^3\). The Moore identity \(2w=i\eta\theta_5\) and the factorization of \(\eta_T\) through the 4-cell give
\[
                       2BL=d\,vN\theta_5 y,
              \qquad N=H\widetilde\nu\in\pi_{31}^S .
\]
The extension \(H\) of \(\bar\kappa\) is over the cone of \(\sigma\), and \(\widetilde\nu\) is a coextension through that same cone. In particular the \(\gamma\)-coordinate in the double is absent. The proof does not require a vanishing theorem for \(N\) or for a square of a Kervaire class.

There are two steps between this formula and vanishing.

1. The [coupled attaching-map calculation](root/extend/threecells.md) compares \(vN\) with a degree-64 obstruction from the same bottom cell. The latter has zero symbol by stable pinch. The [three explicit sums of equations](root/extend/xor_rows.json) force the filtration-14 representative of \(vN\) to be zero too. Filtration 15 is empty. Thus \(vN\in F^{16}X_{73}\).
2. The [full degree-73 calculation](collective/extend19.md) gives \(F^{17}X_{73}=0\) and \(F^{16}X_{73}=\langle r\eta\rangle\) for an actual \(r\in F^{14}X_{72}\). In particular the high subgroup can vanish. The proof controls the fourth differential into filtration 19 by two independent sphere images and computes the hidden \(\eta\)-coefficient into filtration 16.

Now \(vN=\delta r\eta\) for some \(\delta\in\{0,1\}\). The maps \(\eta\theta_5\) and \(\theta_5\eta\) agree into \(S^{72}\) since \(135\le142\), and \(\eta y=0\) holds into \(S^{134}\) since \(200\le266\). Consequently
\[
                     2BL=d\delta\,r\theta_5\eta y=0 .
\]
This uses only stable-range identities on the indicated subcomposites, without stabilizing the entire map to \(S^3\).

Finally, the image of \(X[2]\to X/2X\) has dimension \(a\). On a cyclic factor of order two the map is an isomorphism, and on a cyclic factor of order four its image vanishes. Both \(BL\) and the known order-two class lie in \(X[2]\), and their images are independent by §3. Thus \(a\ge2\). The two classes generate a split \(C_2^2\), since linear functionals on \(X/2X\) dual to their images give a retraction. See the [replay instructions](REPLAY.md).
