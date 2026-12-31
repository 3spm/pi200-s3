# A proof strategy for \(K=0\) in \(\pi_{200}(S^3)\)

**Status.** The coverage argument below reduces the conjecture to at most 27 generators. The late obstruction values remain open. The calculation uses [the pinned repository](https://github.com/3spm/pi200-s3/tree/b2c61dcc28d97ffba56cc5770a38c1502d3af753) and its ordinary tower, signed comparison, and endpoint hypotheses. There is no assumption that the conjecture is true.

**Recommended order.** Start with the single symbol at 22. Section 5 gives a short calculation for its first obstruction. Then work down the table in Section 3. The final block is handled by the two early rows in Section 4. Section 6 gives shortcuts if an entire target can be settled in one argument.

## 1. Prove a lifting theorem

Use inclusive stages \(T_s=P_{\le s}\), intervals \(P[s,t]\), and layers \(X_s,Z_s,W_s\) of degrees 200, 201, 202. Input masks add by XOR. On an output the notation \([m]\) means the binary dot product with mask \(m\). Define
\[
 B_s(t)=\operatorname{im}(\pi_{201}T_t\longrightarrow\pi_{201}T_s),
 \qquad j=i_{30}-1,\quad p=i_{32},\quad q=i_{34}.
\]
The [common cutoff calculation](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/sat.md) and [vanishing of the eleventh differential](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/chi_zero.md) give
\[
 K=j+p+q=\dim_{\mathbb F_2} B_{22}(29)/B_{22}(34).
\]
Thus the goal is to extend **every prefix through 22** that extends through 29. It is enough to construct one continuation for each member of a generating list. Changes above 22 are allowed.

### How to cover all sources

Let \(E_s(t)\) be the space of initial masks in \(Z_s\) attained by classes on \(P[s,t]\) in degree 201. Then
\[
 \boxed{K=\sum_{s=12}^{22}\big(\dim E_s(29)-\dim E_s(34)\big).}
\]
Indeed \(B_s(t)\to B_{s-1}(t)\) is onto. Its kernel is the image of \(E_s(t)\) in \(\pi_{201}T_s\) by the fibre sequence. The kernel of this last map on initial masks is the image of \(\pi_{202}T_{s-1}\to Z_s\). It is the same for both values of \(t\), since a connecting representative extends over the tail. Subtract log orders and telescope, using that there are no degree-201 inputs below 12.

This gives two ways to certify a column. One can keep its entire prefix through 22 and extend it. Alternatively, work from 22 down. Once all later starts have been handled, **matching just the initial mask suffices**. Subtract a lift through 34 with that mask. The difference starts a layer later and is covered by induction. This permits changing intermediate layers that would otherwise be fixed.

### A second way to finish the proof

There is also a target-side formulation. Put \(G=\pi_{200}(S^3)_{(2)}\), let \(F\) denote the filtration on \(G\), and set
\[
 D=\operatorname{im}\big(\pi_{200}P[30,36]\longrightarrow\pi_{200}P[23,34]\big).
\]
There is an exact sequence
\[
 0\longrightarrow B_{22}(29)/B_{22}(34)
 \xrightarrow{\partial}D\longrightarrow F^{30}G/F^{35}G\longrightarrow0 .
\]
Indeed the connecting class of a prefix lifting through 29 has a representative from 30 through 36. Conversely, an element of \(D\) that becomes zero in \(\pi_{200}T_{34}\) is a connecting class from 22, and its restriction through 29 is zero. Exactness lifts that prefix through 29. The right-hand image is the stated quotient by the [finite projection theorem](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/74-theory/cuts.md#two-kinds-of-temporary-doubles).

The [two-dimensional relative image](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/edge37.md) from 32 is the kernel of restriction of \(D\) through 31. Exactness gives this by lifting a representative off layers through 31. The [calculation from 30](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/52-middle/README.md#the-next-possible-start) leaves just \(X_{30}[3]\) after the known changes. It lifts through 36 and cannot be hit from 23 onward. Its double is zero through 34. Thus \(D\cong\mathbb F_2^3\). Exhibiting three independent absolute images of these relative generators also proves \(K=0\). The test allows a nonzero image to be a double. Quotienting by doubles here would ask a stronger question.

## 2. Use three successive tests

Take a chosen lift through 29 and apply each test only after clearing the preceding obstructions. All the listed corrections can be made above 22. The [relative count](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/sat.md#the-relative-count) and [comparison at 32 and 34](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/edge37.md) justify these masks.

| Target | Test required to vanish | Known corrections or removals |
|---|---|---|
| \(X_{30}\) | \([1]\partial_{30}\) | Remove \(4,16,32,64\). The only additional direction is \(3\). |
| \(X_{31}\) | None | Remove \(6\) from 29. |
| \(X_{32}\) | \([5]\partial_{32}\) | Remove \(13,8,64,256\). The test adds bits 1 and 4. |
| \(X_{33}\) | None | The images from 29 and 31 suffice. |
| \(X_{34}\) | \([2]\partial_{34}\) | Remove \(1,12\). The additional direction is \(6\). |

A one in a valid test disproves \(K=0\). A corrected lift through 34 is a positive certificate for that input. An arbitrary setting of undetermined signed coefficients has no such force.

## 3. Work through this list in order

Put \(d=i_{18}\in\{0,1\}\). Entries in the last three columns are upper bounds on the number of scalar checks still needed along the all-zero branch. They count neither independent parameters nor the cost of constructing the lifts.

| Starting layer | Initial masks or words to retain | Generators | At 30 | At 32 | At 34 |
|---|---|---:|---:|---:|---:|
| 22 | \(2\) | 1 | 1 | 0 | 1 |
| 21 | None | 0 | 0 | 0 | 0 |
| 20 | \(32\) from the right \(\eta\) product | 1 | 0 | 0 | 1 |
| 19 | \(8,16\) | 2 | 0 | 2 | 2 |
| 18 | \(1,2,4,8,32,128\) | 6 | 1 | 5 | 6 |
| 17 | \(1\) | 1 | 0 | 0 | 1 |
| 16 | \(2,\ 4+16\delta,\ 8+16\epsilon\) | 3 | 3 | 3 | 3 |
| 15 | \(2,4,16\) | 3 | 3 | 3 | 3 |
| 12–14 | Three fixed inputs and the common early kernel below | \(10-d\) | \(10-d\) | \(10-d\) | \(10-d\) |
| **Total** | | **\(27-d\)** | **\(18-d\)** | **\(23-d\)** | **\(27-d\)** |

**Layers 22–20.** The [connecting changes at 21 and 22](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/60-incoming32/README.md#remaining-possibilities-at-grades-21-through-23) leave only \(Z_{22}[2]\). Its [17 assignments](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/z22joint.md) give \(\alpha\) at 30 and then \(\beta\) at 34. Both must vanish. The [restriction to 19](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/sat.md#restricting-farther-to-grade-19) leaves just \(Z_{20}[32]\) at 20. Choose it as \(eX_{19}[16]\) on a lift through 29. Its only test is \(\xi(X_{19}[16])\) by the [product formula](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/xi.md). Use the [Moore equation](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/xi27.md) with the same corrections.

**Layers 19 and 18.** The [ordinary calculation](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/z19lift.md) gives \(E_{19}(29)=\langle6,8,16\rangle\), with 6 already lifting through 34. Test \(\theta_8,\theta_{16}\) at 32 and then the two terminal bits. The [stable formula](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/theta19.md) is \(\theta_i=\varepsilon+x_i\delta_{\mathrm{st}}\). If the stable ninth bit vanishes, only \(\varepsilon\) remains at 32.

All eight units at 18 lift through 29. Remove \(64=d_2 W_{16}[2]\). The [ordinary chart](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/45-no15/ordinary.txt) gives identical unknown contributions on 32 and 128 from \(W_{15}[1]\) and \(W_{15}[64]\). Their sum gives 16 modulo 64. Both 16 and 64 thus have connecting lifts. After \(\alpha=0\), the test at 30 is exactly \(\rho[13]z_{18}\). Compute \(\rho\) on unit 1. At 32, use the \(R\)-image of the lift of \(W_{18}[32]\) for unit 128. It lifts through 33, leaving its test at 34.

**Layers 17–15.** At 17, unit 2 fails at 20 and unit 4 is the [connecting image of \(W_{14}[2]\)](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/erinput.md). Use \(R N_2\) for unit 1. The terminal-coordinate identity \(d(N_2)=0\) in the previous calculation means its connecting image is supported at 34, so it lifts through 33. Here \(d(N_2)\) denotes the second coordinate for mask 2, distinct from a page-two differential. For both shortcuts using \(R\), see the verification note below.

The [long-lift theorem](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/a28z15.md) gives exactly the three displayed masks at 16, with \(\delta=p_{2418}\) and \(\epsilon=p_{854}+p_{857}\) in its chart. At 15 its four units are \(2,4,8,16\). Omit \(8=d_2W_{13}[2]\).

## 4. Make the early block exhaustive

Use the labels and later-first elimination of [§77](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/77-decision/README.md#why-the-compression-is-exact). A label \(s.k\) denotes birth on bit \(2^k\). There are 25 labels through 17. Among births through 14, remove the actual lift \(Z_{12}[1]\) and the connecting mask \(64=d_2W_{12}[4]\) at 14. Retain the three columns on which both early rows vanish, \(Z_{13}[16],Z_{13}[32],Z_{14}[32]\), as well as the following eight columns.

| Column | Prescribed sum through 17, with later choices as in §60 |
|---|---|
| \(E_1,E_2,E_3\) | \(Z_{14}[1], Z_{14}[2], Z_{14}[4]\) respectively |
| \(E_4\) | \(Z_{13}[1]+Z_{15}[1]\) |
| \(E_5,E_6\) | \(Z_{13}[2],Z_{13}[4]\) respectively |
| \(E_7\) | \(Z_{13}[8]+Z_{14}[8]+Z_{15}[1]\) |
| \(E_8\) | \(Z_{12}[2]+Z_{14}[8]+(1+\ell)Z_{15}[1]\) |

Here \(\ell\) is bit 2 of the uncorrected obstruction at 17 from \(Z_{12}[2]\). Let \(A,B\) be the [two common rows](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/60-grade18/README.md#the-incoming-ranks) on these eight words, reading bit 8 at \(X_{18}\) and \(X_{19}\). Only \(B|_{\ker A}\) is used geometrically. By [the third incoming direction at 19](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/72-incoming19/README.md),
\[
 \operatorname{rank}A=d,\qquad
 \operatorname{rank}\binom{A}{B}=1+d,\qquad
 \dim V=7-d,\quad V=\ker A\cap\ker B .
\]
For a basis of \(V\), sum the actual representatives. Clear bits 2 and 4 at 19 with the two \(Z_{16}\) columns. Clear 8 at 20 with \(Z_{17}[2]\). There is [no incoming at 21](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/in21.md). From 22 through 29 every required correction can start after 18 by the [extension argument](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/a28z15.md#extending-through-29).

These steps give a generating list after restriction through 14. At 18 and 19 the only losses from the early labels are exactly the two rows above, since the other two pivots at 19 have later birth. The later-first rule ensures that doubles displaced by elimination are represented farther down the list. After the later starts have been covered, this leaves \(3+(7-d)\) tests per target. Keeping the three fixed inputs matters even though they vanish on \(A\) and \(B\).

**A possible shortcut.** Once later starts and the three fixed inputs are dealt with at a target, the residual test is a linear functional on \(V\). For any linear extension \(L\) of that functional to the eight formal inputs,
\[
    L|_V=0\quad\Longleftrightarrow\quad L\in\operatorname{span}(A,B).
\]
Thus an identity \(L=cA+eB\) in common coordinates certifies the whole block. One can seek this identity without deciding \(d\) first. If a formula uses higher operations or carries, first justify that it agrees with the actual obstruction on \(V\). No differential is being assigned to a class which failed at an earlier stage.

## 5. First calculation to attempt

I would start with \(\alpha\). The [five short tests](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/z23short.md) are equivalent. One uses only the degree-195 input \(U(195,23)[6]+U(195,24)[4]\). Choose \(U(195,25)[2]\) with coefficient equal to the current output on \(U(194,28)[4]\). This leaves only \(U(194,28)[2]\), with coefficient \(\alpha\), and every later correction misses it. The checker in this packet replays that calculation.

### Another way to prove this first bit zero

Look for a connecting lift of the equivalent input \(U(196,25)[3]\). Write \(D\) for the direct signed scalar and \(V_s[m]=U(197,s)[m]\) in this paragraph. Consider the four sums
\[
 I_m=V_{17}[m]+[m=88]V_{18}[2],\qquad m=82,88,32,114.
\]
For each, add \(a_m V_{18}[8]+b_m V_{20}[1]\), where
\[
 a_m=D(I_m,U(196,20)[4]),\qquad
 b_m=D(I_m,U(196,23)[2]).
\]
Call the corrected input \(I'_m\). Its obstructions through 24 all vanish. At 25 its entire obstruction is
\[
 P_m\,U(196,25)[3],\qquad P_m=D(I'_m,U(196,25)[1]).
\]
The shortest prescription is \(I'_{114}=V_{17}[114]+V_{20}[1]\). Its scalar is \(P_{114}=P_{82}+P_{32}\).

**Why this works.** Every actual connecting class extends over the tail. If any \(P_m=1\), then \(U(196,25)[3]\) has a lift through 30, which forces \(\alpha=0\). Equivalently \(\alpha P_m=0\) geometrically. The value of each \(P_m\) is open. For a joint attack, try ruling out \(\alpha=1,\ P_{82}=P_{88}=P_{32}=0\) by a relation from an independent comparison. A zero on all three generating columns only rules out this particular way of supplying the mask from layer 17 onward.

**What was checked.** On the indexed unshifted diagram, the contributing inputs and reached outputs are separate antichains. The intervals across are direct or empty. This allows the [ordinary lifting argument](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/60-incoming32/README.md#direct-columns-and-partial-lifts) with one common choice of inputs. Elimination on the 12 contributing inputs and 18 reached outputs has six pivots before 25. The only potentially nonzero residual columns are the three above. The four other short problems have incoming spans contained respectively in \(0,\langle7,8\rangle,0,\langle4,8\rangle\) for degrees 189, 188, 195, 194, missing the desired masks. The scan only considers sources starting at 17 or later.

The checked expansions for \(\alpha,P_{82},P_{88},P_{32},P_{114}\) have 39, 1320, 1853, 1209, 317 square-free terms, respectively. All have degree at most two. A useful objective is a signed identity for \(\alpha=0\), or an independent product or Moore comparison forcing a nonzero \(P_m\). The exported polynomials alone leave these values undecided.

## 6. Where to change methods

* **At 30**, after \(\alpha=0\), try the parity \(\rho\) and the early row identities. A separate sufficient condition is \(A_{30}=0\) by [the incoming bound](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/74-global/README.md#what-the-integer-witnesses-require). The converse is unnecessary.
* **At 32**, write \(F=\sigma H\) for the shifted stable Hopf comparison in this step. For a degree-201 lift \(z\) through 31, the [connecting calculation](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/theta19.md#the-obstruction-homomorphism) gives \(\partial((Fz)|_{25})=([5]\partial_{32}z)\,S(195,34)[3]\) on the stable interval \([26,34]\). The proof applies to the absolute prefix, independently of the lower endpoint. The last stable class is nonzero there. It suffices to show the image of these stable prefixes lies in the subgroup extending through 34. This can treat many ordinary columns at once.
* **At 34**, try the [right product with \(\kappa\)](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/kappa.md). With \(\delta_\kappa\) the connecting map there, \(q=1\) requires \(k=U(214,38)[48]\) in \(\delta_\kappa((\pi_{215}T_{36})[2])\). A binary functional on the elements killed by two in \(\pi_{214}P[36,38]\) annihilating this image and taking \(k\) to 1 proves \(q=0\) at once. If the test is inconclusive, finish the direct terminal columns.

### What counts as a proof for a difficult column

Record the initial word, a lift through 29, and the chosen corrections at each subsequent stage. To certify a zero using signed equations, express the residual as a sum of previous zero rows and verified defining relations in the same placement. Retain all intermediate nulls and carries on that projection. The signed calculation used here begins at 17 and only stores gaps up to 16. It cannot directly supply the full early block.

Where a scalar remains free, change to a geometric comparison or use [the finite column procedure](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/77-decision/README.md#computing-a-column). In the latter route, represent the chosen map by a compatible family through the preceding totalization stage. Impose the next boundary and codegeneracy conditions, subtract the matching section, and solve the remaining extension equations in normalized chains. Save the extension or its obstruction modulo the allowed changes. A comparison with the minimal tower is required to interpret raw coordinates as these masks. This fallback is finite but can be prohibitively large.

## Verification and consequence

The earlier degree-202 calculation supplies two shortcuts using \(R\). For \(W_{18}[32]\) its primary image is \(Z_{18}[128]\), and the [parity result](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/l18.md) kills its second coordinate. For the normalized lift \(N_2\) starting at \(W_{17}[2]\), the primary image is \(Z_{17}[1]\) and the new terminal identity does the same. In both cases the [relative isomorphism](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/edge37.md) and the connecting square place the image of the obstruction in the line supported at 34. Exactness gives a lift through 33. The initial mask can be restored by a connecting change if passing from the absolute prefix to the relative interval. If either shortcut is set aside, reinstate the ordinary tests for that input. The 27-generator bound is unaffected.

| Proven through | Detailed rows left | Pairs left |
|---|---:|---:|
| Present constraints | 120 | 22 |
| \(j=0\) | 93 | 21 |
| \(j=p=0\) | 62 | 19 |
| \(j=p=q=0\) | 28 | 12 |

In the last case the pairs would be
\[
 (25,4),(26,3),(27,3),(28,2),(28,3),(29,2),
 (30,1),(30,2),(31,1),(32,0),(32,1),(33,0).
\]

The audit checks the finite arithmetic and the short signed calculations. It supplies no geometric values for blank entries. The previous degree-202 tests cover only part of the degree-201 source group. Even proving all five of those coefficients zero would leave the full lifting theorem to establish.
