# Two exact order tests at the end of the Goodwillie tower

The two-primary abutment is \(X=\pi_{197} W(S^1)=\pi_{200}S^3_{(2)}\). Put \(\ell G=\log_2|G|\) for a finite two-group. Write
\[
 W_j=P_{2^j}W(S^1),\quad W(Y)=\operatorname{fib}(Y\to\Omega^2\Sigma^2Y),
 \quad C_j=W^1(j),\quad D=C_4,\ E=C_5,\ F=C_6 .
\]
Here \(C_j\) is a spectrum, with \(\Omega^\infty C_j\) the fiber of \(W_j\to W_{j-1}\). Write \(A_j=S^1(j)\), \(B_j=\Sigma^{-2}S^3(j)\) for sphere layers and \(S^n_j=P_{2^j}I(S^n)\) for sphere stages. The map \(A_j\to B_j\) is \(f_j\). A subscript on \(D,E,F\) denotes homotopy degree, not an Adams cutoff.

I use the layer descriptions and comparison ranges of [Nervo, §§1.2–1.3](https://arxiv.org/html/2609.31269v1), the binary support argument in [tail-support.md](../../differentials/tail-support.md), and ordinary stable Adams convergence as in that argument. The sphere-tower Whitehead equivalence is needed only to express the tests below via the reverse map \(s_5\).

## 1. Exact numerical results on the last layers

At these five stems the ordinary stable Adams \(E_2\) of \(E\) is as follows. The entire table consists of permanent classes.

| Stem | Dimension | Nonzero filtration |
|---:|---:|---:|
| 195 | 1 | 2 |
| 196 | 1 | 1 |
| 197 | 1 | 0 |
| 198 | 0 | |
| 199 | 0 | |

The groups \(E_{195},E_{196},E_{197}\) therefore all have order two. The only possible second or later targets out of these three classes would require filtration at least 4 at stem 194, at least 3 at 195 or at least 2 at 196. All vanish. The only possible incoming differential is a second differential into the first of these, from filtration zero at 196, which vanishes too. See [support.py](support.py), [barE.txt](barE.txt) and the computation details below. The singularly small complex at word degree 210 is useful. In filtration three its differential has rank 6 on a six-dimensional source, proving the only possible class group in stem 198 is zero. In filtration two at the same word degree its dimension is \(12-6-6=0\), proving the same for stem 199.

The support computation alone gives \(F_n=\pi_n A_6=0\) for \(193\le n\le203\). Layers after \(F\) cannot interfere by the comparison range through stage 64. In particular the outgoing map \(E_{197}\to F_{196}\) has rank zero. All higher outgoing maps on this candidate vanish. The support computation also gives \(\pi_n B_5=0\) for \(196\le n\le200\), since the respective sphere stems are 198 through 202. Thus the projection \(E_n\to\pi_n A_5\) is an isomorphism for \(196\le n\le199\).

For \(D\), the ordinary \(E_2\) dimensions in filtrations zero and one, by [Done.log](Done.log), are

| Stem | Filtration 0 | Filtration 1 |
|---:|---:|---:|
| 196 | 0 | 1 |
| 197 | 0 | 1 |
| 198 | 0 | 2 |

These dimensions alone impose no permanence on \(D\).

## 2. Exact length on the last three layers

Put \(K=\operatorname{fib}(W_6\to W_3)\), and define
\[
 u_n=\ell\operatorname{im}(D_{n+1}\to E_n),\qquad
 h_n=\ell\operatorname{im}(\pi_{n+1}W_4\to E_n), \qquad n=196,197.
\]
These are bits with \(0\le u_n\le h_n\le1\). The \(u_n\) measure only the adjacent attaching homomorphisms. The \(h_n\) include all successive incoming maps from earlier layers. There are two exact formulas.
\[
 \boxed{\ell\pi_{197}K=\ell D_{197}+1-u_{197}-u_{196}},\qquad
 \boxed{\ell X=\ell\pi_{197}W_4+1-h_{197}-h_{196}}.             \tag{1}
\]
Indeed in the first formula the fiber over \(D\) is \(\operatorname{fib}(W_6\to W_4)\), agreeing with \(E\) on the relevant groups by the vanishing of \(F\). The second formula applies the same argument over \(W_4\). The exact sequence in that case is
\[
 0\to\pi_{198}W_6\to\pi_{198}W_4\to E_{197}\to X
   \to\pi_{197}W_4\to E_{196}\to\pi_{196}W_6 .
\]
The zero on the left uses \(E_{198}=0\). One can also extend the first formula to the abutment by adding \(\ell\pi_{197}W_3\) and subtracting both
\[
 \ell\operatorname{im}(\pi_{198}W_3\to\pi_{197}K),\qquad
 \ell\operatorname{im}(\pi_{197}W_3\to\pi_{196}K).
\]
These images need not vanish. In particular \(\ell\pi_{197}K\ge\ell D_{197}-1\) cannot be used as a lower bound for \(\ell X\) without the first of these corrections. Independently, (1) gives the aggregate inequality
\[
 \ell\pi_{197}W_4-1\ \le\ \ell X\ \le\ \ell\pi_{197}W_4+1 .
\]
The exact contribution of the fifth layer to \(\ell X\) itself is \(1-h_{197}\).

## 3. Single stable class modulo the complete higher obstruction

For \(n=196,197\) let \(x_n\) be the nonzero element of \(\pi_n A_5=E_n\). Since the stage-six comparison and the preceding vanishings give \(\pi_{n+1}S^1_5=\pi_n S^1_5=0\), the boundary
\[
 \partial:\pi_{n+1}S^1_4\ \simeq\ \pi_n A_5
\]
is an isomorphism. Naturality in the double suspension fiber sequence identifies the image defining \(h_n\) with the image of \(\pi_{n+1}W_4\to\pi_{n+1}S^1_4\). Exactness gives
\[
 1-h_n=\ell\operatorname{im}\bigl(\pi_{n+1}S^1_4\longrightarrow\pi_{n+3}S^3_4\bigr).                  \tag{2}
\]
Both right-hand groups \(\pi_{n+3}S^3_4\) agree with the actual sphere in these stems by the same fifth-layer vanishing and the stage-five sphere comparison. This argument uses no choice of a reverse map.

To use a stable computation, let \(\delta:\pi_{n+1} A_4\to\pi_n A_5\) be the forward adjacent circle attachment and \(s_5:\pi_n A_5\to\pi_{n+1}A_4\) the reverse symmetric-product boundary. The Whitehead equivalence \(\delta s_5+s_6\delta_5\) on the circle layers and \(\pi_{n-1}A_6=0\) give \(\delta s_5(x_n)=x_n\), as the target has order two. This is the equivalence used in [Nervo, proof of Corollary 2.2.17](https://arxiv.org/html/2609.31269v1). The image of \(s_5(x_n)\) in \(\pi_{n+1}S^1_4\) is therefore the required preimage in (2). Set
\[
 z_n=f_4s_5(x_n)\in\pi_{n+3}S^3(4),\quad
 J_n=f_4(\ker\delta),\quad
 I_n=\operatorname{im}(\pi_{n+4}S^3_3\longrightarrow\pi_{n+3}S^3(4)).
\]
Then \(J_n\subseteq I_n\) and
\[
 \boxed{u_n=1\iff z_n\in J_n,\qquad h_n=1\iff z_n\in I_n.}               \tag{3}
\]
For the first criterion, \(x_n\) is hit from \(D\) exactly if a preimage under \(\delta\) lies in \(\ker f_4\). Such preimages form \(s_5(x_n)+\ker\delta\). For the second criterion, (2) evaluates the image of \(z_n\) in \(\pi_{n+3}S^3_4\). The kernel of this projection is precisely \(I_n\). The inclusion follows because \(\ker\delta\) projects to zero in \(\pi_{n+1}S^1_4\) by injectivity of \(\partial\). Thus the extra higher obstruction, after surviving the adjacent map, is exactly the class of \(z_n\) in \(I_n/J_n\) when \(z_n\in I_n\). No other earlier stage needs to be examined if this total image test is evaluated.

In particular, \(z_{197}\) is an order-at-most-two class in filtration at least four of \(\pi_{200}S^3(4)\) by [the reverse-map computation](../fifth.md). Its positive filtration does not settle (3).


## 4. A Gray rank constraint and an independent test on the fifth candidate

Set \(G_m=\pi_m S^3(4)\) and \(H_m=\pi_{m+2}S^5(4)\). [Nervo, Theorem 1.3.7](https://arxiv.org/html/2609.31269v1) supplies the exact sequence
\[
 E_{198}\to H_{199}\longrightarrow G_{199}\xrightarrow{q}E_{197}
   \xrightarrow{r}H_{198}\xrightarrow{g}G_{198}\to E_{196}.
\]
For **both** sphere calculations at index \(m\) and filtration \(s\), read the row with word degree \(m+5+s\). In [rS5.txt](../rS5.txt) column three is already \(m\), two less than the actual sphere stem. In [rN210.txt](../rN210.txt) it is the actual sphere stem \(m\). In the [supplementary calculation](pG.txt) of the higher \(S^3(4)\) groups use columns one and two for filtration and word degree and the last column for dimension.

The nonzero \(E_2\) dimensions in these stems are listed as \(s\mapsto d\). The \(H_m\) table uses the full resolution through word degree 211. Its \(V_5\) is zero through that degree and each subsequent first degree increases by at least 16. For \(G_m\), the degree of \(V_5\) is at least 179 so \(V_s\) has no possible contributions above filtration seven here. The high checks use [pGhigh.txt](pGhigh.txt) as well as pG.txt.

| \(m\) | \(H_m\) | \(G_m\) |
|---:|---|---|
| 197 | \(4\mapsto1\) | \(2\mapsto1,\ 5\mapsto1\) |
| 198 | \(3\mapsto2\) | \(1\mapsto1,\ 4\mapsto2\) |
| 199 | \(2\mapsto1,\ 4\mapsto1\) | \(0\mapsto1,\ 3\mapsto1,\ 5\mapsto1\) |
| 200 | \(3\mapsto3\) | \(4\mapsto3\) |

In \(H_{198}\) the incoming sources at \(m=199\) in filtrations at most one vanish and the outgoing targets at \(m=197\) in filtrations at least five vanish. Thus \(H_{198}\cong(\mathbb Z/2)^2\) entirely in filtration three. Similarly both classes in \(H_{199}\) survive by inspection of the two neighboring \(H\) columns. There could be an extension between them.

Put \(k=\ell\operatorname{im}q\). Then \(\ell\operatorname{im}g=1+k\) by exactness. Moreover
\[
 k=\dim E_\infty^{0,199}\bigl(S^3(4)\bigr).
\]
Indeed \(H_{199}\) has zero filtration-zero graded group and \(E_{197}\) is entirely in filtration zero. All maps here are maps of spectra, hence preserve Adams filtration. Any nonzero filtration-zero class in \(G_{199}\) lies outside the image of \(H_{199}\), and conversely a class mapping nontrivially into \(E_{197}\) must have filtration zero.

The filtration-zero group at stem 199 cannot be hit and can only support \(d_4\) into filtration four at stem 198. It must do so if \(k=0\). Therefore
\[
 1+k \ \le\ \ell F^3G_{198}\ \le\ 2-(1-k)=1+k .
\]
The left inequality follows since \(H_{198}\) has filtration three, the right one from this required \(d_4\). In particular \(\operatorname{im}g=F^4 G_{198}\) exactly, of dimension \(1+k\). The other two positive-filtration terms in \(G_{199}\) both survive since \(\ell G_{199}=\ell H_{199}+k=2+k\).

For the geometric question there are two alternatives.

* If \(k=1\), the fifth-layer class is represented by a sphere-layer Hurewicz class in \(G_{199}\). Its image in \(X\) is nonzero precisely when that class projects to an element of \(\pi_{199}S^3_4\) outside the image of \(\pi_{201}S^5_4\) by the Gray map. This is the stage Gray sequence, using the same naturality that produces \(q\).
* If \(k=0\), \(r(x_{197})\) is the entire nonzero kernel of \(g\). A sufficient condition for an additional surviving unit is that its image in \(\pi_{200}S^5_4\) be nonzero. Equivalently it must miss \(\operatorname{im}(\pi_{201}S^5_3\to H_{198})\). If this test fails, (3) still gives the complete criterion.

This forces a trade between a stable differential and the order of a Gray image. It does not assign a value to \(h_{197}\).


## 5. Replaying the primary calculations

The following commands use [one.cc](one.cc) and [bar.cc](bar.cc) with [fifth.cc](../fifth.cc). For the additional sphere ranks, [fifth.md](../fifth.md) describes the resolution algorithm and the \(S^3(4)\) run. The \(S^5(4)\) run is the same with arguments 211, 8, 6.

~~~sh
cd work/higher/lower
python3 -B support.py
clang++ -O2 -std=c++17 one.cc -o one
./one 5 2 3 208 207 206 205
./one 4 2 3 206 205 204 203
clang++ -O2 -std=c++17 bar.cc -o bar
./bar 5 2 3 2 0 4 210 209 208 207 206 205 204
cd ..
clang++ -O2 -std=c++17 relative.cc -o relative
./relative 210 5 4
./relative 211 8 6
~~~

For the first syzygy calculation let \(A\) be the Steenrod algebra, \(B=A(j-1)\) and \(N=H^* C_j\) before its shift by \(1-2j\). Write \(\bar L=\mathbb F_2\otimes_B L\). Both \(A\) and \(N\) are free over \(B\) by the argument in tail-support.md. In each word degree take representatives for \(V_0=N/A^+N\), form \(P=A\otimes V_0\to N\) and call its kernel \(K\). Since \(N\) is \(B\)-free, \(\bar K\) injects into \(\bar P\) with dimension \(\dim\bar P-\dim\bar N\). Now
\[
 V_1=K/A^+K\cong\bar K\big/\sum_{d=2^j,2^{j+1},\dots}
               \operatorname{im}\bigl(K_{t-d}\xrightarrow{Sq^d}\bar P_t\bigr)
\]
in word degree \(t\). The smaller generating squares are already killed in \(\bar P\). For each \(d\), eliminate columns of \(P_{t-d}\to N_{t-d}\), carrying along their \(Sq^d\) images in \(\bar P_t\). The carried coordinates of dependencies span exactly the desired image. This uses the actual kernel before projection and does not assume that \(B\) is a normal subalgebra.

The bar calculation instead resolves \(N\) by the normalized relative bar over \(B\). Before applying \(\mathbb F_2\otimes_A-\), the term of degree \(s\) is
\[
 A\otimes_B(A/B)^{\otimes_B s}\otimes_B N .
\]
These are free left \(A\)-modules. Indeed both \(A/B\) and \(N\) are free over \(B\), the former by extending \(1\) to a left \(B\)-basis of \(A\). At each tensor step with a free left \(B\)-module on the right, the result is a sum of copies of the left module. Exactness follows from the ordinary extra degeneracy prepending the unit in the unnormalized bar, followed by normalization. The normalized factors are \(A/B\) since the tensors with a unit in an internal slot are precisely the corresponding degenerate submodule. This argument computes ordinary Tor over \(A\), dual in each bidegree to the required Ext.

After taking \(A\)-coinvariants, a basis consists of strings of \(s\) positive representatives of \(\bar A\) followed by a representative of \(\bar N\). Compute the differential by multiplying each consecutive pair or acting on the final representative. The first face is zero by augmentation. Express each resulting vector as a sum of its chosen representatives and positive \(B\)-generator multiples by triangular elimination. Carry each positive square left to the preceding factor by **right** multiplication and repeat. A square carried past the initial factor becomes zero. This is precisely reduction in the balanced tensor product. Rejecting a resulting unit in a retained \(A/B\) slot implements normalization. In the displayed fifth-layer run the program verifies the full square-zero condition on every column. For fixed \(t\) the printed columns are \(s,t,t+1-2j-s\), chain dimension, outgoing rank, incoming rank and homology dimension. [barE.log](barE.log) records the complete run. Its first two filtrations agree with [the independent syzygy calculation](Eone.log).

The global lower tuple remains \((a,b,a+b,a+2b)\ge(1,0,1,1)\). Equations (1)–(3) describe precisely the unmeasured rank effects. No contribution of an intermediate stage is booked as an abutment class.


## 6. A positive test would give an independent class

The fifth-layer survivor in (2), if nonzero, is independent of the known split order-two class from §220 of the supplied audit. Here is a direct check. The generator of \(\pi_{198}S^1_4\) has order two, hence extends over the Moore space \(P(2,198)=S^{198}\cup_2 e^{199}\). Its composite into \(\Omega^2 S^3_4\) lifts over the full Moore space to \(\Omega^2 S^3\), since the comparison is an isomorphism on \(\pi_{198}\) and \(\pi_{199}\) of those loop spaces by the fifth and sixth layer vanishings above. This lifted map has zero \(v_1\)-telescope image. Indeed \(S^1\to S^1_4\) and \(S^3\to S^3_4\) are \(v_1\)-periodic equivalences by [Arone–Mahowald, Theorem 4.1](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/arone-mahowald.pdf#page=36) and [Nervo, Remark 2.2.19](https://arxiv.org/html/2609.31269v1). The Moore telescope of \(S^1\) in these degrees vanishes. Looping the latter comparison simply suspends the source Moore space twice.

Use the §220 detector out of \(\Omega^2 S^3\) into an infinite loop space of a \(KO\)-module, as in [the height-one test](../../lower_k1/height-one.md). The telescope self-map is a \(KO\)-equivalence, so the lifted map, and hence its bottom element, has zero detector. This proves that the detector factors through the image of \(X\) in \(\pi_{197}W_4\). It is onto there because it detects the known class. Consequently
\[
 \ell\pi_{197}W_4\ge 1+h_{196},\qquad
 a+b\ge 2-h_{197},\qquad a+2b\ge 2-h_{197}.
\]
The generator estimate uses the split order-two summand and the nonzero detector kernel when \(h_{197}=0\). In that case the new order-two element might be a double of an element of order four, so this argument alone does not improve the separate lower bound on \(a\).

## 7. The exact sphere layer carrying the obstruction

Since \(E_{198}=E_{199}=0\), Gray gives an isomorphism \(H_{200}\xrightarrow{g}G_{200}\). The source has three primary classes, all in filtration three. No differential can hit them since the groups at \(m=201\) in filtrations zero and one vanish by [rS5.txt](../rS5.txt). Their targets at \(m=199\) in filtrations at least five also vanish. Thus the group is elementary of rank three. The preceding table independently gives three primary classes in the target, all in filtration four. All must survive by the Gray isomorphism.

The reverse double suspension \(\sigma:G_{200}\to H_{200}\) is zero since it preserves Adams filtration. We have proved
\[
 \pi_{200}S^3(4)\cong\pi_{202}S^5(4)\cong(\mathbb Z/2)^3 .
\]
Thus \(I_{197}\) in (3) sits in an elementary group of rank three. If the projected \(z_{197}\) survives, it lies in the kernel of the ordinary double suspension \(\pi_{200}S^3\to\pi_{202}S^5\). In fact the stage-four projection on the latter group is an isomorphism because the fifth \(S^5\) layer starts at 181 with no shifts of 20 or 21 in filtration zero and no positive-filtration stems below 212. The stage-five comparison is in range. These are constraints on possible survivors.

## 8. Aggregate lower bound for the full fourth sphere-layer image

Let \(\nu=\dim_{\mathbb F_2} I_{197}\), where \(I_{197}\) is the image of \(\pi_{201}S^3_3\to G_{200}\). The same height-one argument as in §6 applies to **all** of \(G_{200}\). Extend each element over \(P(2,200)\) in its infinite loop space using the exponent-two result of §7. After mapping to \(S^3_4\) the extension has zero telescope image, since it becomes null in \(S^3_3\) and the comparison between these two stages is a \(v_1\)-periodic equivalence. The comparison from \(S^3\) lifts the Moore map by the isomorphisms on \(\pi_{200},\pi_{201}\). The detector is zero on the resulting bottom element. Thus the whole elementary image of dimension \(3-\nu\) lies in the detector kernel. Together with the §220 split summand this gives
\[
        a+2b\ \ge\ a+b\ \ge\ 4-\nu .
\]
This is an aggregate rank test and does not require identifying \(z_{197}\). In particular \(\nu\le2\) would suffice for both sums to be at least two. The stage exact sequence also gives
\[
 \begin{aligned}
   a+2b&=\ell\pi_{200}S^3_3+3-\nu
     -\ell\operatorname{im}(\pi_{200}S^3_3\to G_{199})\\
       &\ge\ell\pi_{200}S^3_3-\nu+1-k .
 \end{aligned}
\]
No upper bound \(\nu\le2\) is being assumed. The images \(I_{197}\) and \(\operatorname{im}(\pi_{200}S^3_3\to G_{199})\) include all lower-stage sources and carry their actual orders.


## 9. Comparison with the dimension-five incoming map

For odd \(n\) set
\[
 V_n=\pi_{197+n} S^n(4),\qquad R_n=\pi_{198+n}S^n_3,\qquad
 T_n=\pi_{198+n} S^n,\qquad
 I(n)=\operatorname{im}(R_n\to V_n).
\]
In these degrees the sphere stage-four comparison is an isomorphism on both indicated stems. For \(n=3,5\) this follows from the fifth-layer gaps already used. For \(n\ge7\) use the generalized Freudenthal range in [Nervo, Theorem 1.2.11](https://arxiv.org/html/2609.31269v1). Thus \(I(n)=R_n/\operatorname{im}T_n\). Here \(V_3=G_{200}\), \(V_5=H_{200}\), and \(I(3)=I_{197}\). In particular the incident map at the dimension-five source is
\[
                    \pi_{203}S^5_3\ \longrightarrow\ \pi_{202}S^5(4),
\]
and the one at the dimension-three source is \(\pi_{201}S^3_3\to\pi_{200}S^3(4)\). These have different indices from the adjacent map \(D_{198}\to E_{197}\).

Naturality of the stage Gray map gives a commutative square with these two rows and right column the isomorphism \(g:V_5\to V_3\) from §7. Write \(j_5:V_5\to\pi_{202}S^5\) for the layer projection followed by the inverse stage-four comparison. Let \(Q:\pi_{199}W^1\to\pi_{202}S^5\) be the left map of the ordinary Gray sequence on these homotopy groups. Then
\[
  gI(5)\subseteq I(3),\qquad
  I(3)/gI(5)\ \cong\ j_5(V_5)\cap\operatorname{im} Q .
\]
Indeed the image of \(V_5\) in the actual fifth-dimensional sphere has kernel \(I(5)\), and its further projection by the ordinary Gray map has kernel corresponding to \(I(3)\). The kernel of the ordinary Gray map is \(\operatorname{im}Q\). Equivalently, in terms of the source degrees, the quotient is
\[
 R_3\big/\bigl(\operatorname{im} T_3+\operatorname{im}(R_5\to R_3)\bigr).
\]
The stage Gray sequence sends this latter quotient to the intersection in the first display since \(\pi_{199}W^1\to\pi_{199}W_4\) is an isomorphism by \(E_{198}=E_{199}=0\) and the sixth-layer vanishings.

In particular the exact number of independent elementary classes obtained by this test is
\[
 3-\nu=3-\dim I(5)-\dim(j_5(V_5)\cap\operatorname{im} Q).
\]
Bounding the dimension-five incoming map alone does not give the same bound on \(\nu\). The extra intersection is a genuine separate obstruction.

There is a restriction on each incoming source by suspension. The next three layer ranks can be computed from [p7.txt](p7.txt), [p9.txt](p9.txt), [p7low.txt](p7low.txt) and [p9low.txt](p9low.txt). For each odd \(n\) in this display the common word degree in filtration \(s\) is \(205+s\). The seven- and nine-dimensional checks use positive rows in the first two files and filtration zero in the last two. In these files the third column of the positive-row calculation is a common bookkeeping index, not the actual sphere stem.

| \(n\) | \(\dim V_n\) | Sole Adams filtration |
|---:|---:|---:|
| 3 | 3 | 4 |
| 5 | 3 | 3 |
| 7 | 2 | 2 |
| 9 | 2 | 1 |
| 11 | 0 | |

For \(n=7\) the only incoming source is at word degree 206 in filtration zero and vanishes. Outgoing targets are at \(204+s\) with \(s\ge4\), all zero. For \(n=9\) there are no incoming sources and the targets at \(204+s\) for \(s\ge3\) vanish. The bound \(15(n+1)+16s\) on the word degree excludes higher unchecked filtrations. For \(n=11\) the bottom word degree is 180, and the required increments in filtrations zero and one are 25 and 26, neither supported by \(16,24,28,30,31,\ldots\). Higher filtrations exceed the required degree.

Every double suspension \(V_n\to V_{n+2}\) in this list vanishes by filtration. Hence
\[
 E^2 R_n\ \subseteq\operatorname{im}(T_{n+2}\to R_{n+2})
\]
by the natural square of incoming maps. For example, every element of \(\pi_{203}S^5_3\) double-suspends to a class in \(\pi_{205}S^7_3\) lifting to \(\pi_{205}S^7\). This does not require any particular lift before suspension.


## 10. An EHP choice identifying the extra intersection

One can make the rank test of §9 using the iterated EHP sequence, avoiding any identification between different choices of the Gray map. Use the natural sequences of [Nervo, Proposition 1.2.8](https://arxiv.org/html/2609.31269v1)
\[
 S^1_j\longrightarrow\Omega S^2_j\longrightarrow\Omega S^3_{j-1},
 \qquad
 \Omega S^2_j\longrightarrow\Omega^2 S^3_j\longrightarrow\Omega^2 S^5_{j-1}.
\]
The first two arrows into the two middle terms compose to the double suspension. Taking fibers of the two maps and their composite therefore yields
\[
 \Omega^2 S^3_{j-1}\longrightarrow W^1_j\longrightarrow\Omega^3 S^5_{j-1}.
\]
The analogous sequence holds for actual spheres, and by taking vertical fibers for the adjacent stages it holds on the homogeneous terms. This gives the same required rank-three isomorphism \(V_5\to V_3\) by the very same \(E_{198},E_{199}\) vanishings. On actual spheres the map \(\pi_{199}W^1\to\pi_{202}S^5\), precomposed with the isomorphism \(\pi_{202}S^3\to\pi_{199}W^1\), is the ordinary second James–Hopf map \(H\). Indeed the map from the loop of the common target \(\Omega^2 S^3\) to the fiber of the second arrow is the loop of its classifying Hopf map. The next map on homotopy is the composite of \(P:\pi_{202} S^5\to\pi_{200}S^2\) with the isomorphism \(\pi_{200} S^2\to\pi_{200}S^3\) from the first EHP sequence. Consequently
\[
 \nu=\dim I(5)+\dim\bigl(j_5(V_5)\cap H(\pi_{202}S^3)\bigr)
\]
also holds with this specific ordinary Hopf image. The second term consists of classes of order at most two killed by double suspension and projecting to zero in the degree-eight Goodwillie stage of \(S^5\). The elementary group \(V_5\) cannot be counted independently of this intersection.

## Reproduction of the sphere calculations

Run **python3 -B replay_layers.py** in this directory to audit the word-degree indexing and all claimed support checks in the three- through nine-dimensional spheres. Add **--run** to regenerate the [prefix-reduced bar calculations](perturb.md) and their independent filtration-zero checks. The two ordinary resolutions from §5 are separate inputs. The positive-row code accepts the module parameters followed by pairs of word degree and filtration. All sphere-layer ranks in §9 are conditional on the same underlying geometric layer identifications as in §1. They leave the unconditional lower bounds unchanged.

