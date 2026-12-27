# What the comparison proves for the three-sphere

**27 December update.** The [tail proof](../51-tail/) gives $c_{41}=0$ under the comparison and signed hypotheses. Thus $B=Q_{41}$, and (14) specializes to $a=1+q_1-q_2$ and $b=q_2$ at $n=41$. The earlier audit follows.

**Original decision.** No pair is removed by the new comparison. The inherited outer set has 787 pairs. The stable argument has two obstructions here. A separate exact-couple identity does transfer, and reduces the unknowns to a projected group and a precisely specified correction. No value of that projected group is assumed below.

## 1. What is being computed

In this document write

$$
A=\pi_{200}(S^3)_{(2)}\cong C_2^a\oplus C_4^b,\qquad
 g=a+b,\qquad L=a+2b.
$$

This form uses the inherited exponent-four premise. Thus $b=\dim 2A$, $g=\dim A[2]$ and $L=\log_2|A|$. The separately archived $c=5$ concerns the prime three. The letter $c$ in the stable theorem is a connectivity parameter and unrelated to that multiplicity.

The project uses the **unstable** principal Adams tower of a space, with $U(n,s)$ indexed by absolute source dimension $n$ and filtration $s$. Its analysis also uses certain comparisons with stable right factors and stable layers. The stable theorem for $X=\Sigma^\infty S^3$, $m=200,c=3$, concerns $\pi^S_{197}$. There is no identification of that abutment or its exact couple with the one used for $A$. The Freudenthal stable range for the three-sphere ends far below degree 200. A stable right factor in a composition does not supply a stable model of the target tower.

For the suspended sphere the explicit bound in (9) has $d=197,\ q_2(99)=195,\ q_2(100)=199$, hence $\ell=99,\ N=100$. The order-four test (1) at that delay would start at $r=101$. Even those stable numbers cannot be transferred to the unstable target by a change of indices. Theorem 2 on a genuine stable layer computes a subgroup of that layer. The image of the attaching maps from earlier stages is additional data. For instance the five involutions in the aggregate fiber give $g\ge6-w$, where $w$ is still unknown. See [the aggregate fiber proof](../prime2-dec20/late/beta/beta.md). Neither filtration lengths on a layer nor a bound on that layer's exponent evaluates $w$.

## 2. A local obstruction independent of the uniform vanishing line

There is a stronger reason to reject a proposed shortcut. Use the notation of [Theorem 1](01-theorem.md) for any proposed exact-couple comparison in degree 200. We only need the elementary layers, $i_j\eta_{j+1}=2\eta_j$, $\eta_0=1$, nested kernels, and the upper inclusion in (7). These are explicit hypotheses on the proposed comparison, not assumptions added to the project.

In degree 201 there is no class at filtration zero. In the unstable lambda algebra $\Lambda(3)$ the only length-zero word is the empty word of absolute degree 3. Equivalently the filtration-zero homomorphism from the sphere module can only occur in its generator degree. This argument does not infer vanishing from an absent row in a cropped file. The inherited [lower-bound argument](../02-prime2-dec20-summary.md) also uses vanishing of $U(201,s)$ through filtration 10, documented in [the lower-bound proof](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/lower_20261215/LOWER.md).

The exact-couple surjection $U(201,0)\twoheadrightarrow K_{0,1}$ gives $K_{0,1}=0$. Since $4A=0$,

$$
i_0\eta_1(2x)=4x=0,\qquad \eta_1(2x)=i_1\eta_2(x).
$$

Thus $\eta_1(2A)=0$, and nesting gives $\eta_j(2A)=0$ for all $j\ge1$. The middle term of (7) at $u=1$ is **zero for every possible $b$**. All higher thresholds are zero too. It follows that an admissible comparison of this form forces $K_{s,\ell+1}=0$. It cannot convert these groups into a positive count of doubles.

The inherited nine-cell argument proves rank at least three for

$$
d_3: U(201,23)\rightsquigarrow U(200,26)
$$

on page three. In the ordinary coordinates the three directions can be taken as $1,4,8+4j$ for a bit $j$, independent for either choice. The raw partial chart has a free coefficient. The rank proof uses the additional comparison, as checked by the [targeted replay](../../data/structural/targeted-replay.log). The rank from filtration 26 to 29 has a different source. The two ranks cannot simply be added. The fourth differential from $U(200,24)$ lands in degree **199**.

At source 23 we have $\dim K_{23,2}/K_{23,3}\ge3$. A proposed delay-one comparison would force $K_{23,2}=0$. This refutes that proposed comparison in these degrees under the inherited chart assumptions. It does **not** prove $b\ge3$. Such a numerical cut would wrongly discard 162 rows. The argument uses no estimate of the other differential ranks or their statistical distribution.

## 3. A second obstruction from the filtration of a split class

Any full image estimate (6) at $j=0,u=1$ implies

$$
F^{\ell+1}A\subseteq 2A.                  \tag{12}
$$

If $z\in F^f A$ generates a split $C_2$, its projection to that summand is nonzero and kills $2A$. Thus (12) requires $\ell\ge f$.

The inherited construction gives such a $z$ at filtration at least 93. The archived proofs of the [seed](evidence/seed.md), [stable self-map lift](evidence/filtration.md), and [unstable filtration](evidence/independence.md) are included separately. There are 23 degree-eight maps from bottom dimension 200 down to 16. In the four-step realization of each map, the largest source skeleton has dimension at most $b_0+12\le2b_0-2$ for each bottom $b_0=16,24,\ldots,192$. One extra skeleton at each step ensures that the top homology is tested in the full target. Each of the four factors is mod-two homology-null, and the seed contributes one more such map. This gives $23\cdot4+1=93$. The [low Moore rows](../../data/structural/moore.log) and this range arithmetic were rechecked. The geometric self-map choice, splitting detector and compatibility with the unstable filtration remain inherited premises. Even using just one homology-null step per map and the seed gives 24, which already excludes a delay of one.

Consequently the full comparison, if it existed for this tower, would require $\ell\ge93$ on the stronger premises. Its first possible order-four test would start at $r\ge95$. Every differential from source 12 or later into the modeled target range through 37 has length at most 25. The local obstruction of §2 is independent of this 93 estimate.

## 4. The part that transfers exactly

An identity with no stable factorization survives. Let $Y\to P_{<n}$ be a convergent principal tower with $P_{<0}=*$, retaining layers $0,\ldots,n-1$. Write $V_n=\mathrm{fib}(Y\to P_{<n})$, $V_0=Y$, and $\mathcal F^n A=\mathrm{im}(\pi_m V_n\to A)$ for $A=\pi_mY$. Work in abelian degrees with finite 2-groups in the relevant stems. Assume elementary layers, and assume the images of $\pi_{m-1} V_n$ in each fixed earlier stage eventually vanish. This follows for a convergent tower with these finite groups. Indeed the fibers have contractible homotopy limit, so their inverse limit of homotopy groups vanishes by the Milnor sequence. In a finite inverse system the images stabilize at the image of the inverse limit. Equivalently one can use the indicated vanishing of images as a direct hypothesis.

For $n>j\ge1$ define

$$
B=A/\mathcal F^j A,\qquad
 Q_n=\mathrm{im}\big(\pi_m P_{<n}\longrightarrow\pi_m P_{<j}\big).
$$

Regard $B$ as the image of actual classes in the same group. Thus $B\subseteq Q_n$. Put $\lambda(M)=\log_2|M|$ and $c_n=\lambda(Q_n/B)$.

**Theorem 3 (finite-stage correction).** For the tower just specified,

$$
\boxed{ c_n=\sum_{s=0}^{j-1}\ \sum_{r\ge n-s}
       \mathrm{rank}(d_r:E_r^{s,s+m}\to E_r^{s+r,s+r+m-1}).} \tag{13}
$$

All sources in this identity are in stem $m$, and all targets in stem $m-1$. The rank loss in going from $Q_n$ to $Q_{n+1}$ is the sum for the single target filtration $n$. Moreover $2Q_n\subseteq Q_{n+1}$, and eventually $Q_n=B$.

**Proof.** Put $A'_i=\pi_{m-1}V_i$ and $W_i=\mathrm{im}(A'_n\to A'_i)$ for $0\le i\le j$. By naturality of the boundary maps from the two stages,

$$
Q_n/B\ \cong\ \ker(W_j\to W_0).
$$

For surjectivity, lift an element in that kernel to $A'_n$. Its image in $A'_0$ is zero, so it comes from $\pi_m P_{<n}$. The kernel of the boundary at stage $j$ is exactly the image of $A$. Each $W_{s+1}\to W_s$ is onto with elementary kernel $K_{s,n-s-1}$ in stem $m-1$. Summing their dimensions and applying the exact-couple calculation (5) gives (13). As $n>j$, every $n-s-1\ge1$, so no first-page terms are omitted. The one-column assertion follows by subtraction. The obstruction to lifting from $P_{<n}$ to $P_{<n+1}$ is elementary, so doubling any element kills it. Projecting gives the claimed containment. Eventual equality follows from the vanishing of images at the fixed stage $j$. This proof requires no $D$-module, no self-map lifts $\eta_j$, and no stable vanishing line.

### Specialization to degree 200

Take $Y$ to be the project target at 2, $m=200,\ j=38$. The inherited [cut at 37](evidence/cut37.md) and [filtration-38 argument](evidence/tail-d4.md) give $\mathcal F^{38}A=C_2$ generated by the split class. The last paragraph of the latter argument is used here, independently of the proposed value of a fourth differential earlier in that note. This is also the separate summand in the numerical ledger. Hence

$$
B\cong C_2^{a-1}\oplus C_4^b,\qquad b=\dim 2B.
$$

In the project's inclusive convention $P_{<38}$ is stage 37. $B$ is an **image**, and may be smaller than its ambient stage.

For $n\ge39$ let $q_1=\dim Q_n[2]$, $q_2=\dim(2Q_n)[2]$, $z_n=\lambda(4Q_n)$. These definitions allow the finite-stage group to have exponent greater than four. Define

$$
\delta_0=\lambda(Q_n[2]/B[2]),\qquad
 \delta_1=\lambda\big(Q_n[4]/(B+Q_n[2])\big).
$$

Since doubling maps $Q_n[4]$ onto $(2Q_n)[2]$ with kernel $Q_n[2]$, the second quotient has length $q_2-b$. Filtering by 2-torsion and 4-torsion gives the exact identities

$$
\begin{aligned}
 c_n &=z_n+\delta_0+\delta_1,\\
 a+b&=1+q_1-\delta_0,\qquad b=q_2-\delta_1,\\
 a+2b&=1+\lambda(Q_n)-c_n .
 \end{aligned}                                                     \tag{14}
$$

For example, if only a certified upper bound $C$ on $c_n$ is available, then

$$
\boxed{\ \max(0,q_2+z_n-C)\le b\le q_2,\qquad
 1+\lambda(Q_n)-C\le a+2b\le 1+q_1+q_2 .\ }                       \tag{15}
$$

Also $a+b\le1+q_1$. When $c_n=z_n$, both deficits are zero and $b=q_2,\ a=1+q_1-q_2$. When the exact $c_n$ is known, the displayed length and the independent bound $a\ge3$ usually give further restrictions.

Equation (13) uses only differentials **out of degree 200**, with source at most 37 and target at least $n$. No late incoming differential from degree 201 is to be charged again. For $n=39$ the first possible length from filtration 37 is two. For $n=40$ it is three. There is no assumption that a single empty target column terminates the tower. A stage with $c_n=0$ or a geometric proof of an upper bound for all later losses is needed for that conclusion.

The returned Moore first-Bockstein homology dimension 26 on $E_3$ is not $q_2$, the rank of doubling on $B$, or $c_n$. None of the available certificates identifies it with these quantities. Equation (14) makes clear what else would have to be measured. The [tail proof](../51-tail/) supplies the correction at 41. An invariant-factor presentation of the finite image is still needed.

## 5. An algebraic test of how much information the comparison contains

The [finite examples](../../data/structural/formal-examples.csv) check the limitations of the rank test. For each candidate pair take three split $C_2$ summands in grades 12, 13 and 93. Split the remaining $L-3$ graded dimensions into $h=\lfloor(L-3)/2\rfloor$ in grade 15 and $t=L-3-h$ in grade 19. Join $b$ of the early generators to $b$ of the late generators by multiplication by two. The remaining $h-b,t-b$ are split. Both are nonnegative by $a\ge3$. Give the group the filtration whose cyclic coordinates have those grades. The graded dimensions for any fixed $L$ are identical, and primary doubling raises filtration by at least two.

For an abstract exact couple let $A_j$ be that filtered subgroup in grade $j$, together with three copies of $\mathbb F_2$ present at stages 24 through 26 and one at 27 through 29. Use inclusion on the filtered group, and identity where the interval is present on both sides, zero elsewhere. Use $\ker i_s$ in stem 201 and $\mathrm{coker} i_s$ in stem 200 as the layer terms, with their natural inclusion and quotient. Put the tower group in stem 200, zero in other stems. This is an exact couple by the kernel and cokernel sequences. An interval present from $s+1$ to $s+r$ inclusive gives a rank-one $d_r$ from filtration $s$, directly from $K_{s,u}$. Thus the specified two differential ranks are 3 and 1, whatever the value of $b$. The maps $\eta_j=2^j$ into the filtered component have nested kernels. The full estimate (6) with $\ell=93$ holds because all source stages at least 94 vanish and $4A=0$.

These are algebraic examples for the comparison and the specified differential ranks. They are **not** proposed realizations of the full unstable chart. They do not enforce its individual grade capacities, operations or naturality equations. Their role is to show explicitly why the structural test alone has zero separating power on these pairs. The inherited outer region is retained without a sufficiency claim.

## 6. Two explicit finite-stage losses on the supplied chart

**Update.** The [signed calculations](../51-tail/) now give the two displayed losses and $c_{41}=0$, hence $c_{39}=5$ and $c_{40}=2$. The following calculation records the original chart argument.

**Conditional calculation.** Under the six displayed chart rows and their stated cycle and boundary interpretations, (13) gives

$$
\log_2 |Q_{39}/Q_{40}|=3,\qquad
 \log_2 |Q_{40}/Q_{41}|=2,\qquad c_{39}=5+c_{41}.
$$

Here $Q_{39}$ projects the stage through filtration 38 to the one through 37. This indexing is essential. In particular $Q_{41}$ has index 32 in $Q_{39}$. This is an order calculation. It need not count five independent permanent generators or determine the extension type of the quotient.

For $j=38$ count only incoming arrows from source filtrations strictly below 38. All masks below are decimal vectors over $\mathbb F_2$. The [verifier](../../data/structural/scripts/crossings.py) checks the linear algebra including the quotient spaces, allowing every combination of the indicated fourth-page parameters.

* At $U(199,39)$ the second image from 37 is $\langle108,32\rangle$ of rank two. The second kernel has basis $12,32,64,128$, so $E_3$ has dimension two. Its outgoing third differential carries 128 to 2, independent of the earlier boundaries $\langle1,22,4\rangle$, and vanishes on the other listed cycles. The incoming third differential from 36 vanishes. The fourth differential from 35 on 32 has value $64+76u+32v$, nonzero modulo $\langle108,32\rangle$ for either bit $u,v$ since $76=108\mathbin{\mathrm{XOR}}32$. It takes the last dimension. This gives $2+1=3$ incoming losses from below the cut.
* At $U(199,40)$ the second image $\langle2,48,16\rangle$ of rank three is from 38. It is already outside the cut. The kernel of the outgoing second differential has dimension five. Thus $E_3$ has dimension two. The third input 10 at 37 hits 64 modulo that image. The fourth input 64 at 36 hits $128+\langle2,16,32,64\rangle$, nonzero modulo all earlier boundaries. Both remaining dimensions are accounted for. The crossing count is $1+1=2$.
* The two fourth-page source classes miss their earlier boundaries. Their outputs have four and sixteen possibilities respectively. The 64 combinations give identical ranks. No incoming arrow on a later page can hit either exhausted target.

The six rows match the saved pre-update and post-update exports and the partial-return chart. These are related exports, not independent topological proofs. The calculation assumes that the chart's indicated ordinary $d_2,d_3,d_4$ columns and boundary descriptions hold for the actual tower. In particular the fourth-page affine model was used for exploration. Its unconditioned geometric derivation was not established by this check. The [separate certificate replay](../../data/structural/targeted-replay.log) supports other specific ranks and does not certify all six rows here.

This is a correction to a **provisional image**. The ledger already accounts for the outgoing losses at 35 and 36 and the surviving allowance at 37. Subtracting five from 59 would double count. Neither $\lambda(Q_{39})$ nor $c_{41}$ nor the two deficits in (14) is inferred from this calculation. The identity gives no new unconditional inequality for the pair list.
