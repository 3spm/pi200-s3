# A saturation criterion for filtered doubling constraints

## Statement

Let \(H=\bigoplus_fH_f\) be a finite graded vector space over \(\mathbb F_2\). Suppose the finite constraints under study prescribe the leading effects of multiplication by two and admit a homogeneous basis consisting of

\[
x_1,y_1,\ldots,x_r,y_r,z_1,\ldots,z_t,
\]

where \(|y_i|>|x_i|\). Assume every prescribed nonzero leading doubling effect is \(x_i\mapsto y_i\), and the prescribed effects on every \(y_i,z_j\) vanish. All quotient and ambiguity conditions must be checked in the same underlying spaces; separate changes of basis for different operations do not suffice.

Then the finite leading constraints admit a filtered abelian group model

\[
G\cong C_4^r\oplus C_2^t,
\]

whose associated graded is \(H\). Consequently these constraints alone cannot imply a length ceiling below \(2r+t\) or a generator ceiling below \(r+t\).

## Proof

Take an order-four generator \(e_i\) for each pair and identify the associated-graded symbols of \(e_i\) and \(2e_i\) with \(x_i,y_i\). Filter its cyclic factor by

\[
F^s\langle e_i\rangle=
\begin{cases}
\langle e_i\rangle,&s\le |x_i|,\\
\langle2e_i\rangle,&|x_i|<s\le |y_i|,\\
0,&s>|y_i|.
\end{cases}
\]

For each \(z_j\), take an order-two factor with its single filtration jump at \(|z_j|\). The direct sum filtration has exactly the required graded basis. Multiplication by two gives the specified links and vanishes on all other displayed basis elements. The construction is additive and incorporates the carries of the cyclic order-four factors automatically. Its group order is \(2^{2r+t}\) and its number of generators is \(r+t\). ∎

This is an elementary realization of a finite filtered group presentation, not a topological realization theorem. It does not construct a spectrum, a tower, or unknown higher differential and higher operation data. The obstruction to improving a bound is only for deductions using the constraints actually matched by the construction.

## A tensor consequence

Suppose in the same basis the operation matrices \(A_1,\ldots,A_m\) have support only on the distinct links \((x_i,y_i)\), with coefficients \(a_{ji}\). For arbitrary square matrices \(S_j\) of size \(d\), the tensor combination is a direct sum, up to zero rows and columns, of the blocks

\[
\sum_{j=1}^m a_{ji}S_j.
\]

Hence

\[
\operatorname{rank}\left(\sum_jA_j\otimes S_j\right)
=\sum_{i=1}^r\operatorname{rank}\left(\sum_j a_{ji}S_j\right)
\le rd.
\]

Thus a rank certificate based on these maps cannot force more than the \(r\) doubled dimensions already present in the model. This statement depends on a single simultaneous basis and common source and target subspaces. It is not a statement that arbitrary collections of matrices, or arbitrary primary and secondary operations, lack a tensor advantage.

## Application to the S³ data

The bounded low-band calculation constructs common representative spaces \(B_f\subseteq C_f\subseteq Z_f\), checks their equality with the relevant retained differential kernels and boundary data, and writes a simultaneous homogeneous basis. The original input window omitted the incoming \(d_3\) source \(U(201,9)\); a separate exact primary [coverage supplement](coverage_update.md) now proves that source zero. The audited matrices and their formal assignment are unchanged. No identification with the actual sphere's fourth-page dimension is asserted. The selected quotient has dimension 66, four independent doubled directions, and 58 other elementary directions. The four links have filtration pairs \((12,14),(17,19),(22,23),(24,26)\).

The maps are the actual primary \(h_0\) matrix and the certified first hidden doubling matrix, evaluated at one shared permitted secondary assignment. For the hidden operation only its legitimate raw-kernel assertion is required. In this assignment a full linear extension happens to preserve the selected cycles and boundaries, so the explicit group also matches that stronger finite prescription. The construction never assumes higher-page commutation for the unrelated auxiliary operator denoted \(R\) elsewhere in the project.

Here \(r=4,t=58\), so the criterion gives a formal model attaining length 66 and generator count 62. These are the existing low-band allowances. A further upper-bound improvement requires a new valid condition excluding this common model, for example additional higher connecting information or a constraint on the remaining secondary parameters. Recombining the already matched leading maps cannot supply that improvement.
