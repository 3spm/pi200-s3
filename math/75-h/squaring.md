# Computing both exponents from the 5-, 7- and 9-spheres

All homotopy groups in this note are taken at 2. The calculation uses
unfiltered homotopy groups. It needs no Adams comparison on a finite tower.
Its inputs in degree 200 have **not** yet been evaluated. The list stays at
20 pairs under the project's standing hypotheses.

## Four ordinary maps

Write $K_i(d)=\pi_i(S^d)[2]$ and $Q_i(d)=\pi_i(S^d)/2$.
The notation $[2]$ means the subgroup killed by two. Use the following maps
of vector spaces, with the last two maps in the same target coordinates.

| Map | Source | Target | Operation |
|---|---|---|---|
| $e_5$ | $K_{200}(5)$ | $Q_{201}(5)$ | precompose with $\eta_{200}$ and reduce mod 2 |
| $f$ | $K_{199}(7)$ | $K_{201}(9)$ | double suspension |
| $g$ | $Q_{200}(7)$ | $Q_{202}(9)$ | double suspension |
| $e_9$ | $K_{201}(9)$ | $Q_{202}(9)$ | precompose with $\eta_{201}$ and reduce mod 2 |

Let $t=\dim\ker f$, $v=\operatorname{rank} g$,
$j=\dim(\operatorname{im}g\cap\operatorname{im}e_9)$.
Put $L=\log_2|\pi_{200}(S^3)_{(2)}|$. Then
$$
\boxed{\begin{aligned}
L &= \dim K_{200}(5)+\dim Q_{201}(5)-\dim K_{201}(9)+t-v,\\
b &= \operatorname{rank} e_5-j,\\
a &= L-2b.
\end{aligned}}
$$
In particular the parity of the first line depends only on involution and
mod-two dimensions and two suspension ranks. It divides the current list
into eleven even and nine odd cases. No computation of $\eta$ is required for this step.
The seven possible values $28,\ldots,34$ of $L$ retain respectively
$1,2,3,3,4,4,3$ pairs.

A one-sided test is
$$
 b\ge \operatorname{rank} e_5-\min(v,\operatorname{rank}e_9).
$$
A strict excess on the right proves the presence of an order-four summand.
Knowing only the two ranks in the minimum cannot in general determine $j$.

## Source of the cancellation

Use $P^{m+1}=S^m\cup_2 e^{m+1}$ and
$M_d(m)=[P^{m+1},S^d]$.
Let $W_s$ be the homotopy fibre of $E^2:S^{2s-1}\to\Omega^2 S^{2s+1}$.
Write $F_d$ for the homotopy fibre of **loop squaring** on
$\Omega^2 S^d$. Then $F_d\simeq\operatorname{Map}_*(P^3,S^d)$
and $\pi_{m-2}F_d=M_d(m)$.
[Amelotte, Lemma 2.2 and proof of Theorem 2.5](https://arxiv.org/pdf/1707.04185#page=3)
give a fibration
$$
 BW_s\xrightarrow{\tau_s}F_{4s+1}\xrightarrow{p_s}W_{2s}.
$$
For $s=1,2$ the **specified** inclusion $\tau_s$ admits a retraction.
This detail matters for the intersection of images below. Hence on
positive homotopy groups in the range used here, the inclusion splits
and the projection is surjective by exactness in the next lower degree.
The restriction of $p_s$ to the loops of the base of the squaring map
is the boundary for $W_{2s}\to S^{4s-1}\xrightarrow{E^2}\Omega^2S^{4s+1}$.
This follows by taking fibres of the square with top map
$\phi_s:\Omega^2S^{4s+1}\to S^{4s-1}$, bottom map the identity,
and vertical maps squaring and $E^2$ in Lemma 2.2.
In particular $E^2\phi_s\simeq 2$.

Now $BW_1\simeq\Omega^2 S^3\langle3\rangle$ in the notation of the
paper, and $\pi_i BW_s=\pi_{i-1}W_s$ in our range. Thus
$$
 \begin{aligned}
 M_5(200)&\cong \pi_{200}S^3\oplus\pi_{198}W_2,\\
 M_9(201)&\cong \pi_{198}W_2\oplus\pi_{199}W_4.
 \end{aligned}
$$
The **same group** $\pi_{198}W_2$ occurs in both rows. Cancelling gives
$$
 \pi_{200}S^3\oplus M_9(201)\cong M_5(200)\oplus\pi_{199}W_4. \tag{1}
$$
This is an identity of unfiltered groups. No choice of simultaneous
filtered splittings, or splitting for the 33-sphere, is implicit.

## Length

For a finite abelian 2-group $B$, write $\ell B=\log_2|B|$.
The cofiber exact sequence gives
$$
 0\to Q_{m+1}(d)\xrightarrow{q^*}M_d(m)
   \xrightarrow{i^*}K_m(d)\to0, \tag{2}
$$
where $q$ pinches to the top cell and $i$ includes the bottom cell.
The fibre definition of $W_4$ gives
$$
0\to\operatorname{coker}(\pi_{200}S^7\xrightarrow{E^2}\pi_{202}S^9)
 \to\pi_{199}W_4\to
 \ker(\pi_{199}S^7\xrightarrow{E^2}\pi_{201}S^9)\to0.
$$
The cokernel is killed by two by $E^2\phi_2=2$. For the kernel
$\phi_2 E^2:S^7\to S^7$ has degree two, by inspecting the bottom
homotopy group. Since $S^7$ is an H-space, postcomposition with its
degree-two map induces doubling on homotopy groups. Indeed squaring
under its multiplication has degree two and multiplication induces
addition on homotopy groups. Thus the kernel is killed by two as well.
Consequently
$$
 \ell\pi_{199}W_4=\dim Q_{202}(9)-v+t.
$$
Substitute this and (2) in (1). Both copies of $\dim Q_{202}(9)$ cancel.
This proves the first line.

## Doubles

In the range used here the mod-two Moore relation is
$2\operatorname{id}_{P^{m+1}}=i\eta_m q$. For a quick proof, the double
is zero on the bottom cell, so factors through $q$. By the stable
cofiber sequence the only possibilities are zero and $i\eta_m q$.
The zero case would split the smash of two Moore spectra as the wedge
of the Moore spectrum and its suspension. This contradicts the nonzero
$Sq^2$ of the bottom class in the smash, from $Sq^1\otimes Sq^1$.
Freudenthal applies to these mapping groups for $m\ge4$.

It follows from (2) that $2M_d(m)$ is exactly $q^*$ applied to
the image of right $\eta_m:K_m(d)\to Q_{m+1}(d)$. Every input has
an extension by exactness, and the double of an extension is independent
of that choice. On the other hand, $p_2 q^*$ on $Q_{202}(9)$ is the
boundary of the double suspension fibration, as above. Its kernel is
$\operatorname{im}g$. Therefore
$$
 q^*\big(\operatorname{im}e_9\cap\operatorname{im}g\big)
   =2M_9(201)\cap\ker p_{2*}=2\pi_{198}W_2,
$$
using the split inclusion to identify the last summand.
Subtracting its dimension from that of $2M_5(200)$ proves the second line.
All Moore groups in (2) have exponent at most four, so the first splitting
also gives this exponent bound for the group in question.

## Testing for an order-four summand by desuspension

The same argument for $p_1$ gives
$$
 b=\dim\left(\operatorname{im}e_5\cap
      \operatorname{im}(E^2:Q_{199}(3)\to Q_{201}(5))\right). \tag{3}
$$
This particular expression uses the image from the three-sphere.
There is a useful way to test membership without calculating it.
For $y\in K_{200}(5)$, the actual element $y\eta_{200}$ always
suspends once from $S^4$. To see this, the composite
$$
 F_5\xrightarrow{p_1}W_2\xrightarrow{\Omega\tau_2}\Omega F_9
$$
takes doubles to doubles. On $q^*(z)$ its restriction to the bottom
cell is, up to sign, the second James–Hopf invariant $H_4 z$.
Indeed $p_1 q^*$ is the boundary for double suspension. It is induced
by $\Omega\nu_2$ in Gray's fibration, and the restriction of $\tau_2$
to the bottom evaluation is $j_2$. Now $j_2\nu_2\simeq\Omega H_4$ by
[Amelotte, Lemma 2.3 and the preceding diagram](https://arxiv.org/pdf/1707.04185#page=3).
Every double restricts to zero on the bottom cell by (2).
Thus $H_4(y\eta_{200})=0$, and 2-local EHP gives the claimed suspension.

Choose $z\in\pi_{200}S^4$ with $Ez=y\eta_{200}$.
Then the remaining obstruction is exactly
$$
 H_3 z\quad\text{in}\quad
 \pi_{200}S^7/H_3 P(\pi_{202}S^9).
$$
Here $P$ maps to $\pi_{200}S^4$. Changing $z$ adds an element of
$\operatorname{im}P$. The obstruction vanishes precisely when one
choice of $z$ lies in $\ker H_3=\operatorname{im}E$ by the next EHP
sequence. Changing the input representative of $e_5 y$ by a double
has no effect, since $2\pi_{201}S^5\subseteq\operatorname{im}E^2$.
In particular an involution $y$ with $y\eta_{200}$ indivisible by two
and zero obstruction already certifies $b>0$. It need not come with
a preimage under the Hopf map from $S^3$.

## A single double suspension for parity

Write $M_d^{(r)}(m)=[S^m\cup_r e^{m+1},S^d]$, so $M_d^{(2)}(m)=M_d(m)$.
Let $A=\pi_{199}S^7$, $B=\pi_{201}S^9$ and put
$$
 T_r=\operatorname{rank}_{\mathbb F_2}
 \left(M_7^{(r)}(199)/2\xrightarrow{E^2}M_9^{(r)}(201)/2\right).
$$
For $r=2,4$ there is a common formula
$$
 \boxed{\ell G[r]=\ell(M_5(200)[r])+\ell A[r]-\ell B[r]-T_r.} \tag{4}
$$
Here $G=\pi_{200}S^3$ at two. The left side is $a+b$ at $r=2$ and
$a+2b$ at $r=4$. In particular for
$s(D)=\dim\operatorname{im}(D[2]\to D/2)$, the number of split
order-two factors in a finite abelian 2-group,
$$
 \boxed{a+2b\equiv \dim K_{200}(5)+\dim Q_{201}(5)
        +s(A)+s(B)+T_4\pmod 2.}
$$
This trades two ordinary suspension ranks for one mod-four calculation.
Whether this is computationally advantageous depends on the available data.

### Proof of (4)

Let $W=\pi_{199}W_4$. Write $D=\pi_{200}S^7$, $D'=\pi_{202}S^9$,
and let $C$ be the cokernel of $E^2:D\to D'$. It is killed by two.
Denote by $f_r$ double suspension on the Moore mapping groups in
$T_r$ before reducing modulo two. Let $d_r:D/r\to D'/r$
be induced by double suspension. Both cokernels are killed by two.
For $f_r$, apply $\phi_2$ to the double adjoint of any map out of
the Moore space and use $E^2\phi_2\simeq 2$.
Also $\operatorname{coker}d_r=C$.

Restriction to the bottom cell maps $\ker f_r$ onto the image
of $W[r]\to A[r]$. Indeed the kernel is the image of maps into
the fibre $W_4$ by the defining fibration, and a sphere map into
that fibre extends over the Moore space exactly when killed by $r$.
On maps with bottom cell zero the kernel is $\ker d_r$, by (2)
with coefficient $r$. The kernel of $W[r]\to A[r]$ is all of $C$.
Thus
$$
 \begin{aligned}
 \ell W[r]
 &=\ell C+\ell\ker f_r-\ell\ker d_r\\
 &=\ell A[r]-\ell B[r]+\ell\operatorname{coker} f_r\\
 &=\ell A[r]-\ell B[r]+\dim(M_9^{(r)}(201)/2)-T_r .
 \end{aligned}
$$
Finally
$$
 \dim(M_9^{(r)}(201)/2)=\ell(M_9(201)[r]).
$$
For $r=2$ this is the equality of kernel and cokernel lengths for
doubling. For $r=4$ count involutions in $M_9^{(4)}(201)$.
Every element of $B[2]$ extends over the mod-two Moore space.
Precompose with the reduction from the mod-four Moore space, which
has degree one on the bottom cell and two on the top. This gives
an extension killed by two, since the double of the original
extension factors through the pinch with coefficient an $\eta$-product.
The kernel on these involutions is $(D'/4)[2]$, of dimension
$\dim Q_{202}(9)$. The count is therefore $\ell M_9(201)$ as required.
Restrict (1) to subgroups killed by $r$ and cancel to obtain (4).
For parity, each cyclic summand of order at least four contributes
two to $\ell A[4]$ or $\ell B[4]$, and a split involution contributes one.


## Checks in smaller dimensions

The third splitting in [Amelotte, Theorem 2.5](https://arxiv.org/pdf/1707.04185#page=4)
works after one loop. In degree $n$ the third row is
$M_{17}(n+2)\cong\pi_{n-1}W_4\oplus\pi_n W_8$.
Consequently
$$
 \ell\pi_n S^3=\ell M_5(n)-\ell M_9(n+1)+\ell M_{17}(n+2)-\ell\pi_n W_8.
$$
For $4\le n\le35$, Lemma 2.2 with $s=8$ gives
$\pi_n W_8\cong M_{33}(n+3)$. Indeed $W_{16}$ has no homotopy
in degrees $n+1,n+2$ by Freudenthal, or by applying Lemma 2.2
successively to $s=16,32$ and using connectivity. In degree 200
this replacement is **not** justified.

Run `python3 -B math/75-h/squaring.py`. It compares the last formula
to 32 small values and tests the intersection computation on all pairs
of two-column binary matrices with three rows. The numerical fixtures
are lengths and ranks derived from the Atlas of Spheres tables for
[$S^3$](https://spheres.konradvoelkel.com/classical-unstable/s/3/),
[$S^5$](https://spheres.konradvoelkel.com/classical-unstable/s/5/),
[$S^9$](https://spheres.konradvoelkel.com/classical-unstable/s/9/),
[$S^{17}$](https://spheres.konradvoelkel.com/classical-unstable/s/17/)
and [$S^{33}$](https://spheres.konradvoelkel.com/classical-unstable/s/33/).
Some rows are reported as deductions by the compilers. This comparison
checks indexing only. None of these entries is a premise for degree 200.
