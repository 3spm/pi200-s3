# A filtered James–Hopf inequality for the number of order-four factors

Run `python3 -B theory_agent/rank_bound.py` from the parent folder. The calculation is uniform over the admitted primary, secondary and third-differential parameters. It needs no new arbitrary higher-page values. The applicable ceiling depends on the separately proved rows in the length ledger.

Let \(X=\pi_{200}S^3_{(2)}\), \(Y=\pi_{199}S^3_{(2)}\), \(L=a+2b\), \(G=a+b\). Assume the inherited filtered tower, convergence, chart, support, stable-track and exponent hypotheses. In addition assume the filtered realization of \(R=\lambda_1 H_3\) and compatible signed mixed secondary equations as used in the joint system. Here \(H_3\) is the operation on the sphere of dimension three, stripping the first \(\lambda_2\). Its geometric map is the second James–Hopf invariant. See [the filtered comparison argument](../../work/exponent/comparison.md) and [Baer, Proposition 2.1](https://arxiv.org/pdf/2609.23984#page=3). For clarity, the extra assumption identifies the actual two-layer comparison with a solution of the signed mixed equations, including normalization and splitting. Primary naturality alone would not imply the hidden ranks below.

## Why \(R\) tests generators

The geometric operator is
\[
 R_*:\pi_n S^3 \xrightarrow{H_2} \pi_n S^5
                 \xrightarrow{\bar\eta_*}\pi_{n-1} S^3 ,
 \qquad \bar\eta:\Omega S^5\longrightarrow S^3
\]
where the last map is adjoint via \(S^5\to BS^3\) to \(\eta_3\). This map kills all doubles. Indeed the degree minus one suspension on \(S^3=\Sigma S^2\) is homotopic to inversion on the group of unit quaternions, so it acts by negation on all its homotopy groups. By naturality of the James construction the second James–Hopf map carries this action to the suspension of the smash of two degree minus one maps on \(S^2\), of degree plus one. Thus \(H_2(-x)=H_2(x)\). The James–Hopf map on loop spaces induces a homomorphism in these degrees, giving \(H_2(2x)=0\). This requires no identity of \(R_*\) with a chosen section used in an exponent theorem.

For each filtration \(s\) let \(Z_s\subset U(200,s)\) be all raw final cycles and \(C_s\subset Z_s\) the inverse image of \(\operatorname{gr}^s(2X)\). Thus
\[
 G=\sum_s\dim(Z_s/C_s).
\]
Write \(B_t\subset U(199,t)\) for the final incoming boundaries. On primary symbols \(C_s\) maps to \(B_s\) by \(R_s\). On \(K_s=\ker R_s\), write \(R'_s\) for the hidden comparison with shift one. For \(z\in C_s\cap K_s\) the hidden comparison satisfies
\[
 R'_s z\ \in\ R_{s+1}U(200,s+1)+B_{s+1}.
\]
Indeed lift an actual double with symbol \(z\) through two consecutive layers. The first symbol of its image vanishes. The second is the secondary comparison on \(z\), plus primary comparison on the arbitrary next lift. Its image represents zero in \(Y\). In the signed mixed model for a single source unit with literal zero primary column the scalar in that second symbol is the \(H\) entry in the mixed track. The mod-four carry of a single zero column is zero. For sums of such columns the quotient values add by the group law on lifts. The proof below uses only these cases.

## Counting each lost dimension

Take a set of primary tests on \(R_s Z_s\bmod B_s\), together with hidden tests on \(Z_s\cap K_s\) annihilating \(R_{s+1}U(200,s+1)\). The sum of their ranks after dividing by the applicable boundaries is a lower bound on \(\dim(Z_s/C_s)\). This follows by first using the primary map and then restricting its kernel to \(Z_s\cap K_s\). In particular a hidden test gains an independent dimension even when the primary kernel is enlarged after quotienting.

The same lower bound can be computed first on larger allowed cycle spaces, using only the boundaries already charged. Each additional outgoing dimension from \(U(200,s)\) then costs **at most two** in the total estimate for \(G\).

* At its source, restricting \(Z_s\) by one dimension reduces the primary rank or the dimension of \(Z_s\cap K_s\), by a total of at most one.
* At its target, a boundary in \(U(199,t)\) can reduce a primary or a hidden rank by a total of at most one. The primary image is contained in \(R_t U(200,t)\). A boundary which reduces that rank therefore vanishes already in the hidden quotient. A boundary outside the enlarged primary ambiguity cannot reduce the primary rank.

Additional incoming arrows into \(U(200,s)\) need no further charge in these tests. Their symbols belong to \(C_s\) and the two displayed constraints apply to them too. The bound also applies to a direct prefix count in place of the source test there, provided each prefix loss reduces its estimate by at most one. Thus if \(L_0\) is the sum of the upper allowances and \(G_0\) the sum of the generator tests at those allowances, then
\[
       G\ \ge\ G_0-2(L_0-L),\qquad
       b\ \le\ \min\!\left(\left\lfloor\frac{L-1}{2}\right\rfloor,\ 2L_0-G_0-L\right).
\]
The first expression uses the known split summand. All missing outgoing dimensions are included in the length deficit. In particular one cannot simply transfer a large rank from \(E_2\) directly to the abutment.


## Application to the 200-stem

Use the existing ledger after the shifted comparison reduction, outgoing 31, incoming 17 and the linked [outgoing 24 and incoming 27](../nonlinear_agent/loss24.md) reductions. Let \(c=1\) or \(2\) count the certified incoming third rank in filtration 23. With no further paired losses yet charged this gives \(L_0=73-c\).

* Filtrations 12–15 have length allowance \(2+6+6+8=22\). In \(X/F^{16}X\) the double of \(F^{13}X\) has dimension at most one. The primary map at 13 vanishes, and both the primary map at 14 and the hidden map from 13 have image in the line 256 at 15. This includes every term of the hidden map with an unfixed coefficient. The quotient by \(F^{13}X\) has dimension at most two. Consequently the prefix contributes at least \(22-3=19\) generators before deducting any extra prefix loss.
* The known split \(C_2\) at high filtration contributes one more, since its nonzero class is outside \(2X\). It contributes in its own filtration even if a lower-filtration representative is changed by a multiple of it.
* The primary tests below give 17. A further three from hidden \(R\) give \(G_0=19+1+17+3=40\).

The primary ranks on the \(d_2\) kernel are taken modulo the indicated paid boundaries in the 199-stem. The last column deducts the necessary source losses.

| Filtration | Paid boundary masks | Primary rank | Retained |
|---|---|---:|---:|
|17|8|2|2|
|19|none|2|2|
|20|1|1|1|
|21|none|3|3|
|22|none|2|2|
|24|4|1|1|
|25|none|1|1|
|26|16|2|2|
|29|8|2|1|
|30|16|2|1|
|33|8, 2|2|1|

The paid third differentials at 24 and 25 are nonzero on masks 1 and 2 respectively. Both have raw \(R=0\), so taking their kernels preserves the primary rank. At 29, 30, 33 we allow a full rank loss each. The known 30 differential contributes boundary 2 at 33 modulo 8. The additional outgoing losses at 27 occur by page four by [the original calculation](../../work/differentials/n27.md). All third differentials from 27 vanish by the eight projected identities listed below, so these two losses land at 31, outside the tests. The other paid outgoing arrows from 24, 25, 29 and 31 occur on page three. Their targets are 27, 28, 32 and 34 respectively. No other paid later outgoing arrows enter the tested rows.

The third differential on \(U(200,27)\) involves just four free coefficients after the ordinary chart conventions. Reading zero-based rows of the common XOR files gives \(p_{185}=0\) from fiber_left[28] and \(p_{2375}=0\) from hidden_right[636]. The sum of fiber_left[29] with hidden_right[530,567] gives \(p_{934}=0\). Add hidden_right[370,641] and r_join[629] to this last sum for \(p_{2376}=0\). The eight input equations are checked directly.

The hidden tests are as follows. All coordinate numbers denote bit masks.

| Source filtration | Mask | Target filtration | Test | Value |
|---|---:|---:|---:|---:|
|17|4|18|32|1|
|24|1|25|4|0|
|24|4|25|4|1|
|26|2|27|4|1|

Each test kills the full next primary image and the incoming second boundaries. The test at 27 also kills all third boundaries from 24 by the chart, where the bit-4 column is identically zero. At 24 the rank-one paid outgoing restriction leaves a combination \(4+t\cdot1\), so that the hidden test survives the paid restriction. The proofs use respectively 31, 2, 1 and 1 raw mixed rows in the width-six computation. Run `python3 -B theory_agent/hidden_certificate.py make 6` to regenerate these subsets, or omit the arguments for the short replay.

## Optional additional length losses

The script treats \(i,j\in\{0,1\}\) as separate ledger inputs. Set \(i=1\) only if the outgoing 21 loss on mask 1 detected by \(p_{2343}=1\) and an additional incoming 24 loss have both been proved. Set \(j=1\) only if an outgoing 23 and additional incoming 26 loss have both been proved. The theorem does not assert those inputs. The source of the outgoing 21 loss lies in the raw kernel of \(R_{21}\), so taking its kernel preserves the primary rank. There is no test at 23. Allow each outgoing arrow to consume one rank at its target, 24 or 26. The incoming arrows need no additional generator deduction. Thus
\[
 L_0=73-c-2i-2j,\qquad G_0=40-i-j .
\]
This gives \(b\le34\) at \(c=1,i=j=0\), \(b\le33\) at \(c=2,i=j=0\), and \(b\le31\) at \(c=2,i=j=1\). The full family is in `rank_bound.json`. A length improvement of unknown location can only use the original inequality with the original \(L_0,G_0\) unless the new test costs are established.

