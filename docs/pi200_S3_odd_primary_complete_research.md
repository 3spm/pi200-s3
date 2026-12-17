# The 3- and 5-primary components of $\pi_{200}(S^3)$

**Consolidated research record, 23 November 2026.** Ordinary unstable homotopy; not merely its periodic or stable analogue. This document preserves the recovered proofs, finite computations, auxiliary investigations, failed routes, and verification dependencies. It is a research manuscript and audit dossier, not a publication-ready proof. The companion archive contains the original notebook, reports, code and certificates. Earlier reports are reproduced in appendices for provenance, and their claims must be interpreted in light of the current status below.

## 1. Statement and status

Write
\[
\pi_{200}(S^3)_{(3)}\cong(\mathbb Z/3)^c,\qquad
\pi_{200}(S^3)_{(5)}\cong(\mathbb Z/5)^d.
\]
Serre finiteness and the odd-primary exponent theorem for $S^3$ justify studying logarithmic orders, rather than a separate extension problem in the final sphere groups. In particular, a group of order $3^c$ (respectively $5^d$) is elementary abelian. The auxiliary stable spectra need not have exponent $p$.

| Prime | Latest result | Confidence and scope |
|---|---|---|
| 3 | **$c=6$**, conditional exact candidate | Final local cofiber calculation passes; the full proof still requires validation of specified stable nondivisibility and unstable attaching-map inputs. |
| 5 | **$d=2$** | Retained by the November 23 targeted audit as a reproduced computer-assisted result; not externally refereed. |

The latest targeted odd-prime audit supersedes older snapshots that suspended the results solely because the files were unavailable. It does not declare the 3-primary result proved. A separate conservative audit reported $0\le c\le26747$ without relying on the precise attaching computation; this is a fallback, not a replacement for the exact-candidate proof program. The present compilation did not independently regenerate every chart or every topological comparison. In particular, no external review is implied. The local final $c=6$ verifier was rerun during this compilation and passed (see Section 7).

### Conventions

Use $(n,s)$ for (relative or stable stem, Adams filtration), so $d_r:(n,s)\to(n-1,s+r)$. For the unstable sphere, the relative stem is $200-3=197$. Let $A_r(n,s;X)$ denote ordinary mod-$3$ Adams terms and $B_r(n,s;X)$ the BP Adams–Novikov terms. **These filtrations are not interchangeable.** Write $M=S/3$, $F=W^1(2)$, where parentheses indicate a Goodwillie layer and subscripts indicate a tower stage. In the final $c=6$ report, its local letters $a=\alpha_1$, $b=\beta_1$ do not refer to the multiplicities of the 2-primary part.

## 2. Chronological reconstruction

| Stage | Reported result for $c$ | Main mechanism / disposition |
|---|---|---|
| Early November | $0\le c\le240254$ | Conservative Goodwillie layer bounds; original notebook. |
| Early refinement | $c\le34767$ | Modified-May computations and layer bounds; original notebook. |
| Withdrawn branch | $c\le24676$ | Incorrect Miller localization shortcut; erased a known Moore $\beta_1$ class. |
| Intermediate | $c\le16124$ | Earlier record gives $690+9332+6102$; complete derivation not recovered here. |
| Intermediate | $c\le89$ | Mentioned in historical logs; exact derivation not recovered. |
| Nov 15–16 | $c\le18$ | 14 Moore BP-ANSS generators plus four ordinary layer generators. |
| Nov 16–20 | $c\le17\to16\to11$ | Conditional cancellations, BHS vanishing region, adjacent-stem differential constraints. |
| Nov 18–20 | $2\le c\le11$ | Proposed two independent Moore kernel witnesses, with nondivisibility and geometric naturality hypotheses. |
| Nov 21 | $2\le c\le10$ | Product and Leibniz argument forces an additional cancellation. |
| Nov 21 | $3\le c\le10$, then $3\le c\le9$ | Two independent stable stem-193 pinch witnesses plus a stem-194 bottom-cell witness; rank-two incoming $d_5$. |
| Nov 21 | $3\le c\le7$ | Nonzero sphere $d_9$ selects $|\pi_{194}M|=27$ branch. |
| Nov 21 | $c\in\{6,7\}$ | All four layer classes survive conditionally; one incoming attaching coefficient remains. |
| Nov 22 | $c=6$ conditionally | The exceptional sphere class has ordinary filtration 9 by a BP cofiber differential and filtered lift. |
| Nov 23 | Candidate retained | Recovered certificates, checked local identities; residual obligations remain. |

The bounds in this table are historical claims, not an assertion that all their hypotheses have been proved. Early $c=0$ and $c\le2$ attempts were explicitly rejected: an alleged BP $d_3$ violated the grading and a stable-to-unstable EHP inference was unjustified. The 5-primary work progressed from an algebraic $E_2$ cycle to $0\le d\le4$, then to two permanent unstable Adams classes, using a realized comparison rather than just a chain-level identification.

## 3. The 5-primary computation (complete argument as recorded)

The key comparison for the relative stem $k$ is the realized map $\Omega j_5:\Omega^3S^3\to Q\Sigma^7 M(5)$, sending $(k,s)$ to $(k-7,s-1)$. Harper–Miller metastability and Thompson's comparison (Minami Theorem 4.6) provide the ordinary Adams spectral sequence comparison at the positions used; Miller's localized $E_3$ calculation supplies the actual differential. The explicit localization checks are crucial: a localized vanishing is not automatically an ordinary vanishing.

The full target diagonal has four one-dimensional slots, $s=6,11,20,22$. Three nonzero differentials, transferred from the Moore calculation, are
\[
(197,20)\to(196,22),\quad(198,20)\to(197,22),\quad(196,17)\to(195,19).
\]
The first two remove the two high target classes; the third, together with the first, eliminates all relevant outgoing higher-differential targets. All incoming source positions for the two remaining target classes vanish. Thus precisely two permanent classes remain. The exponent-five theorem excludes $\mathbb Z/25$.

November 23 targeted audit independently recompiled and reran the low-filtration finite mod-5 ranks, using the notebook and recovered lambda implementations. A recorded subset:

| Stem | Filtration | Incoming rank | Outgoing rank | $E_2$ dimension |
|---:|---:|---:|---:|---:|
| 197 | 4 | 2 | 152 | 0 |
| 197 | 5 | 256 | 4231 | 0 |
| 197 | 6 | 4731 | 55811 | 1 |
| 198 | 4 | 4 | 256 | 0 |
| 198 | 5 | 192 | 4731 | 0 |
| 198 | 6 | 2641 | 46781 | 0 |

Differential-square checks passed in that audit. The detailed original proof immediately below supplies the actual monomials, inequalities, adjacent-stem exclusion, explicit representatives and references. The original notebook (cells 34–37, zero-based) preserves the full data and product code. The conclusion is
\[
\boxed{\pi_{200}(S^3)_{(5)}\cong(\mathbb Z/5)^2.}
\]



### 3.1 Original detailed prime-five proof (notebook cell 34)

## Completed computation at $5$: $(\mathbb Z/5)^2$

**[COMPUTED]** Combining the executed lambda and modified-May calculations with the comparison theorems below determines the ordinary group:
$$\boxed{\pi_{200}(S^3)_{(5)}\cong(\mathbb Z/5)^2.}$$
This replaces the earlier $0\le d\le4$ bound. The two surviving associated-graded classes have Adams filtrations $6$ and $11$. The $2$- and $3$-primary computations remain incomplete.

### The topological comparison needed to transfer differentials

**[PROVED/CITED]** Thompson constructs a comparison of resolutions realizing the composite from the odd-sphere lambda algebra through the double-suspension quotient to the stable Moore complex. Minami states the precise result as Theorem 4.6, including the agreement on $E_2$ with the Harper--Miller chain map (pp.245--246): *On the odd-primary Adams 2-line elements*, Topology Appl.101 (2000), 231--255, https://doi.org/10.1016/S0166-8641(98)00122-9 ; full paper text retrieved at https://www.academia.edu/110777875/On_the_odd_primary_Adams_2_line_elements . This is the topological input absent from the earlier $E_2$-only argument.

**[PROVED/CITED]** For $p=5,n=1$, the geometric map is
$$\Omega j_5:\Omega^3S^3\longrightarrow Q\Sigma^7M(5).$$
In the stem/filtration indexing used here its map of spectral sequences is
$$J_r:E_r^{s,s+k}(S^3)\longrightarrow E_r^{s-1,(s-1)+(k-7)}(M(5)).$$
It commutes with $d_r$. Since $\Lambda(1)$ has no positive-stem cohomology, Harper--Miller proves that $J_2$ is an isomorphism at the positions below whenever
$$k-7<48(s-3)+28.$$
The algebraic localization comparison holds when $k-7<19s$.

**[PROVED/CITED]** Miller's *On relations between Adams spectral sequences*, (4.7) and Theorem 4.8, supplies
$$v_1^{-1}E_3(M(5))=\mathbb F_5[v_1^{\pm1}]\otimes E[h_{1,0}].$$
The proof uses $d_2h_{2,0}=v_1b_{1,0}$ up to a nonzero scalar in the localized Adams sequence. Source: https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/miller-relations.pdf , p.294. **The theorem is about localized $E_3$.** We therefore verify the localization isomorphism separately at the source, its potential incoming $d_2$ source, and its outgoing target before drawing any conclusion about ordinary $E_3$.

**[COMPUTED]** The following table gives all three transfers needed. Coordinates in the second column are unstable $(k,s)$, while the monomials are on the Moore side. Each displayed arrow has rank one over $\mathbb F_5$; coefficients depend on basis choices.

| Moore-side $d_2$ | Unstable source $\to$ target |
|---|---|
| $v_1^{17}h_{1,0}h_{2,0}\mapsto v_1^{18}h_{1,0}b_{1,0}$ | $(197,20)\to(196,22)$ |
| $v_1^{18}h_{2,0}\mapsto v_1^{19}b_{1,0}$ | $(198,20)\to(197,22)$ |
| $v_1^{13}h_{2,0}b_{1,0}\mapsto v_1^{14}b_{1,0}^2$ | $(196,17)\to(195,19)$ |

**[COMPUTED]** Here is an alternative rank proof that does not choose differential coefficients. The three Moore sources have $(\sigma,r)=(190,19),(191,19),(189,16)$. Their possible incoming $d_2$ source positions are $(191,17),(192,17),(190,14)$, all zero on $E_2$. Source and outgoing-target dimensions are each one. In all nine positions, the finite Moore $E_2$ maps isomorphically to the $v_1$-inverted $E_2$: the code enumerates *negative as well as nonnegative* powers of $v_1$ and finds no extra monomials. Miller's localized $E_3$ vanishes at the three source positions, so the three ordinary Moore outgoing $d_2$ ranks are one. Naturality and the checked $J_2$ isomorphisms then give the unstable arrows in the table.

### Why the two remaining classes survive forever

**[COMPUTED]** The complete stem-197 $E_2$ diagonal has one class in each filtration $6,11,20,22$. The first two arrows above eliminate filtrations $20$ and $22$ on $E_3$.

**[COMPUTED]** The complete adjacent stem-196 diagonal in filtrations $s\ge7$ has only two $E_2$ entries, at $s=17,22$. For $s=7,8,9$, this follows from the vanishing modified-May groups of the sphere in stems $188,189$ and filtrations $6,7,8$. For $s\ge10$, it follows by exhaustive monomial enumeration in the Harper--Miller localization range. The first and third transferred $d_2$'s eliminate both entries. Thus
$$E_3^{s,s+196}(S^3)=0\qquad(s\ge7).$$
There are consequently no outgoing higher differentials from either remaining stem-197 class.

**[COMPUTED]** All stem-198 $E_2$ groups in filtrations $0\le s\le9$ vanish. At $s=0,1$ there are no chains. At $s=2,3,4,5,6$, direct full mod-$5$ lambda calculations give zero; the new larger ranks are independently reproduced by Python and C++:

| $s$ | Target dimension | Incoming rank | Outgoing rank | $E_2$ dimension |
|---:|---:|---:|---:|---:|
| 2 | 0 | 0 | 0 | 0 |
| 3 | 2 | 0 | 2 | 0 |
| 4 | 260 | 4 | 256 | 0 |
| 5 | 4,923 | 192 | 4,731 | 0 |
| 6 | 49,422 | 2,641 | 46,781 | 0 |

**[COMPUTED]** At $s=7,8,9$, the Moore comparison reduces this to sphere modified-May vanishing in stems $190,191$ at filtrations $6,7,8$. These matrices have at most four target generators. This rules out every higher incoming differential to filtrations $6$ and $11$, since an incoming $d_r$ has source filtration $s-r\le s-2$.

**[PROVED/CITED]** Every later page is a subquotient of $E_3$, so the zero groups just established stay zero. Convergence therefore gives two associated-graded factors $\mathbb F_5$, hence order $25$. Selick's exponent-$5$ theorem for $S^3$ excludes the cyclic extension $\mathbb Z/25$ and identifies the group as $(\mathbb Z/5)^2$.

### Explicit Adams representatives

**[COMPUTED]** The filtration-6 generator is the already certified full mod-$5$ cycle
$$z'=\mu_1\mu_2\lambda_5\mu_6\lambda_6\lambda_5-
\mu_1\lambda_2\mu_5\mu_6\lambda_6\lambda_5.$$
The filtration-11 generator can be chosen to be
$$\lambda_1B^5,\qquad B=\lambda_1\lambda_4+2\lambda_2\lambda_3+
2\lambda_3\lambda_2+\lambda_4\lambda_1.$$
Here $d_1B=0$. The expanded product has 1,024 admissible terms. Adding it to the full incoming boundary span increases rank from $205127$ to $205128$, certifying that it is nonzero on $E_2$. Its incoming sector has ten lambda letters and length ten, so the integral and full mod-$5$ incoming bases coincide in that sector. The preceding permanence argument applies without any unverified identification with a Greek-letter family.

### Relation to the proposed tools

**[PROVED/CITED]** This calculation implements the naturality step advocated by Baer, *Automated proofs of unstable Adams differentials*, section 3: https://arxiv.org/abs/2609.23984 (paper read at https://borowiecki.dev/pdf/2609.23984). Its published numerical tables concern the prime $2$ through the $50$-stem. They are not imported as odd-prime data. The nonzero input differentials here come instead from Miller, and Thompson's comparison justifies their transfer.

**[COMPUTED]** Height-two detection is no longer needed to determine the $5$-primary group in degree 200. The previous height-two discussion remains a separate investigation of periodic detectors, and does not determine the unresolved $3$- or $2$-primary ranks. This result uses ordinary unstable Adams convergence; it does not identify ordinary homotopy with Bousfield--Kuhn homotopy.



## 4. The structural reduction at 3

Nervo Proposition 3.3.2 with $p=3,k=3$ compares $\pi_{200}(S^3)_{(3)}$ to $\pi_{197}(W^1_3)$: the cutoff is 312 and exceptional degree 154, so degree 197 lies in range. Example 1.3.3 identifies $W^1(1)\simeq\Sigma^3 M$. The November 23 audit independently enumerated third-layer cohomology dimensions $29,28,9$ in degrees $196,197,198$ (bottom degree 47), and reran 1010 rank and 18 differential-square checks on the degree-201 resolution. The corresponding Adams diagonals vanish in these stems. Thus, on the verified model and convergence hypotheses, the third layer can be discarded in the desired degree.

From the stage fiber sequence
\[
W^1_2\longrightarrow\Omega^\infty\Sigma^3 M\longrightarrow\Omega^\infty\Sigma F
\]
we obtain the exact segment
\[
\pi_{195}M\xrightarrow{\partial_+}\pi_{197}F\longrightarrow\pi_{197}W^1_2\longrightarrow\pi_{194}M\xrightarrow{\partial_-}\pi_{196}F.
\]
Set
\[
m=\log_3|\pi_{194}M|,\quad r=\log_3|\pi_{197}F|,\quad
u=\log_3|\operatorname{im}\partial_+|,\quad v=\log_3|\operatorname{im}\partial_-|.
\]
The short exact sequence with cokernel and kernel gives the exact algebraic identity
\[
\boxed{c=m+r-u-v.}
\]
It is vital not to confuse an algebraic Ext multiplication with a realized Goodwillie connecting map. The claimed final values are $m=3,r=4,u=1,v=0$.

### Baseline finite calculations

The complete Moore BP-ANSS stem-194 $E_2$ diagonal was reported as follows:

| $s$ | 6 | 10 | 14 | 18 | 26 | 34 | 38 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Dimension | 2 | 2 | 4 | 1 | 3 | 1 | 1 |

Total: 14. The initial ordinary layer chart is:

| Stem | Ordinary nonzero filtrations, with multiplicity |
|---:|---|
| 196 | 5, 6, 9 (dimension two at 9) |
| 197 | 4, 5, 8, 9 |
| 198 | 4, 7, 9 |

It yields $c\le18$ before differential deductions. The archived structural computation uses exact mod-3 Steenrod resolutions with no minimal generators in sufficiently high stages, proving completeness under the module model. For the Moore chart the normalized cobar bound $t\ge4s$ and $t\equiv0\pmod4$ ensures the degree-256 run covers the target. The original report is preserved in Appendix A.

BHS Theorem 12.2, Definition 11.2 and Proposition 11.6 give the strong BP-ANSS vanishing region on $E_{10}$, $23s>n+331$ (torsion level 8), applicable also after tensoring with connective Moore spectra. At $n=194$, $s\ge23$ lies above this line. Five high-filtration classes and two more forced deaths give the conditional bound $m\le7$, hence $c\le11$. The full differential arguments and intermediate product refinements are retained in Appendices B–D. No matching model alone constitutes a topological differential proof.

## 5. The exact computation of $m$, $r$ and the attaching ranks (conditional)

### 5.1 Moore length and outgoing rank

The intended kernel generators are a bottom-cell image of $X=\beta_{10}\beta_1^4\in\pi_{194}^S$ and Moore lifts of $\eta=\alpha_1\beta_{11}\beta_1^2$ and $\zeta=x_{81}\beta_{6/3}\beta_1^3$ in stem 193. The Moore long exact sequence is
\[
0\to\pi_{194}^S/3\to\pi_{194}M\to\pi_{193}^S[3]\to0.
\]
A rank-two $d_5$ and a nonzero sphere $d_9:(194,6)\to(193,15)$, using multiplication by powers of $\beta_1$ and the Ravenel differential $d_9(\alpha_1\beta_4)\doteq\beta_1^6$, lead to the reported one bottom-cell and two pinch factors. Under nondivisibility and independence hypotheses, $m=3$. The three kernel witnesses are intended to exhaust the Moore group and prove $v=0$. The verification of their exact filtrations and topological boundaries is a residual obligation (Section 8), not a consequence of their nonzero products alone.

### 5.2 Layer length

The project proves the incoming $d_2,d_4,d_5$ into stem 197 vanish using stunted projective-space comparisons, low-filtration products, and Moore evaluation. The final outgoing $d_5$ from $(197,4)$ is confined by two realized comparisons to the lines $\mathbb F_3(1,0)$ and $\mathbb F_3(2,1)$ in the same two-dimensional target. They intersect trivially. In combination with the independent permanence argument for filtration 5, all four slots survive and $r=4$ conditionally. The full proof, including the lens/Gray boundary, nine Leibniz identities and $\alpha_1$ cofiber, is in the exact-reduction report below.

### 5.3 Incoming attaching rank

The proposed proof kills the Moore lift of the stable stem-194 class, the image-of-$J$ class and the BP-filtration-13 contribution by filtration and product arguments. At most one exceptional BP-filtration-five sphere class $z$ contributes. The cubic James–Hopf factorization and comparison with the Gray attaching map identify its image as nonzero precisely when its ordinary Adams filtration is nine. Hence
\[
c=3+4-u=7-u,\qquad u\in\{0,1\}.
\]
The exact-reduction report originally expressed this as $c=7-\dim A_{11}(195,9;S)$. A subsequent auxiliary survivor calculation sharpened the page cutoff to $A_{10}$, identifying the sole surviving class among ordinary bidegrees $(195,9),(195,11),(195,12)$ and claiming exact filtration 19 for the stable stem-194 class. These results are conditional and require their original comparison assumptions. All source derivations are reproduced below.

## 6. Final conditional proof of $c=6$

The final report studies $C=S\cup_{\alpha_1}e^4$, with inclusion $i$ and pinch $q$. Its argument uses actual tower lifts, not simply a matching of possible arrows.

1. The sphere product table and Toda/Belmont–Shimomura differentials force $d_5^{BP}x\ne0$ for the class $x$ in $(192,4)$, with $\alpha_1x$ detecting $z$.
2. Six product identities propagate a nonzero cofiber $d_5$ from $(84,8)$ to the one-dimensional kernel $R$ of the Thom reduction in $B_5(195,9;C)$, forcing $d_5 R\ne0$.
3. The exact BP Adams tower gives a filtration-nine lift of $iz$ with nonzero pinch $d_5x$. Its leading BP class is a cycle and hence cannot lie in the Thom kernel. The ordinary Thom symbol is nonzero, and there is no incoming ordinary differential source in stem 196 of filtration at most 7. Consequently the ordinary filtration of $iz$, and hence of $z$ given the standing lower bound, is nine.
4. The standing attaching criterion gives $u=1$, yielding $c=6$.

The detailed original proof follows without abridgment. The final local argument is logically separate from the earlier Moore/kernel/attaching inputs; success of its verifier alone does not settle those inputs.


# The 3-primary rank in π₂₀₀(S³)

**Conditional theorem.** Under the project's existing unstable comparison and attaching-rank theorem, and the local Adams–Novikov chart identifications specified below,
\[
c=6,\qquad \pi_{200}(S^3)_{(3)}\cong(\mathbb Z/3)^6.
\]
The new determination is that the exceptional sphere class \(z\) has **ordinary mod-3 Adams filtration exactly nine**. It realizes the nonzero attaching image. This proof uses a cofiber Adams–Novikov differential and a filtered lifting argument. It does not require an identification of every higher ordinary Adams arrow.

## Inputs and notation

Write \(B(n,s;X)\) for the 3-local BP Adams–Novikov group on page five in stem \(n\) and filtration \(s\), and \(A_r\) for the ordinary mod-3 Adams page. Put \(a=\alpha_1\), \(b=\beta_1\), \(C=S\cup_a e^4\), and write \(i:S\to C\) and \(q:C\to\Sigma^4S\) for the cell inclusion and pinch. Write \(D=d_5^{BP}\). Both cells have degree divisible by four, so the BP spectral sequences used here have no earlier differential starting on page two.

The standing reduction gives a sphere homotopy class \(z\in\pi_{195}S\) detected by the exceptional BP filtration-five line. Its ordinary filtration is at least nine. Its filtration is nine precisely when the possible incoming attaching image has order three. The order calculations in that reduction give \(c=7-\log_3|\operatorname{im}\partial|\). We retain the project's sphere and Moore identifications, convergence, Goodwillie comparison, layer order and attaching-map identification as hypotheses. The result below is conditional on them. [Earlier attaching criterion and layer orders](https://chatgpt.com/library?file_id=libfile_751da12a2800819182bccbe94f5aaac3&account_id=personal) · [Subsequent sphere filtration calculation](https://chatgpt.com/library?file_id=libfile_f76f1675af0481918866c985a2d12bd8&account_id=personal)

A chart label \(n\_s\_j\) means basis index \(j\) in \(B(n,s)\) for the indicated spectrum. All product coordinates below are over \(\mathbb F_3\). The verifier checks the cofiber coordinates and checks multiplication by three is zero on all cofiber basis elements used in the six product identities.

## 1. A sphere differential provides a nonzero boundary

Put \(x=192\_4\_0\) and \(h=144\_4\_1\) in the sphere. The target of \(Dh\) is the one-dimensional \(B(143,9;S)\), whose generator has nonzero outgoing \(D\) by Belmont–Shimomura, Lemma 3.6. Hence \(Dh=0\). In the sphere product table,
\[
 bx=\beta_4h,\quad
 a b^2\beta_{3/3}h=201\_ {11}\_0,\quad
 b(191\_9\_0)=201\_ {11}\_0,\quad ax=195\_5\_0.
\]
Here and below the indicated generator in stem 195 and filtration five detects \(z\). The Toda differential is \(D\beta_{3/3}\doteq ab^3\), where equality is up to a nonzero scalar. Also \(D\beta_4\doteq ab^2\beta_{3/3}\). To verify the latter without a sign convention, its target has rank one and the seven signed Leibniz identities at the end of the verifier give \(U+2W=0\) for the two coefficients. Therefore \(D(bx)\ne0\) and
\[
 Dx\doteq191\_9\_0.
\]
[Belmont–Shimomura, Lemmas 2.5 and 3.6](https://msp.org/agt/2023/23-9/agt-v23-n9-p09-p.pdf)

## 2. The differential on the kernel of the Thom map is nonzero

The BP group \(B(195,9;C)\) has two generators. The first, with pivot \([9-13]\), has a nonzero ordinary Thom image. The second,
\[
 R=195\_9\_1,\qquad \text{pivot }v_2^3v_3[9-6],
\]
spans the Thom kernel. These statements concern the map of Adams resolutions induced by \(BP\to H\mathbb F_3\) on page two. In the reduced-power resolution it takes the constant coefficient of a BP representative. The chart identifies these constants as \([9-13]\) and zero. The finite cofiber target \(B(194,14;C)\) is one dimensional.

First, \(D(84\_8\_0)\ne 0\) in \(C\). In the sphere let \(e=b^2\beta_2\), a permanent cycle. The table gives \(\beta_{3/3} e=2(80\_8\_0)\) and \(ab^3e=79\_{13}\_0\ne0\). Thus \(D\) is nonzero from \((80,8)\) to \((79,13)\) in the sphere. The cofiber pinch is an isomorphism onto both lines in the corresponding shifted bidegrees. Indeed the sphere bottom groups in \((84,8),(83,13)\) vanish, and multiplication by \(a\) kills both pinched lines. The BP-comodule exact sequence of the two cells gives the asserted isomorphisms. Naturality gives a nonzero cofiber differential from \((84,8)\) to \((83,13)\).

Here is the product calculation propagating that differential to \(R\). All labels in this table belong to \(C\). The final column gives the same multiplier on every possible differential target of the element in the second column.

| Multiplier | Element | Product | Action on potential targets |
|---|---|---|---|
| \(\beta_5\) | 84_8_0 | 158_10_0 | 83_13_0 ↦ 157_15_0 |
| \(a\) | 155_9_0 | 2·158_10_0 | 154_14_0 ↦ 2·157_15_0 |
| \(\beta_2\) | 129_7_0 | 155_9_0 | 128_12_0 ↦ 0, 128_12_1 ↦ 154_14_0 |
| \(\beta_2\) | 103_5_0 | 2·129_7_0 | 102_10_0 ↦ 2·128_12_0 + 128_12_1 |
| \(\beta_{6/3}\) | 103_5_0 | 185_7_0 | 102_10_0 ↦ 2·184_12_0 |
| \(b\) | 185_7_0 | 195_9_1 | 184_12_0 ↦ 194_14_0 |

All four beta multipliers appearing in the table are permanent sphere elements, as is \(a\). The first row forces \(D(158\_{10}\_0)\ne0\). Reading the second row backwards forces \(D(155\_9\_0)\ne0\). In the third row this forces a nonzero second coordinate in \(D(129\_7\_0)\). The fourth row then forces \(D(103\_5\_0)\ne0\). Its target has rank one and the fifth and sixth rows carry it nontrivially. Consequently
\[
 \boxed{DR\doteq194\_{14}\_0\ne0.}
\]
Signs for the odd multiplier \(a\) affect only a unit here.

An earlier test produced a zero by treating the missing filtration-15 entry for \(a\) acting on the cofiber class with pivot \([15-2]\) as a zero product. The native table stops at input filtration 14. The independent reduced-power computation gives coefficient 1 on the pure symbol. The six identities above avoid the missing entry.

## 3. Why this computes the ordinary filtration of the sphere class

For a spectrum \(X\) use the exact BP Adams tower \(F_sX=I^{\wedge s}\wedge X\), where \(I=\operatorname{fib}(S\to BP)\), and write \(X/F_sX\) for the cofiber. Since it is defined by smashing, the tower preserves the cofiber sequence of \(a\) levelwise. A filtration-one lift of \(a\) induces compatible shifted maps \(\Sigma^3F_s S\to F_{s+1}S\).

Represent the page-five class \(x\) by \(\bar x\in\pi_{192}(F_4S/F_9S)\). By the definition of \(d_5\), its connecting image \(t\in\pi_{191}F_9S\) has page-two symbol \(Dx\ne0\). The product \(a\bar x\) is defined in \(F_5S/F_{10}S\). Its leading BP symbol is \(ax\), the symbol of the actual \(z\). In \(\pi_{195}(S/F_9 S)\) the product and the reduction of \(z\) consequently agree. More explicitly, first compare in the tower truncated at ten. The filtration-five symbol there is computed modulo the ordinary resolution boundaries, and the two classes agree there. In stem 195 the BP layers in filtrations six, seven and eight have zero homotopy because their internal degrees \(195+s\) are not multiples of four. Projecting from the truncation at ten to the truncation at nine discards filtration nine. This proves the equality required in the quotient.

This equality supplies an element \(y\in\pi_{195}F_9C\) with the two properties
\[
 y\longmapsto iz\text{ in }\pi_{195}C,\qquad q_*y=\pm t\text{ in }\pi_{191}F_9 S .
\]
For an explicit construction, set \(U=S/F_9S\) and write \(\bar x_U\) for the image of \(\bar x\) in \(U\). Use the square of arrows \((\Sigma^3S\xrightarrow a S)\to(\Sigma^3U\xrightarrow a U)\). The cofibers are \(C\) and \(C/F_9C\), and the fiber of the induced map between cofibers is \(F_9C\). In the bottom cofiber, a representative of the equality \(z\bmod F_9=a\bar x_U\) supplies a nullhomotopy of the image of \(iz\). The resulting fiber lift is \(y\). Pinching both cofibers to their suspended domains identifies the pinched lift with the boundary of \(\bar x_U\) in the sequence \(F_9 S\to S\to U\), which is \(\pm t\) by naturality. Changing the equality homotopy can add a bottom-cell correction and preserves this pinched symbol.

Let \(Y\in B(195,9;C)\) be the symbol of this tower-level lift. Its pinch is \(\pm Dx\), so \(Y\ne0\). Because \(y\) is an actual class at level nine, \(DY=0\). Section 2 proves that every nonzero element of the one-dimensional Thom kernel supports a nonzero \(D\). Hence the ordinary Thom symbol of \(Y\) is nonzero.

The map of towers takes \(y\) to an actual ordinary filtration-nine representative of \(iz\). No incoming ordinary differential can hit its nonzero symbol: in stem 196 the groups in every filtration from zero through seven are empty. Thus \(iz\) has exact ordinary Adams filtration nine. Naturality gives \(\operatorname{AF}(z)\le9\), and the standing lower bound gives equality. The attaching rank is one, proving \(c=6\).

## Scope of the computation

The local certificate uses the projected integral BP basis from the project's finite-coefficient calculation. The cofiber conversion recorded dimension discrepancies at \((150,6),(187,5),(194,6)\); none of these groups occurs in the six identities, the pinch calculation, or the Thom kernel. The certificate checks the cited products in the supplied tables, excludes flagged products, and requires an explicit native input for each \(a\)-action. It includes the converter log, basis representatives, rank and product tables. The underlying chart identifications and the earlier unstable hypotheses have not undergone independent end-to-end verification here. The stable filtered argument is given above so the numerical conclusion can be assessed separately from those inputs.



## 7. Reproduction and auxiliary calculations

This compilation recovered the original project archive and the earlier handoff bundle. The companion ZIP provides the original full notebook, all recovered odd-primary reports and their verification archives, including the exact-reduction and final $c=6$ archives, and the extracted notebook code/data cells for the prime-five computation. Source files retain their original labels and sometimes outdated conclusions; use the status in Section 1. The zip manifest hashes identify the precise copies supplied.

### Commands and meaning

- `notebook/pi200_S3_research.ipynb`: full 53-cell notebook. Prime-five proof at zero-based cell 34, finite certificates at 35–37; source code at cell 27. Original historical encoded computation archives are retained within it. Read cell 26 for instructions before running the full notebook.
- `certificates/pi200_progress_certificate.zip`: structural model, Moore BP resolution and saved exact matrices; includes `structural_final_certificate.py` and the archived source checkout. Use its README/manifest and script flags; do not conflate consistency checks with independently rebuilding the underlying model.
- `certificates/pi200_c_exact_certificate.zip`: unpack into its own directory, read README, run `python verify.py`; additional subverifiers, source tables, projective/lens comparisons and cubic filtration arguments are included. The November 23 audit reran local parts; the full end-to-end verifier suite was not completed in that audit.
- `certificates/pi200_c6_certificate.zip`: unpack into its own directory and run `python verify.py`. During this compilation the command returned successfully with:

```text
Six Leibniz identities pass, including both components in BP(128,12;C).
Sphere d5(192,4) has rank one using Belmont–Shimomura, Lemmas 2.5 and 3.6.
Thom kernel in BP(195,9;C) is exactly 195_9_1. No ordinary incoming source exists.
Signed Leibniz rows force the beta4 coefficient to equal the nonzero Toda coefficient.
```

These lines verify the supplied finite algebraic inputs and dependencies encoded by the checker; they do not independently prove the full comparison theorem or regenerate the charts. The exact-reduction and c6 archives contain the original data and code, not merely screenshots or prose. Older auxiliary certificates are bundled alongside them.

### Auxiliary-results index

The appendices preserve the actual computations, including those that did not improve the bound:

| Auxiliary calculation | Where to find it |
|---|---|
| Mod-5 lambda cycle $z'$ and full rank probes; modified-May small groups and localization monomials | Section 3.1, Appendix A, notebook cells 3–11, 19–21, 34–37 |
| Mod-3 Moore 194 diagonal and complete layer resolutions | Appendix A, structural progress certificate |
| BHS finite-page bound, forced rank matching, Toda-product differential tests | Appendix B |
| Secondary ordinary $d_2$ in $F$, extension to stem 209, $g_0$ route, high-filtration completeness | Appendix B |
| $\pi_{114}F$, stem-82 products, beta-family filtration correction, Gray/lens and $k_7$ maps | Appendix C |
| Independence of $X,Y=(\beta_{6/3})^2\beta_1^3$, possible 204-stem test, actual Moore lifts, stem-193 witnesses | Appendix C and D |
| Moore rank-two $d_5$, sphere $d_9$, stable stems 193–195, ordinary filtration of $X$, layer comparison matrices | Appendix D |
| Exceptional class P, Q, Z and ordinary sphere cofiber/motivic cutoff audit | Appendix D |
| BP cofiber Thom kernel, six products, signed Leibniz rows, filtered lift | Section 6 and c6 archive |
| Periodic Bousfield–Kuhn/v1/v2 investigation, EHP order recurrences, early May bounds | Appendix A and notebook |

## 8. Audit checklist: what still must be established before publishing $c=6$

The November 23 targeted audit repaired the earlier indexing issue at 3 and confirmed the BHS cutoff as stated. It reran the final local c6 verification, and local checks of the exact-reduction certificate (stunted projective comparisons, nine signed Leibniz equations, ordinary sphere chart, cubic Hom space spanned by $(1,1,1)$, filtration-eight unit map, and the two line restrictions). Nevertheless:

1. **Independent stem-193 witnesses.** Confirm the exact nonzero associated-graded representatives of $\eta$ (BP filtration 7) and $\zeta$ (BP filtration 11) and order-three independence. Davies v2 Theorem C(1.4) prints an index with denominator 9 where Table 1 and Proposition 3.10 give denominator 3; Proposition 4.7 supports the intended product. Nonvanishing after inverting motivic $\tau$ alone does not establish the asserted exact ordinary/BP filtration.
2. **Nondivisibility of $X$.** Davies Theorem A provides a nonzero stable product; that does not imply its reduction modulo 3 is nonzero. One proposed repair is to establish $|\pi_{194}^S{}_{(3)}|=3$ independently of this nondivisibility, by the rank-two $d_5$, BHS cutoff and nonzero $X$ forcing filtration-10 survival, followed by the computed $d_9$. Verify that this argument is not circular. This repair remains a proposed proof ordering, not an additional established theorem.
3. **Outgoing rank $v=0$.** Verify actual Moore lifts, the zero $\beta_1^2$ action in the relevant stem-176 layer group, the boundary of $X$, and sufficient desuspension for each stable operation used as precomposition.
4. **Incoming rank $u=1$.** Verify cubic filtration estimate, realization and naturality of Gray boundary, the precise identification of the connecting map with the comparison maps, and the elimination of other source classes. In particular a cohomologically zero map need not induce zero on homotopy.
5. **Charts and Thom reduction.** Independently regenerate the BP and ordinary Adams charts and their conversion. The final cofiber conversion flagged discrepancies at $(150,6),(187,5),(194,6)$; none is used directly in the six identities, but the underlying chart construction and the BP-to-ordinary Thom symbol still need a complete audit. The missing filtration-15 product entry is not a zero; the final proof avoids that entry.
6. **Filtered lifting and permanence.** Check the equality in the BP truncated tower and the lift/pinch construction in the actual exact tower, not merely on $E_2$. Verify every local permanence claim and convergence of the intended spectra.

The target is a proof of $c=6$, not a new speculative bound. The conditional order calculation is correct if its premises are verified: $3+4-1-0=6$. No evidence found in the latest audit refutes the candidate, but the obligations above prevent treating it as an unconditional theorem. For $d=2$, independently review the stated metastability and localization inequalities, realized comparison and finite computations before publication; the targeted audit already reproduced the crucial low ranks.

## 9. Source map

Primary references invoked by the preserved research (bibliographic details and theorem numbers are as recorded; the present compilation does not claim independent source verification):

- Marco Nervo, *An abelian model for the Goodwillie tower of the circle*, arXiv:2609.31269v1, Propositions 1.3.1, 3.3.2, Example 1.3.3. https://arxiv.org/html/2609.31269v1
- Burklund–Hahn–Senger, *On the boundaries of highly connected, almost closed manifolds*, Theorem 12.2, Definition 11.2, Proposition 11.6. https://arxiv.org/abs/1910.14116
- Harper–Miller, *On the double suspension homomorphism at odd primes*. https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/harper-miller.pdf
- N. Minami, *On the odd-primary Adams 2-line elements*, Topology Appl. 101 (2000), 231–255, Theorem 4.6. https://doi.org/10.1016/S0166-8641(98)00122-9
- Haynes Miller, *On relations between Adams spectral sequences*, Theorem 4.8 and (4.7). https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/miller-relations.pdf
- Jack Morgan Davies, *Revisiting the $\beta_1$-action on the 3-primary stable homotopy groups of spheres*, v2, Theorems A and C, Propositions 3.10 and 4.7. https://arxiv.org/html/2511.02324v2
- Belmont–Shimomura, *Beta families arising from a $v_2^9$ self-map on $S/(3,v_1^{18})$*, AGT 23 (2023), Lemmas 2.5, 3.3, 3.6 and further chart results. https://msp.org/agt/2023/23-9/agt-v23-n9-p09-p.pdf
- Behrens–Pemmaraju, $v_2^9$ self-map on $V(1)$ at 3. https://academicweb.nd.edu/~mbehren1/papers/v2.pdf
- Ravenel, *Complex cobordism and stable homotopy groups of spheres*, Adams/Adams–Novikov calculations and lambda conventions.
- Belmont/Wang data and source: https://github.com/ebelmont/ANSS_data and https://github.com/ebelmont/MinimalResolution/tree/Z_mod_3e40
- Arone–Mahowald, Goodwillie tower of the identity. https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/arone-mahowald.pdf

Further references, exact inputs, formula citations and context occur in the verbatim recovered reports that follow.

---

# Appendices: original research records

These appendices are deliberately not silently rewritten: their original mathematical arguments, computations, assumptions, dates and corrections are preserved. Headings from the originals may state an outdated result. Section 1 and the audit checklist above supersede their numerical status. Some reports include mixed-prime results because the underlying work was shared across primes. Links to old library artifacts may not resolve outside the original account; the companion archive is the portable source.



# Appendix A. Original notebook: foundational and early auxiliary computations



## Notebook cell 0 (original text)

# A reproducible partial computation of $\pi_{200}(S^3)$

**[COMPUTED]** The ordinary $5$-primary group is now determined: $\pi_{200}(S^3)_{(5)}\cong(\mathbb Z/5)^2$. The proof transfers three nonzero Adams $d_2$'s from the Moore spectrum and rules out all later differentials on the two remaining classes. The $7$-primary part and every part at $p\ge11$ vanish. Calculations at $3$ and $2$ remain partial, so the full integral group is not determined. The detailed prime-$5$ proof and reproducibility checks appear in the section **Completed computation at $5$** below. Earlier bounds and periodic-detection investigations are retained with their scope stated.

**[PROVED/CITED]** Together with the computed bounds, finiteness and the sphere exponent theorems give
$$\pi_{200}(S^3)\cong(\mathbb Z/2)^a\oplus(\mathbb Z/4)^b\oplus(\mathbb Z/3)^c\oplus(\mathbb Z/5)^2.$$

**[COMPUTED]** The current certified bounds are
$$a\ge1,\qquad a+2b\le134064,\qquad 0\le b\le67031,\qquad 0\le c\le18.$$
The latest structural section proves the finite-subalgebra freeness lemma, computes exact low-degree resolution prefixes, and certifies $\pi_{197}(W^1(5))_{(2)}=\mathbb Z/2$. That layer class is not yet an additional sphere class: its incoming tower boundary and independence remain unresolved. The earlier $c\le24676$ shortcut is withdrawn, and its historical reproduction cell is disabled. The current package contains all new finite inputs, source code and matrix certificates.

**[PROVED/CITED]** The integral lambda spectral sequence used here has $E_1=\Lambda\lambda(1)$ for $S^3$ in the conventions of Ivanov--Mikhailov--Wu, section 2. Its algebraic differential is $d_1$. This is not a calculation of every stable Adams Ext group of every Goodwillie layer. The distinction matters when interpreting the results.

**[COMPUTED]** Arithmetic uses integers modulo the specified prime, with sparse Gaussian elimination. No floating-point rank computations or guessed topological differentials are used. These are reproducible computations, not Lean/Coq formal proofs.

**[PROVED/CITED]** References:

1. Ivanov--Mikhailov--Wu, *On nontriviality of homotopy groups of spheres*, section 2: https://arxiv.org/html/1506.00952v1 . This supplies the lambda conventions, relations, differential, and convergence.
2. Kishimoto, *Homotopy nilpotency in localized SU(n)*, Theorem 2.1: https://www.math.kyoto-u.ac.jp/preprint/2008/05kishimoto.pdf . This restates Toda's low-range calculation, including its index restrictions.
3. Boyde, *Bounding size of homotopy groups of spheres*, Lemma 2.1: https://arxiv.org/html/2001.11872v2 . This supplies the EHP order inequalities.
4. Arone--Mahowald, *The Goodwillie tower of the identity functor and the unstable periodic homotopy of spheres*, section 3: https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/arone-mahowald.pdf . This supplies the prime-power layer homology and dual Nishida description.
5. Neisendorfer, *Odd primary exponents of Moore spaces*, introduction: https://people.math.rochester.edu/faculty/jnei/mooreexp.pdf . This records exponent $4$ at $2$ and exponent $p$ at odd primes for $S^3$.
6. Beben--Theriault, *The Kahn--Priddy theorem and the homotopy of the three-sphere*, pp.711--712: https://doi.org/10.1090/S0002-9939-2012-11337-1 . The proposed double-loop Moore-space retraction is distinguished from Selick's established triple-loop version.

**[PROVED/CITED]** Finiteness, the exponent bounds, and Toda's theorem reduce the possible structure to $(\mathbb Z/2)^a\oplus(\mathbb Z/4)^b\oplus(\mathbb Z/3)^c\oplus(\mathbb Z/5)^d\oplus(\mathbb Z/7)^e$. For every $p\ge11$, the stem $197$ is in Toda's range and is congruent to $1\pmod4$, whereas his possible nonzero stems are $2$ or $3\pmod4$. Thus those larger primes vanish. The computed vanishing at $7$ sets $e=0$.



## Notebook cell 8 (original text)

## What is and is not established at $5$

**[COMPUTED]** At total index $25$, lambda count $3$, and word length $6$ (degree $197$), the algebraic $E_2$ group has dimension one. The code below rechecks its dimensions and can reproduce a representative. This algebraic calculation alone does not establish nonzero homotopy. Its full mod-$5$ counterpart is proved permanent in the completed prime-$5$ section below.

**[COMPUTED]** An explicit representative, with coefficients in $\mathbb F_5$, is
$$\begin{aligned}
z={}&3\mu_1^2\mu_2\lambda_5\lambda_6\lambda_{10}
+4\mu_1^2\mu_2\lambda_5\lambda_{11}\lambda_5\\
&+2\mu_1^2\lambda_2\mu_5\lambda_6\lambda_{10}
+\mu_1^2\lambda_2\mu_5\lambda_{11}\lambda_5\\
&+2\mu_1\mu_2\mu_6\lambda_6\lambda_5^2.
\end{aligned}$$
The tagged elimination in `representative` verifies $dz=0$ and that $z$ is outside the full incoming boundary span in this bidegree.

**[PROVED/CITED]** Degree $197$ at $5$ allows $(I,L)=(25,3),(26,11),(27,19),(28,27)$. Not all allowed lengths in the first three sectors of the integral terminal-lambda complex were computed. The last case has only lengths $27,28$; both were computed to be acyclic. Below, Harper--Miller's theorem supplies a different route to the complete diagonal for the full mod-$5$ unstable Adams sequence. These two complexes are kept distinct.



## Notebook cell 10 (original text)

## A certificate and connecting-map description at $5$

**[COMPUTED]** The preceding five-term cycle is homologous to the simpler two-term cycle
$$z'=\mu_1\mu_2\lambda_5\mu_6\lambda_6\lambda_5
-\mu_1\lambda_2\mu_5\mu_6\lambda_6\lambda_5
=(\mu_1\lambda_1)(\mu_6^2\lambda_6\lambda_5).$$
Both factors in the last expression have zero algebraic differential. The equality uses the lambda-algebra relation $\lambda_1\mu_6=\mu_2\lambda_5-\lambda_2\mu_5$ at $5$.

**[COMPUTED]** A linear functional $\ell:C^{6,197}\to\mathbb F_5$ supported on 95 admissible words satisfies $\ell(d_1w)=0$ for every one of the 1,966 incoming basis words and $\ell(z')=1$. The complete functional is recorded below. Together with $d_1z'=0$, these equations certify non-boundarity directly, without requiring trust in the rank calculation.

**[COMPUTED]** The single chain $c=\mu_2\mu_6^2\lambda_6\lambda_5$ satisfies $d_1c=z'$. It belongs to $\Lambda\lambda(2)$ but not $\Lambda\lambda(1)$. Consequently $z'$ is the connecting image of the quotient cycle $[c]$ for $\Lambda\lambda(2)/\Lambda\lambda(1)$. This is an algebraic connecting-map statement, not a claim that suspension of a homotopy element has been computed.

**[COMPUTED]** The second factor $w=\mu_6^2\lambda_6\lambda_5$ is itself nonzero in the unrestricted terminal-lambda cohomology at stem 182, length 4. Its minimum algebraic first-index bound is exactly 6. A 19-term linear functional, supported only on words whose first index is greater than 5, annihilates all 171 unrestricted incoming boundaries and evaluates $w$ to 1. Thus $w$ cannot be changed by a boundary into a cycle with first-index bound 5. This does not determine a topological sphere of origin.

**[COMPUTED]** The degree-198 source groups at word lengths 2, 3, and 4 are zero on $E_2$; lengths 0 and 1 have no chains in that degree. Their only possible total-index sector in this length range is $(I,L)=(25,2)$.

**[PROVED/CITED]** In the accelerated lower-central-series indexing, $d_r$ increases word-length filtration by $r$ and decreases the homotopy stem by one. Thus no higher differential can hit this filtration-6 class. The filtered spectral sequence and its composition structure are described in Ivanov--Mikhailov--Wu, *Leibniz rule on higher pages of unstable spectral sequences*, sections 3.2 and 3.6: https://arxiv.org/html/1503.08314v3 .

**[COMPUTED]** The full integral $d_2$-target at stem 196, filtration 8, is zero: target dimension 1,500,789, incoming rank 180,894, outgoing rank 1,319,895. Therefore this integral-sequence class survives to $E_3$. The completed section below uses the full mod-$5$ sequence to establish the ordinary homotopy group; it does not identify the two spectral sequences.

**[PROVED/CITED]** The factor $\mu_1\lambda_1$ represents the Toda class $\alpha_2(3)$, by section 2 of the nontriviality paper cited above.

**[CONJECTURAL]** Identifying the other factor with an unstable realization of $\beta_4$ would give a possible route through composition. Its degree is 182, so the dimensions fit $S^{200}\to S^{18}\to S^3$. The later Bousfield--Kuhn section cites a construction of a suitable beta realization, but its identification with this lambda cycle remains unproved here. The completed computation below does not require this identification.



## Notebook cell 12 (original text)

## Low-filtration calculations at $3$ and $2$

**[COMPUTED]** These are complete matrix calculations for the displayed bidegrees, including every incoming column and an exhaustive $d_1^2=0$ check on the incoming basis. At $3$, stem 197 and length at most 7 allow only $(I,L)=(50,3)$ and, at length 7, $(51,7)$. At $2$, every basis word of length $s$ in $\Lambda(3)$ has stem at most $2(2^s-1)$; hence the target chain groups at lengths at most 6 are zero.

| Prime | Filtration | Total index | Target dimension | Incoming rank | Outgoing rank | E2 dimension |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 3 | 50 | 0 | 0 | 0 | 0 |
| 3 | 4 | 50 | 0 | 0 | 0 | 0 |
| 3 | 5 | 50 | 192 | 0 | 192 | 0 |
| 3 | 6 | 50 | 13403 | 207 | 13196 | 0 |
| 3 | 7 | 50 | 313017 | 8881 | 304136 | 0 |
| 3 | 7 | 51 | 5980 | 315 | 5665 | 0 |
| 2 | 7 | — | 208 | 0 | 208 | 0 |
| 2 | 8 | — | 103301 | 198 | 103103 | 0 |

**[PROVED/CITED]** For $2$, the program uses $\lambda_i$ of stem $i$, admissibility $i_{r+1}\le2i_r$, and first index $i_1<3$. Ravenel, *Complex Cobordism and Stable Homotopy Groups of Spheres*, equations 3.3.1--3.3.2 and Theorem 3.3.5, identifies this complex with the unstable Adams $E_1$ term for $S^3$: https://webhomes.maths.ed.ac.uk/~v1ranick/papers/ravenel2.pdf . Odd-prime word lengths refer to the integral lower-central-series spectral sequence already specified; the two conventions are not being identified with one another.

**[COMPUTED]** The $2$-primary code also reproduces the worked equations $d(\lambda_9)=\lambda_7\lambda_1+\lambda_5\lambda_3$ and $d(\lambda_{10}\lambda_1+\lambda_8\lambda_3+\lambda_6\lambda_5)=\lambda_4\lambda_3^2$ from Ravenel's section 3.3. It checks $d^2=0$ on all admissible words in $\Lambda(3)$ of stem at most 14 and length at most 7.



## Notebook cell 15 (original text)

## Goodwillie layers through degree $205$

**[PROVED/CITED]** Define $T_{p,j}=(\partial_{p^j}\mathrm{Id}\wedge(S^3)^{\wedge p^j})_{h\Sigma_{p^j}}$, so the layer space is $\Omega^\infty T_{p,j}$. This avoids a suspension ambiguity in the notation $L(j)_3$.

**[PROVED/CITED]** At $2$, homology has basis $Q^{s_1}\cdots Q^{s_j}\iota_3$, where $s_j\ge3$, $s_i>2s_{i+1}$, and degree is $3+\sum s_i-j$. At odd $p$, the corresponding basis is $\beta^{\epsilon_1}Q^{s_1}\cdots\beta^{\epsilon_j}Q^{s_j}\iota_3$, with $s_j\ge2$, $s_i>p s_{i+1}-\epsilon_{i+1}$, and degree $3+2(p-1)\sum s_i-\sum\epsilon_i-j$. Cohomology is the graded dual with the dual Nishida action. At odd primes the terminal bound includes Dyer--Lashof instability; compare the admissible cohomology description on p.776 of Arone--Mahowald.

**[COMPUTED]** Minimizing these degrees gives $4p^j-2j-1$. The code enumerates every indicated graded basis through $205$. It does not claim to have generated every Steenrod action matrix or the stable Adams resolutions of these modules.



## Notebook cell 18 (original text)

**[COMPUTED]** Recorded layer enumeration through degree 205:

| Prime | Layer indices | Bottom degrees | Total basis dimensions, by layer |
|---:|---|---|---|
| 7 | 1, 7, 49 | 3, 25, 191 | 1, 31, 6 |
| 5 | 1, 5, 25 | 3, 17, 95 | 1, 48, 90 |
| 3 | 1, 3, 9, 27 | 3, 9, 31, 101 | 1, 99, 1034, 824 |
| 2 | 1, 2, 4, 8, 16, 32 | 3, 5, 11, 25, 55, 117 | 1, 201, 6435, 51048, 94022, 17313 |



## Notebook cell 19 (original text)

## Complete mod-$5$ Adams diagonal via metastability

**[PROVED/CITED]** This section uses the **full mod-$p$ unstable Adams complex** $\Lambda(3)$ of Harper--Miller, including terminal mu letters and $\mu_0$. It is distinct from the integral terminal-lambda complex above. Write $q=2(p-1)$, and index by filtration $s$ and stem $\sigma$. Harper--Miller, pp.319--320, give $W(n)=\Lambda(2n+1)/\Lambda(2n-1)$, with its grading shifted to start at $(0,0)$. Since $\Lambda(1)$ is supported in stem zero,
$$H^s_{197}\Lambda(3)\cong H^{s-1}_{198-q}W(1).$$
Their comparison with the stable Moore-spectrum Adams term is an isomorphism when
$$198-q<2(p^2-1)(s-3)+pq-2p-2.$$
The Moore localization theorem then identifies that term with
$$P[v_1]\otimes E[h_{i,0}:i\ge1]\otimes P[b_{i,0}:i\ge1]$$
when $198-q<(p^2-p-1)s$. The bidegrees $(s,\sigma)$ of the generators are $(1,q)$, $(1,2(p^i-1)-1)$, and $(2,2p(p^i-1)-2)$, respectively. Source: https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/harper-miller.pdf . These are $E_2$ comparisons; transporting higher differentials also requires the realized comparison used in the completed prime-$5$ section below.

**[COMPUTED]** At $5$, the first comparison applies for $s\ge7$, and both comparisons apply for $s\ge11$. In that latter region, the complete list in stem 197 is:

| Unstable Adams filtration | Moore-side monomial | Dimension |
|---:|---|---:|
| 11 | $b_{1,0}^5$ | 1 |
| 20 | $v_1^{17}h_{1,0}h_{2,0}$ | 1 |
| 22 | $v_1^{19}b_{1,0}$ | 1 |

**[PROVED/CITED]** For the remaining filtrations $7\le s\le10$, the comparison reduces the question to the stable Moore spectrum $M(p)$ in stem 190 and filtration $s-1$. The short exact sequence of its two mod-$p$ homology cells gives
$$\dim E_2^{r,r+190}(M(p))\le
\dim E_2^{r,r+190}(S^0)+\dim E_2^{r,r+189}(S^0).$$
Both sphere groups are bounded by the corresponding modified-May $E_2$ dimensions. The generator degrees and first differential used here are Ravenel's Theorem 3.2.5: https://webhomes.maths.ed.ac.uk/~v1ranick/papers/ravenel2.pdf . The product signs are $(-1)^{ss'+tt'}$ and the differential uses Leibniz sign $(-1)^s$.

**[COMPUTED]** All eight modified-May groups on the right, at stems 189 and 190 and filtrations 6 through 9, are zero. Their matrices have at most four target basis elements; all incoming $d_1^2$ equations were checked. Thus the unstable Adams diagonal is zero in filtrations 7 through 10. Direct full-lambda calculations give zero below filtration 6 and dimension one in filtration 6. Consequently
$$\dim_{\mathbb F_5}E_2^{s,s+197}(S^3)=
\begin{cases}1&s\in\{6,11,20,22\},\\0&\text{otherwise}.\end{cases}$$

**[PROVED/CITED]** Convergence and Selick's exponent theorem now give
$$\pi_{200}(S^3)_{(5)}\cong(\mathbb Z/5)^d,\qquad 0\le d\le4.$$
This is the upper bound from $E_2$ alone. The completed prime-$5$ section below improves it to the exact value $d=2$ by determining permanence.

**[COMPUTED]** The filtration-6 cycle $z'$ above is also nonzero in the full mod-$5$ complex: adjoining it to the full incoming boundary matrix increases rank from 4,731 to 4,732. The possible higher incoming sources at stem 198, filtrations at most 4, vanish in the full complex as well.

**[PROVED/CITED]** At $7$, both comparisons hold for $s\ge5$. The shifted stem is 186; the displayed polynomial/exterior algebra has no monomial in that stem. Below filtration 7, a lambda word cannot have stem 197, since its number of lambda letters would have to be at least 7. This independently proves the complete mod-$7$ Adams diagonal vanishes and hence $\pi_{200}(S^3)_{(7)}=0$.

**[COMPUTED]** At $3$, the comparison cutoffs are $s\ge15$ and $s\ge39$, respectively. Their arithmetic and the finite high-filtration monomial list are recorded below. This does not supply the unresolved lower-filtration diagonal or higher differentials at $3$.



## Notebook cell 22 (original text)

## Stronger bounds from the Goodwillie layers

**[PROVED/CITED]** Arone--Mahowald's Theorem 3.17 makes every noninitial layer free over $A(0)=E(Q_0)$, with $Q_0=\beta$ at odd primes and $Q_0=\mathrm{Sq}^1$ at 2. This gives the following elementary bound without computing its entire Steenrod action.

**[PROVED/CITED]** Choose homogeneous $A(0)$ generators $x_\alpha$. The pairs $x_\alpha,Q_0x_\alpha$ have consecutive degrees. Filter the module decreasingly by the bottom degree of such pairs. Every Steenrod generator other than $Q_0$ has degree at least two, so it strictly raises this filtration. Each associated-graded summand is therefore a shifted copy of $H^*M(p)$. If $h_d$ is the layer's graded dimension, the number $g_d$ of pairs starting at degree $d$ satisfies $g_d=h_d-g_{d-1}$. The filtration spectral sequence gives
$$\dim E_2^{s,s+200}(T_{p,j})\le
\sum_d g_d\dim E_2^{s,s+200-d}(M(p)).$$
This is an inequality, not an identification of the layer Ext groups.

**[PROVED/CITED]** Here is a finite upper bound for the Moore terms. Filter the dual Steenrod algebra using the primitive associated-graded filtration behind Ravenel's modified-May sequence. Give the upper Moore cell filtration one. Its associated-graded comodule is the regular comodule over the primitive $Q_0$-dual factor. Cotor over that factor is concentrated in degree zero, so the Moore May $E_1$ is obtained by removing $a_0$ at odd primes, or $h_{1,0}$ at 2, from the sphere May $E_1$. All remaining generators have strictly positive stem. Thus its monomial count in each stem, summed over all Adams filtrations, is finite and bounds the sum of Moore Adams $E_2$ dimensions. This argument uses a filtration of the comodule, not an assumed splitting of spectra.

**[PROVED/CITED]** For the initial layer $T_{p,0}=\Sigma^3S^0$, use the sphere May $E_1$ together with the precise stable Adams vanishing line of Ravenel's Theorem 3.4.5. Each later fiber sequence gives an order inequality in degree 200. Summing the layer bounds therefore bounds $\log_p|\pi_{200}(S^3)_{(p)}|$. Layers beyond those listed above are too highly connected to contribute.



## Notebook cell 23 (original text)

**[COMPUTED]** Exact coefficient counts and resulting order bounds:

| Prime | Initial layer bound | Sum of later layer bounds | Tower bound | Strongest bound established here |
|---:|---:|---:|---:|---:|
| 7 | 0 | 1 | 1 | 0 |
| 5 | 173 | 166 | 339 | 2 |
| 3 | 127973 | 112281 | 240254 | 240254 |
| 2 | 52826926186 | 91721722102 | 144548648288 | 144548648288 |

**[COMPUTED]** The Moore generating-function coefficients were checked independently using the Euler-transform recurrence. All extracted pair multiplicities are nonnegative. These bounds replace the much larger EHP-only bounds below; they are upper bounds, not estimates of the actual size.


## Notebook cell 26 (original text)

## Exact C++ engine and reproducibility

**[COMPUTED]** The compact C++ implementations below produced the larger new matrices. They use exact finite-field elimination, packed monomials, and exhaustive matrix $d_1^2$ checks on incoming columns. The integral engines checkpoint their exact echelon bases and partial square checks. The full mod-$5$ results through filtration 6 were independently reproduced with the Python implementation. The source is embedded here; no external Ext database is required.

**[COMPUTED]** The optional compilation cell needs a C++17 compiler supporting `unsigned __int128` (the executed environment used GCC 14.2). It is disabled by default. The packing limits the supported filtration to 12; the longer $7$-primary computations above use Python. These checks do not constitute proof-assistant formalization.



## Notebook cell 28 (original text)

## Conservative order bounds at the unresolved primes

**[PROVED/CITED]** Let $s_p(n,q)=\log_p|\operatorname{tors}_p\pi_q(S^n)|$. The recurrence implemented below is Boyde's Lemma 2.1, seeded with Toda's exact values whenever its hypotheses apply. The exceptional case $q=p(n-1)$ contributes $1+s_p(n-2,q-2)$, not the ordinary recurrence. Each calculation is re-evaluated as a finite dependency graph in increasing $(q-n,n)$ order.

**[COMPUTED]** These are rigorous upper bounds produced by this calculation, not exact orders or claims of optimal bounds in the literature. At odd primes they also bound vector-space ranks. At $2$ they bound $a+2b$ in $(\mathbb Z/2)^a\oplus(\mathbb Z/4)^b$.



## Notebook cell 29 (original text)

**[COMPUTED]** Recorded EHP upper bounds for $\log_p|\pi_{200}(S^3)_{(p)}|$:

| Prime | EHP upper bound | Recurrence nodes checked |
|---:|---:|---:|
| 7 | 51772 | 3998 |
| 5 | 5467864615 | 13579 |
| 3 | 431666723838465496100573 | 19945 |
| 2 | 37110414667300933639522311117269190161098122110548 | 28656 |

**[COMPUTED]** The complete calculations at $7$ and $5$ replace these loose bounds by exact logarithmic orders $0$ and $2$, respectively.

**[PROVED/CITED]** The nonvanishing result recalled in Ivanov--Mikhailov--Wu, section 1, implies $a+b\ge1$, since $200\equiv0\pmod8$. No positive lower bound on $c$ is established.


## Notebook cell 31 (original text)

## Bousfield--Kuhn detection: what can actually be concluded

**[PROVED/CITED]** Keep the telescopic functor $\Phi_{T(n)}$ distinct from its $K(n)$-local version $\Phi_{K(n)}=L_{K(n)}\Phi_{T(n)}$. For a finite based type-$n$ complex $B$ with an unstable self-map $v:\Sigma^eB\to B$, Kuhn identifies
$$[\Sigma^\infty B,\Phi_{T(n)}X]_*\cong v^{-1}\pi_*(X;B).$$
Here the right-hand side is a colimit of homotopy classes with **coefficients in $B$**. Its nonzero elements need not have representatives at the initial stage of that colimit. Neither this formula nor the $K(n)$-local variant identifies $\pi_{200}\Phi(S^3)$ with $\pi_{200}(S^3)$. No equality of $T(2)$- and $K(2)$-localization is assumed. Source: Kuhn, *A guide to telescopic functors*, introduction and section 8: https://arxiv.org/pdf/0802.0510 .

**[PROVED/CITED]** There is nevertheless a rigorous detection principle: for an actual based map $f:S^{200}\to S^3$, non-nullity of $\Phi_{K(n)}(f)$ implies non-nullity of $f$, because the functor preserves nullhomotopic maps. The source of this test is $\Phi_{K(n)}(S^{200})$; it must not silently be replaced by $\Sigma^{200}L_{K(n)}S^0$.

### The height-one calculation

**[PROVED/CITED]** At an odd prime,
$$\Phi_1(S^3)\simeq\Sigma^2 L_{K(1)}M(p).$$
This is Zhu's Remark 6, specializing $m=1$: https://yifeizhu.github.io/bkos.pdf . The standard $K(1)$-local sphere calculation and the Moore cofiber sequence give
$$\pi_k L_{K(1)}M(p)\cong
\begin{cases}\mathbb F_p&k\equiv0,-1\pmod{2(p-1)},\\0&\text{otherwise}.\end{cases}$$
One derivation uses the fiber of $\psi^{p+1}-1$ on the completed Adams summand, followed by the cofiber of multiplication by $p$. The sphere formula is stated in Guillou's Proposition 5.8: https://www.ms.uky.edu/~guillou/S24/751Notes.pdf .

**[PROVED/CITED]** At $2$, Kuhn's Example 8.11 gives
$$\Phi_1(S^3)\simeq L_{K(1)}\Sigma^3\mathbb RP^2\simeq\Sigma^4L_{K(1)}M(2).$$
The projective space is based, so its two reduced cells give $\mathbb RP^2\simeq\Sigma M(2)$ as spectra. Chang's Theorem 3.8 gives $\pi_{196}L_{K(1)}M(2)=\mathbb Z/2$: https://doi.org/10.4310/HHA.2025.v27.n1.a3 .

**[COMPUTED]** Substitution of degree 200 gives:

| Prime | Moore degree | Period | $\pi_{200}\Phi_1(S^3)$ |
|---:|---:|---:|---|
| 7 | 198 | 12 | 0 |
| 5 | 198 | 8 | 0 |
| 3 | 198 | 4 | 0 |
| 2 | 196 | 8 | $\mathbb Z/2$ |

**[PROVED/CITED]** These are groups of a periodic spectrum. The three zero entries do not prove vanishing of the corresponding ordinary homotopy groups. Nor does the $2$-primary entry, by itself, establish the image of any particular degree-200 map. At $2$ there is a concrete potential detector from the James--Hopf map
$$\pi_{200}S^3=\pi_{198}\Omega^2S^3\longrightarrow
\pi_{198}Q\Sigma\mathbb RP^2\longrightarrow
\pi_{196}L_{K(1)}M(2)=\mathbb Z/2.$$
Kuhn's cited example identifies the first space map as a $v_1$-periodic equivalence; surjectivity of the displayed ordinary degree-200 homomorphism has not been proved here.

### Height two: a finite descent range, with a missing action

**[PROVED/CITED]** Behrens--Rezk identify the $K(2)$-local Bousfield--Kuhn spectrum of an odd sphere with topological Andre--Quillen cohomology of its $K(2)$-local cochains. Their Theorem 9.1 identifies the Morava $E$-homology of the Goodwillie attaching maps with the Koszul differential. Thus there is a genuine algebraic replacement for those attaching maps **at this localized homology level**. Source: https://academicweb.nd.edu/~mbehren1/papers/BKTAQ8.pdf .

**[PROVED/CITED]** Let $X=\Phi_{K(2)}(S^3)$, let $E$ be height-two Morava $E$-theory, and set $M_t=E_t^\wedge X$. Zhu's Theorem 1, with $m=1$, gives the underlying modules
$$M_1\cong(E_0/p)^{p-1},\qquad M_0=0.$$
With $E_*=E_0[u^{\pm1}]$ and $|u|=-2$, this determines the underlying modules in all degrees. It does **not** identify their continuous Morava-stabilizer action. In particular $p-1=4$ at $5$ is not a count of ordinary homotopy generators, and is not an identification with the four Adams entries computed earlier.

**[PROVED/CITED]** Behrens--Rezk display the descent sequence
$$H_c^s(\mathbb G_2,M_t)\Longrightarrow\pi_{t-s}X.$$
At $p\ge5$, the stabilizer group has $p$-cohomological dimension $4$; the prime-to-$p$ Galois extension does not change this bound. The cohomological-dimension statement is recalled in Barthel--Heard, section 4: https://arxiv.org/pdf/1708.09261 . Combined with $M_{\rm even}=0$, this leaves only $(s,t)=(1,201),(3,203)$ on the degree-200 diagonal. The only higher differentials that can touch those entries are
$$d_3:H_c^0(\mathbb G_2,M_{201})\to H_c^3(\mathbb G_2,M_{203}),\qquad
d_3:H_c^1(\mathbb G_2,M_{201})\to H_c^4(\mathbb G_2,M_{203}).$$
Consequently the descent filtration supplies the short exact sequence
$$0\longrightarrow\operatorname{coker}(d_3^{0,201})
\longrightarrow\pi_{200}X
\longrightarrow\ker(d_3^{1,201})\longrightarrow0.$$
This is a reduction, not a computation of either end group. At $2$ and $3$, stabilizer torsion prevents use of this dimension-four argument.

**[COMPUTED]** The code below independently enumerates the possible bidegrees and differential arrows. It computes no stabilizer cohomology. The relevant modules are the distinct Bott twists $M_{201}=u^{-100}M_1$ and $M_{203}=u^{-101}M_1$; their underlying $E_0$-module isomorphisms do not identify their actions.

**[PROVED/CITED]** Zhu's Remark 3 explicitly points to Wang's thesis, sections 5.3--5.4, for a calculation of $\pi_*\Phi_{K(2)}S^3$ at $p\ge5$. The thesis is catalogued at https://dspace.mit.edu/handle/1721.1/99321 . Its degree-200 formula has not been independently verified in this notebook, so no numerical height-two homotopy value is imported from it. The missing action and descent data are missing inputs to **this computation**, not an assertion that those data are unknown in the literature.

### A finite-complex detector aimed exactly at degree 200

**[PROVED/CITED]** At $p=5$, the Smith--Toda spectrum
$$V(1)=\operatorname{cofib}\bigl(v_1:\Sigma^8M(5)\to M(5)\bigr)$$
has cells in dimensions $0,1,9,10$ and a $v_2$ self-map of degree $48$. See Ausoni, section 2, for the cofiber sequence and the non-nilpotent multiplicative $v_2$ class: https://www.math.univ-paris13.fr/~ausoni/papers/ausoni-kku.pdf . Choose its sufficiently suspended based-space realization $C=\Sigma^{190}V(1)$, with cells $190,191,199,200$. These dimensions are safely in the Freudenthal range for realizing the stable self-map: its source has top cell $248<378=2\cdot190-2$.

**[PROVED/CITED]** Put $A=C^{(199)}$. Collapsing $A$ gives a cofiber sequence
$$A\longrightarrow C\xrightarrow{q}S^{200},$$
and hence exactness at the middle term of
$$\pi_{200}(S^3)\xrightarrow{q^*}[C,S^3]\xrightarrow{i^*}[A,S^3].$$
Let $\ell_K:[C,S^3]\to[\Sigma^\infty C,\Phi_{K(2)}S^3]$ be the map obtained by first passing to the $v_2$-periodic colimit and then $K(2)$-localizing. If an actual $g:C\to S^3$ satisfies
$$i^*[g]=0,\qquad \ell_K[g]\ne0,$$
then exactness gives $g\simeq f\circ q$ for some $f:S^{200}\to S^3$, and $f$ cannot be nullhomotopic. This proves a sufficient detection criterion. It does not assert that every ordinary class is detected this way.

**[PROVED/CITED]** In the telescopic coefficient group, the periodic transition goes from maps with top dimension 200 to maps with top dimensions $248,296,\ldots$. A representative appearing only after $j>0$ transitions does not prove the required initial-stage lift. Moreover, a class first obtained in the $K(2)$-local group has not automatically been lifted to the telescopic group. Both issues are avoided if one constructs $g$ itself and then computes its image.

**[PROVED/CITED]** The coefficient detector has a smaller algebraic input than the uncoefficiented spectrum. Write $k=E_0/(p,u_1)$. As underlying $E_*$-modules,
$$E_*^\wedge F(\Sigma^\infty C,X)\cong k[u^{\pm1}]^{\oplus4}
\oplus\Sigma k[u^{\pm1}]^{\oplus4}.$$
Here is a derivation, without assuming a trivial stabilizer action. The $E$-module of $V(1)$ is $E/(p,u_1)$, where the two cofiber shifts are $1$ and $9$. Dualizing $E\wedge C$ therefore gives $\Sigma^{-200}E/(p,u_1)$. The regular-sequence Koszul resolution for $(p,u_1)$ tensored with $M_*\cong\Sigma(E_*/p)^4$ has one surviving exterior generator, the one for $p$: $p$ acts as zero and $u_1$ is injective. Its homology has four residue-field generators in each parity, and no further Tor differentials or module extensions are possible by degree. Thus each graded coefficient group for this detector is a four-dimensional vector space over $\mathbb F_{25}$, after choosing $E_0=W(\mathbb F_{25})[[u_1]]$. Its stabilizer action remains to be calculated. Unlike $X$, this coefficient spectrum has both parities, so the preceding two-entry descent reduction must not be applied to it.

### A concrete composite to test

**[PROVED/CITED]** Wang's Example 7.2 constructs unstable realizations of $\beta_k$ on $S^{2p+3}$ for $p\ge5$, using a $v_2$ self-map and an extension of $\beta_1$ over $V(1)$: https://arxiv.org/pdf/1410.7292 . At $5$, $\beta_4$ has stable degree $4\cdot48-8-2=182$. Suspending its realization on $S^{13}$ five times therefore gives an actual map $\beta_4(18):S^{200}\to S^{18}$. Thus the composite
$$f=\alpha_2(3)\circ\beta_4(18):S^{200}\longrightarrow S^{18}\longrightarrow S^3$$
is a concrete homotopy class to test, with choices of the stated realizations. Existence of this composite is distinct from nonvanishing.

**[CONJECTURAL]** The earlier lambda cycle $z'=(\mu_1\lambda_1)(\mu_6^2\lambda_6\lambda_5)$ may detect this composite. The beta realization above removes an existence obstacle, but does not identify its unstable Adams representative or rule out a zero composite. Neither that identification nor $\ell_K[f\circ q]\ne0$ has been established here. The finite-complex criterion itself therefore supplies no positive lower bound. The subsequent ordinary Adams argument proves that $z'$ survives without this identification.

**[COMPUTED]** This periodic-detection investigation computes the height-one groups and reduces the height-two descent and finite-stage requirements to explicit inputs. The stabilizer action, descent calculation, and image of the chosen composite are not computed here. Independently, the next section determines the ordinary $5$-primary group as $(\mathbb Z/5)^2$ using three Adams $d_2$'s.



## Notebook cell 38 (original text)

## Smaller bounds at the unresolved primes

**[COMPUTED]** The new calculations give
$$a+2b\le 5\,867\,469\,785,\qquad c\le34\,767.$$
These replace the preceding bounds $144\,548\,648\,288$ and $240\,254$. They are bounds on logarithmic group orders. They are not claimed to be the actual unstable Adams $E_2$ dimensions.

**[CITED]** The passage from stable algebra to the unstable group uses precisely the $A(0)$ pair filtration and Goodwillie fiber-sequence inequalities proved in the preceding section. The new ingredient is a smaller upper bound on the stable Adams $E_2$ of each shifted Moore module. No topological splitting of a Goodwillie layer into Moore spectra is assumed.

### The auxiliary May filtration at 2

**[CITED]** Ravenel, *Complex cobordism and stable homotopy groups of spheres*, Theorem 3.2.3, gives the May differential
$$d_1h_{i,j}=\sum_{k=1}^{i-1}h_{k,j}h_{i-k,j+k}.$$
The Moore version is its quotient by $h_{1,0}$: the bottom-cell map from the sphere is surjective on May $E_1$, so naturality determines the quotient differential. The Moore $A(2)$ example is worked out explicitly in equation (3.2.13). Source: https://webhomes.maths.ed.ac.uk/~v1ranick/papers/ravenel2.pdf .

**[COMPUTED]** To bound the sphere's May $E_2$, retain only the disjoint three-generator differential factors
$$\mathbb F_2[a,b,c],\quad dc=ab,\qquad
(a,b,c)=(h_{1,j},h_{1,j+1},h_{2,j}),\quad j=0,2,4,6.$$
Their homology is $\mathbb F_2[a,b,c^2]/(ab)$. This follows directly by writing every polynomial uniquely as $f(a,b,c^2)+c g(a,b,c^2)$: the odd part has differential $abg$, which is injective, and the boundaries in the even part form the ideal $(ab)$.

**[COMPUTED]** This deletion of differential terms gives an upper bound because it is induced by an actual auxiliary filtration. Give all $h_{1,j}$ and the selected $h_{2,j}$ weight zero, and give every remaining $h_{i,j}$ weight $3^i$. All terms of $d_1$ have weight at most the source, and equality holds exactly for the retained factors. Indeed $3^k+3^{i-k}<3^i$ for $1\le k<i$. Each fixed Adams bidegree contains finitely many monomials; the resulting filtered-complex spectral sequence therefore converges. Its first homology page bounds the dimension of the full May $E_2$ in each bidegree, which in turn bounds Adams $E_2$. The code checks every differential term needed through stem 205.

**[CITED]** For the Moore calculation retain the entire $A(2)$ core, with generators $h_{1,1},h_{1,2},h_{2,0},h_{2,1},h_{3,0}$, together with the disjoint triples at $j=3,5$. Ravenel (3.2.13) identifies the core homology as the vector space
$$P(b_{2,1},b_{3,0})\otimes
\left(P(h_{1,1},h_{2,0})\otimes E(x_7)\oplus
\operatorname{span}\{h_{1,2}^{i}:i>0\}\right).$$
Here the stems of $h_{1,1},h_{2,0},h_{1,2},x_7,b_{2,1},b_{3,0}$ are $1,2,3,7,10,12$. This formula describes algebraic May-$d_1$ homology; it does not assert that the corresponding Moore Adams spectral sequence is multiplicative.

**[COMPUTED]** The same auxiliary filtration works after giving the core generators weight zero. All remaining May generators form polynomial factors with zero differential in the associated graded. Every remaining generator has positive stem, so summing over filtrations at a fixed stem is finite. The core formula was independently reproduced by exact binary matrix ranks through stem 60 (76,806 chain words). The complete Moore coefficient sequence through 200 was independently checked by a rational-function recurrence.

**[COMPUTED]** The core Hilbert series used for that independent check is
$$\frac{1-x^4-x^5+x^6+x^7-x^{10}}
{(1-x)(1-x^2)(1-x^3)(1-x^{10})(1-x^{12})}.$$
A retained triple of generator stems $A,B,C$ contributes
$(1-x^{A+B})/[(1-x^A)(1-x^B)(1-x^{2C})]$.

**[CITED]** For the initial sphere layer the finite filtration range is supplied by Ravenel Theorem 3.4.5(a): at positive stem $k$, a possible nonzero group must satisfy $k\ge2s-\epsilon(s)$, where $\epsilon=1$ for $s\equiv0,1\pmod4$, $2$ for $s\equiv2$, and $3$ for $s\equiv3$. This use is of the stable vanishing line only, not an assertion about the unstable line.

### The full first May differential at 3

**[CITED]** Ravenel Theorem 3.2.5 gives the modified-May $E_1$ generators and differential at odd primes. Removing $a_0$ gives the Moore $E_1$; naturality of the bottom-cell map determines its $d_1$ as the quotient differential. Consequently computing the full quotient $d_1$ gives a valid bound on Moore Adams $E_2$.

**[COMPUTED]** All Moore modified-May $d_1$ matrices through stem 198, including the incoming matrices from stem 199, were calculated over $\mathbb F_3$. The program checks $d_1^2=0$ on every generated chain word and compares its differential with the independently implemented sphere differential, modulo $a_0$, on every word through stem 40 and a deterministic sample above that. The stable sphere calculation covers stem 197 in every filtration allowed by Ravenel Theorem 3.4.5(b), and its total May-$E_2$ dimension in that range is 7,967.

**[CITED]** Harper--Miller, *On the double suspension homomorphism at odd primes*, named Localization Theorem on p.320, restating Miller's localization theorem, identifies the ordinary Moore Adams $E_2$ with
$$P[v_1]\otimes E[h_{i,0}:i\ge1]\otimes P[b_{i,0}:i\ge1]$$
when $\sigma<5(r+1)$ at $p=3$, where $r$ is Moore Adams filtration. In those bidegrees the code replaces the May bound by this exact $E_2$ dimension. This step uses the positive-$v_1$ algebra of that theorem and does not claim an isomorphism to full signed localization outside its checked range. Source: https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/harper-miller.pdf .



## Notebook cell 39 (original text)

**[COMPUTED]** Contributions to the resulting logarithmic order bounds:

| Prime | Goodwillie layer | Upper bound |
|---:|---:|---:|
| 2 | 1 | 462,182,035 |
| 2 | 2 | 373,993,375 |
| 2 | 4 | 1,873,161,561 |
| 2 | 8 | 2,556,835,040 |
| 2 | 16 | 597,275,163 |
| 2 | 32 | 4,022,611 |
| 3 | 1 | 7,967 |
| 3 | 3 | 6,616 |
| 3 | 9 | 17,840 |
| 3 | 27 | 2,344 |



## Notebook cell 40 (original text)

### The finite unstable computation still needed

**[CITED]** At $3$, the Harper--Miller comparison for $S^3$ sends unstable $(k,s)$ to Moore $(k-3,s-1)$. For $k=197$ the Metastability Theorem on p.320 applies when
$$194<16(s-3)+4,$$
that is, $s\ge15$. The localization comparison applies when $194<5s$, or $s\ge39$.

**[COMPUTED]** The Moore calculation therefore bounds the total unstable $E_2$ dimension in filtrations $s\ge15$ by 552. It is zero for $s\ge50$. The main unresolved region of a direct unstable calculation is $8\le s\le14$; the integral lambda calculation below filtration 8 is already zero in the recorded data. No claim that the integral and full mod-$3$ spectral sequences have identical higher differentials is made here.

**[CITED]** At $2$, Granja, *Self maps of quaternionic projective spaces via the unstable Adams spectral sequence*, Theorem 3.2(a), Figure 1 and equation (4), gives a sharper unstable vanishing statement than the stable line. His shifted $\overline{\mathbb H P^\infty}$ term satisfies $E_2^{s,t}(\overline{\mathbb H P^\infty})\cong E_2^{s+1,t}(S^3)$. Figure 1 has one top entry at stem $8k+9$, filtration $4k+3$, and no entries above it. Source: https://arxiv.org/pdf/math/0305315 .

**[COMPUTED]** Here the projective-space stem is 201, so $k=24$ and that top filtration is 99. Hence the $S^3$ target in dimension 200 has no $E_2$ entries in filtrations $s\ge101$, and its filtration-100 entry has dimension one. The high region is therefore not entirely empty. A direct complete target-line computation would need filtrations through 100 and the neighboring source/target diagonals for higher differentials. An $E_2$ dot by itself is not a nonzero homotopy certificate.



## Notebook cell 43 (original text)

## Historical 2-primary calculation, superseded below

**[COMPUTED: correction]** The old $c\le24676$ claim is withdrawn because its Miller-Corollary-4.10 implementation fails the Moore beta_1 low-degree check. The current bound $c\le18$ is independently computed in the final structural section. The 2-primary calculations below remain historical valid upper bounds.

**[CITED]** Beauvais-Feisthauer, Chatham and Chua, *The $E_2$ page of the 2-primary Adams spectral sequence in a large range*, dataset version 1.0.1, DOI https://doi.org/10.5281/zenodo.8021736, supplies complete stable sphere ranks through stem 256/filtration 132, and products and Adams $d_2$ through stem 200/filtration 128. These are cited machine computations, not a newly calculated minimal resolution in this notebook. The documented ranges cover every bidegree used below; Ravenel Theorem 3.4.5 rules out the omitted higher filtrations.

**[COMPUTED]** The downloaded rank, differential, and product files match the source's published MD5 checksums. Exact binary elimination gives stable sphere dimensions $\sum_s\dim E_2^{s,s+197}=281$ and $\sum_s\dim E_3^{s,s+197}=120$. The program checks $d_2^2=0$ on 14,398 columns. This bounds the initial Goodwillie layer by 120.

**[COMPUTED]** Write $e_{n,s}=\dim E_2^{s,s+n}(S^0)$ and $r_{n,s}$ for the rank of multiplication by $h_0:E_2^{s,s+n}\to E_2^{s+1,s+1+n}$. The two-cell cohomology exact sequence of $M(2)$ gives
$$\dim E_2^{s,s+n}(M(2))=
 e_{n,s}-r_{n,s-1}+e_{n-1,s}-r_{n-1,s}.$$
The source omits products by the unit, so the parser explicitly supplies $1h_0=h_0$. Before that correction the degree-zero Moore check failed and the proposed refinement was withheld. After correction the total Moore $E_2$ dimensions in stems 0, 1, 2 are 1, 1, 2, as required. The formula uses stable Ext exactness; it makes no claim about hidden extensions in $\pi_{200}(S^3)$.

**[COMPUTED]** Separately, the Moore homotopy cofiber sequence gives
$$\log_2|\pi_n M(2)|\le\log_2|\pi_n S^0_{(2)}|+
\log_2|\pi_{n-1}S^0_{(2)}|\quad(n\ge2).$$
We bound the right side by the cited sphere $E_3$ dimensions, and use $|\pi_0M|=|\pi_1M|=2$ directly. The actual Moore filtration proved below permits these homotopy bounds to be used on each noninitial Goodwillie layer.

### A projective-resolution bound using the full finite subalgebra

**[CITED]** Arone--Mahowald Theorem 3.17 says that the cohomology $M_j$ of layer $D_{2^j}(S^3)$ is free over $B=A(j-1)$. Their Corollary 4.3 additionally gives a vanishing line strictly below $s=200/(2^j-2)+j$ on the target layer diagonal. Source: https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/arone-mahowald.pdf .

**[COMPUTED: proved lemma]** If a bounded-below graded $A$-module $M$ is free over the finite connected sub-Hopf algebra $B$, let $V_0$ be a homogeneous $B$-basis and take the $A$-surjection $A\otimes V_0\to M$. This sequence splits over $B$, so its kernel is a graded projective $B$-module and hence is graded free. Here $A$ is free as a $B$-module, as follows from its Milnor basis, and projective modules over the finite connected graded algebra $B$ are free. Repeating the construction gives an $A$-free resolution. The Hilbert series of its degree-$s$ free generators is
$$H_{V_s}(x)=\frac{H_M(x)}{H_B(x)}
\left(\frac{H_A(x)}{H_B(x)}-1\right)^s.$$
Thus $[x^t]H_{V_s}(x)$ bounds $\dim\operatorname{Ext}_A^{s,t}(M,\mathbb F_2)$. No collapse or zero differential is assumed: any resolution's cochain dimension bounds its cohomology.

**[COMPUTED]** For $M=M_j$, put $d_j=4\cdot2^j-2j-1$ and
$$\ell_i=2^{j+1}-2^{j+1-i}\quad(1\le i\le j).$$
The two series used by the program are
$$\frac{H_{M_j}}{H_B}=\frac{x^{d_j}}{\prod_{i=1}^j(1-x^{\ell_i})},\qquad
\frac{H_A}{H_B}=\frac{1}{\prod_{i=1}^j(1-x^{\ell_i})\prod_{i>j}(1-x^{2^i-1})}.$$
Multiplying the first by $H_B$ independently reproduces the original Dyer--Lashof layer enumeration through every required internal degree. The smallest positive degree of $H_A/H_B$ is $2^j$, so only $s\le\lfloor(200-d_j)/(2^j-1)\rfloor$ can contribute.

**[COMPUTED]** For $j=5$, $d_j=117$ and only $s=0,1,2$ can occur. All three coefficients at $t=200+s$ vanish. This proves $\pi_{200}D_{32}(S^3)=0$. For $j=4$ the total bound is 19,407. At each other bidegree the calculation takes the minimum of this resolution bound, the Moore Ext bound, and the cited layer vanishing line. It then takes the minimum with the separate geometric homotopy bound for the entire layer. Minima are taken only between bounds on the same invariant.




## Notebook cell 45 (original text)

# Actual Moore cofibers for Bockstein-acyclic spectra

**[COMPUTED: proved lemma]** Let X be a bounded-below p-local spectrum whose
integral p-local homology is finitely generated in every degree. Suppose its
mod-p homology is acyclic for the first Bockstein Q0. Write h_d for its mod-p
homology dimension in degree d. There are spectra X_d and cofiber sequences

`wedge_{g_d} Sigma^d M(p) -> X_d -> X_{d+1}`,

where `g_d=h_d-g_{d-1}`, X_d has no homology below d, and the composite
construction through degree N leaves an N-connected spectrum. Here M(p) is the
stable Moore spectrum with cells in dimensions 0 and 1.

**[COMPUTED: proof, step 1]** Over the PID Z_(p), the homology groups split as
finite direct sums of free modules and Z/p^e modules. In the mod-p universal
coefficient calculation, a Z/p summand gives a pair of classes in adjacent
degrees joined by a nonzero first Bockstein. A Z/p^e summand with e>1 gives
two classes with zero first Bockstein; a free summand gives one. Thus first
Bockstein acyclicity excludes all free and higher-p-power summands. Consequently
`H_d(X;Z_(p))=(Z/p)^{g_d}` and the universal coefficient sequence gives
`h_d=g_d+g_{d-1}`. One can see these assertions directly by reducing the free
chain summands `Z_(p) --p^e--> Z_(p)` modulo p and dividing their differential by p.

**[COMPUTED: proof, step 2]** A bounded-below spectrum with zero integral
homology below d is (d-1)-connected. Indeed, if a lower nonzero homotopy group
existed, the lowest such group would agree with the homology in that degree by
the bottom-degree stable Hurewicz isomorphism. The same isomorphism gives
`pi_d X_d = H_d X_d = (Z/p)^{g_d}`.

**[COMPUTED: proof, step 3]** Choose sphere maps representing these bottom
homotopy generators. Their p-fold multiples vanish, so the cofiber exact
sequence of multiplication by p on S^d extends each map across Sigma^d M(p).
The resulting map from a wedge of g_d Moore spectra induces an isomorphism on
H_d and its source has no other integral homology. In the homology long exact
sequence its cofiber has zero H_d and unchanged H_i for every i>d. In
particular, no extra H_{d+1} is created: the potentially contributing kernel of
`H_d(wedge Moore) -> H_d(X_d)` is zero. The hypotheses persist for the cofiber.
Induct over d. After degree N the cofiber has zero homology through N and,
being bounded below, is N-connected by the same bottom-degree argument.

**[COMPUTED: order consequence]** The homotopy exact sequences imply

`log_p |pi_N X| <= sum_{d<=N} g_d log_p |pi_{N-d} M(p)|`.

Only finitely many stages and finite wedges are needed for fixed N. This is
an actual geometric construction, so it allows the use of Moore homotopy
orders or Moore Adams E_infinity bounds. It does not assert a wedge splitting,
and the intermediate Moore attaching maps are not claimed to be zero.

**[CITED]** Arone–Mahowald, *The Goodwillie tower of the identity functor and
the unstable periodic homotopy of spheres*, Theorem 3.17, makes the noninitial
odd-sphere layer cohomology free over a finite sub-Hopf algebra containing Q0;
in particular its Q0 homology vanishes. The layers are bounded below and of
finite type in each degree by their explicit basis in Theorem 3.16. Thus the
lemma applies to every noninitial layer used in the pi_200(S3) calculation.
Primary source:
https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/arone-mahowald.pdf .

**[CITED]** Miller, *On relations between Adams spectral sequences, with an
application to the stable homotopy of a Moore space*, Corollary 4.10 (printed
p.294), gives the ORDINARY Moore Adams E_infinity as
`F_p[v1] tensor E[h10]` in the specified high-filtration range. At p=3 we use
only the strict interior `stem < 5*(s+1)`, where the only possible surviving
monomials are v1^s in stem4s and v1^(s-1)h10 in stem4s-1. Source:
https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/miller-relations.pdf .

**[COMPUTED]** The accompanying r3_shared_filtration.py replaces the previous
Moore E2 bound by these exact E_infinity dimensions only in this range, and
retains the previous valid E2 bound elsewhere. It then applies the geometric
order inequality to the noninitial Goodwillie layers. The initial sphere
layer bound is unchanged. No unsupported transfer of individual Moore
Adams differentials to another spectrum is made.



## Notebook cell 50 (original text)

## Remaining research obligations

**[COMPUTED]** At $5$ the ordinary group is completely determined, including the extension problem. At $3$ and $2$, a complete target-line lambda calculation is still missing, followed by the relevant higher differentials and, at $2$, the $2$-versus-$4$ extension data. The stable Adams Ext pages for every Goodwillie layer, their algebraic Novikov comparisons, and the full topological Goodwillie attaching data were not computed.

**[PROVED/CITED]** The Goodwillie tower begins with stable homotopy of its layer spectra, whereas Adams Ext is an earlier input to computing those groups. Algebraic layer maps alone do not identify all higher attaching information. A synthetic deformation retains these lifting problems; the usual synthetic analogue functor is not generally exact. See Burklund--Xu, Construction 7.2: https://doi.org/10.1007/s00222-024-01298-6 .

**[PROVED/CITED]** The completed prime-$5$ argument uses Thompson's realized comparison with Moore spectra, in addition to Harper--Miller's algebraic cutoffs and Miller's localized Adams differentials. Its use is restricted to the explicitly checked bidegrees. It does not assume that ordinary and periodic homotopy agree throughout a high-filtration region.



## Notebook cell 51 (original text)

# A smaller upper bound and an ordinary layer detector

**[COMPUTED]** The current bounds for the unresolved factors are
\[
\boxed{a\ge1,\quad a+2b\le134064,\quad 0\le b\le67031,\quad 0\le c\le18.}
\]
The full group is not yet determined. The earlier prime-5 result, (Z/5)^2, and vanishing at larger primes are unchanged. No new positive lower bound for b or c is asserted.

**[COMPUTED]** A new auxiliary group is determined exactly:
\[
\pi_{197}(W^1(5))_{(2)}\cong\mathbb Z/2.
\]
Its survival into pi_200(S^3) remains unproved. Below, W^1(k) denotes the spectrum that is a layer; W^1_k denotes the tower stage. This distinction is essential.

## The structural lemmas

**[PROPOSED LEMMA 1 — now proved]** The cohomology of W^1(k) is free over the finite Steenrod subalgebra that acts freely on the two corresponding sphere layers.

**[CITED]** Nervo, Proposition 1.3.1, gives the short exact cohomology sequence
\[
0\to\Sigma^{-2}H^*(S^3(k))\to H^*(S^1(k))\to H^*(W^1(k))\to0.
\]
Arone–Mahowald, Theorem 3.17, makes both sphere terms free over the relevant finite sub-Hopf algebra B. At 2, B=A(k-1).

**[COMPUTED: proof]** A finite-dimensional Hopf algebra is Frobenius and hence self-injective. Since it is Noetherian, free modules, including the graded direct sums here, are injective. The displayed injection therefore splits over B. Its quotient is B-projective, and graded projectives over a finite connected graded algebra are graded free. Thus the proposed lemma follows from standard algebra and the cited cohomology sequence; no new literature theorem is being claimed.

**[PROPOSED LEMMA 2 — now proved]** A minimal A-resolution computed only through internal degree D can be combined with B-free covers above D to give a rigorous upper bound in arbitrarily larger degrees.

**[COMPUTED: proof]** Suppose the current syzygy K is B-free, with B-generator Hilbert series V=H_K/H_B. Let g_t be its exact minimal A-generator counts for t<=D. These generators are independent modulo B^+K, because they are independent modulo the larger ideal A^+K. Extend them to a homogeneous B-basis of K. All remaining B-basis elements in degrees <=D are generated over A by these minimal generators. Retain all B-basis elements above D. This constructs an A-free cover with generator series
\[
G_t=g_t\ (t\le D),\qquad G_t=V_t\ (t>D).
\]
Its kernel is again B-free: the surjection onto K splits over B. With C=H_A/H_B, its B-generator series is exactly CG-V. Iterate. The construction agrees with the true minimal resolution in every degree <=D, so the same finite computation supplies all the low-degree replacements. Cochain dimensions of this actual, possibly nonminimal resolution bound Ext. Every Hilbert-series coefficient used by the program is a nonnegative integer.

**[COMPUTED: consequence]** This allows low-degree relations to shrink high-degree bounds without constructing the full target-degree resolution. It is the tool responsible for the new 2-primary reduction.

**[PROPOSED LEMMA 3 — now proved]** If a minimal resolution has no generators in F_r through degree T, then Ext in every stem <=T-r vanishes in filtrations >=r.

**[COMPUTED: proof]** Minimal differential coefficients have positive degree. Thus generators of F_(r+j) have degree at least T+1+j, and their stems are at least T+1-r. A degree-T computation determines the true resolution in that range because operations have nonnegative degrees.

## Upper bounds at 2

**[CITED]** Nervo, Theorem 1.2.11 and Lemma 3.3.1, with p=2,k=6, together with W^1_6 -> S^1_6 -> Omega^2 S^3_6, identify pi_200(S^3) with pi_197(W^1_6). Indeed, S^3 -> S^3_6 is an isomorphism for degree <497; the first homotopy of S^1_6 above degree 1 occurs in degree 242. Hence the two circle-stage groups needed by the exact sequence, in degrees 197 and 198, vanish.

**[COMPUTED]** The relevant series, with d=2^(k+1)-2k-1 and ell_i=2^(k+1)-2^(k+1-i), are
\[
\frac{H_{W^1(k)}}{H_B}=\frac{x^d}{\prod_{i=1}^{k-1}(1-x^{\ell_i})},\qquad
C=\frac1{\prod_{i=1}^{k}(1-x^{\ell_i})\prod_{i>k}(1-x^{2^i-1})}.
\]
A direct cover starting from this B-basis gives a cutoff s<=floor((197-d)/(2^k-1)). Exact minimal A-generators provide the first improvement; Lemma 2 then uses the new exact resolution prefixes.

**[COMPUTED]** The length-3 prefix was computed through internal degree 100 and ends with F_7=0 in that range; the length-4 prefix was computed through degree 120 and ends with F_5=0 there. All matrices, generator images and exactness checks are saved. An independent verifier uses the opposite pivot order, reconstructs the maps, and checks minimality, d-squared and degreewise exactness. Separately, the binary resolution engine matched all 73 classes in 71 bidegrees of published Moore Ext through internal degree 32 after the suspension shift.

**[COMPUTED]** The resulting logarithmic order bounds in degree 197 are:

| Layer length k | Previous bound | New bound |
|---:|---:|---:|
| 1 | 157 | 157 |
| 2 | 8848 | 8848 |
| 3 | 124708 | 107092 |
| 4 | 121209 | 17966 |
| 5 | 1 | 1 |
| 6 | 0 | 0 |
| Total | 254923 | 134064 |

**[CITED/COMPUTED]** The other inputs are the Beauvais-Feisthauer–Chatham–Chua stable sphere E2, products and d2 dataset, version 1.0.1, and Chang's Theorem 1(2) for Moore spectra in stems >=25. Moore E2 is computed from the h0 kernel/cokernel sequence. Its d2-complexes give an upper bound on Moore E3; unknown connecting maps can only decrease it. Checks include 14,398 d2-square columns and 16,223 d2-h0 commutations. Algebraic bounds are combined only in matching bidegrees; geometric Moore homotopy bounds are used on entire layers. W^1(1) requires Moore stem 196, so its bound uses the geometric computation rather than the older Moore E2 table, which stops at 195.

## A certified ordinary layer class at 2

**[COMPUTED]** In H^197(W^1(5)), the functional that extracts the coefficient of
\[
Sq^{128}Sq^{64}Sq^8Sq^4Sq^2
\]
annihilates A^+H^*(W^1(5)) and takes value 1 on the displayed word. Its degree is 128+64+8+4+2+(1-2*5)=197. The program independently checks the functional against 15,659 positive-operation columns. The ambient dimension is 3095 and the action rank is 3094. Thus it defines a nonzero, unique Ext^(0,197) class.

**[COMPUTED]** The complete target-diagonal upper bound in degree 197 is one class in filtration 0. In degree 196 the resolution bound permits classes only in filtration 1: filtrations 2,3,4 vanish, and the B-free cutoff excludes all higher filtrations. Therefore the class cannot support any Adams d_r, r>=2. It cannot be hit because its filtration is zero. Strong convergence gives pi_197(W^1(5))_(2)=Z/2, including its group order. This is ordinary stable homotopy of the layer, not just a periodic detector or an E2 candidate.

**[PROPOSED LEMMA 4 — proved conditional criterion]** A protected layer class gives ordinary sphere nonvanishing if the incoming tower boundary has image too small to kill it.

**[COMPUTED: proof and exact obstruction]** The layer fibre sequence gives
\[
\pi_{198}(W^1_4)\xrightarrow{\partial}\pi_{197}(W^1(5))
\longrightarrow\pi_{197}(W^1_5).
\]
The middle group is now certified Z/2. The length-6 layer has vanishing groups in degrees 196 and 197, so pi_197(W^1_5)=pi_197(W^1_6)=pi_200(S^3). If partial=0, the certified class injects into the sphere group. If partial is onto, this class is killed. This is one explicit remaining zero-versus-nonzero map. Its value is not known. Even if it survives, independence from the previously certified order-two summand must be checked before raising the rank lower bound.

## Prime 3: why c is at most 18, and what a lower bound needs

**[CITED]** Nervo, Proposition 3.3.2, with p=3,k=3, applies at stem 197: the endpoint is 312 and the exceptional degree is 154. It identifies pi_200(S^3)_(3) with pi_197(W^1_3). Proposition 1.3.1 supplies the Steenrod modules, and Example 1.3.3 identifies W^1(1)=Sigma^3(S/3).

**[COMPUTED]** The independently verified exact Adams E2 calculations are:

| Layer | Degree | Nonzero filtrations | Total dimension |
|---|---:|---|---:|
| W^1(2) | 196 | 5,6,9; dimensions 1,1,2 | 4 |
| W^1(2) | 197 | 4,5,8,9; dimension 1 each | 4 |
| W^1(3) | 196 and 197 | none | 0 |

**[COMPUTED]** For length 2, T=213 and F_12 is empty; for length 3, T=201 and F_3 is empty. Lemma 3 proves completeness through stems 201 and 198, respectively. The independent verifiers check 3638 and 1010 degreewise matrix identities, and 408 and 18 d-squared identities. There are also 824 independent comparisons with Nervo's explicit length-2 Steenrod-action formulas. Thus pi_197(W^1_3)=pi_197(W^1_2) in ordinary homotopy.

**[COMPUTED]** A new mod-3 Moore Adams–Novikov E2 computation in stem 194 has 14 classes: filtration counts are {6:2,10:2,14:4,18:1,26:3,34:1,38:1}. It uses the archived source snapshot of Belmont's p=3 fork of Wang's resolution software: `BPtab 256`, then `mr_BP_comod 256 66 mod_p`. This target uses F3 coefficients. In normalized BP cobar degree, t>=4s and t is divisible by 4; at t-s=194 this forces s<=62 and t<=256. The run covers all these bidegrees. Its low range agrees with independent parsing of published BP data in all 292 bidegrees through stem 118, comprising 423 classes, including beta_1 in Moore stem 10.

**[COMPUTED]** Write lambda(G)=log_3|G| and F=W^1(2). The actual long exact sequence gives
\[
c=\lambda\pi_{194}(S/3)+\lambda\pi_{197}F
-\lambda\operatorname{im}(\pi_{195}(S/3)\to\pi_{197}F)
-\lambda\operatorname{im}(\pi_{194}(S/3)\to\pi_{196}F).
\]
Consequently c<=14+4=18. It also gives the lower-bound criterion
\[
c\ge\max(0,\lambda\pi_{194}(S/3)-4).
\]
Thus five certified Moore survivors would force c>=1 regardless of the connecting maps. No five such survivors have been established.

**[COMPUTED]** The four length-2 Adams classes alone do not force nonvanishing. All can be paired with allowable differential slots: (197,4)->(196,6), (197,5)->(196,9), (198,4)->(197,8), and (198,7)->(197,9), with possible lengths 2,4,4,2. These are **possible slots, not claimed differentials**. Actual differentials, permanent-cycle detectors or connecting-map ranks remain necessary for a lower bound.

## Verification, corrections and remaining work

**[COMPUTED]** Every code change was followed by the Toda regressions at 3,5,7. The corrected numerical computations were regenerated after the resumed workspace omitted some newly generated files. The Moore output reproduced the same SHA256, d6e3c7cad84148eef160eaa502102b9193b218688f9df843553315194ae1a3a4. The new code and finite input/output data are archived with the notebook. These are reproducible computer-assisted computations, not proof-assistant formalizations.

**[COMPUTED]** The historical c<=24676 shortcut based on Miller Corollary 4.10 is withdrawn: that implementation erased a known beta_1 Moore class. Its old notebook reproduction cell is disabled. The present c<=18 does not use that shortcut. Claims c<=2 or c=0 are not certified.

**[COMPUTED]** Run `python structural_final_certificate.py` for the finite input and consistency checks; add `--full` to reconstruct the saved matrix verifications and bound calculations. To regenerate prefixes from scratch, run `python structural_two_prefix.py 3 100` and `python structural_two_prefix.py 4 120`. The resolution source snapshot and its build scripts regenerate the raw Moore ANSS data. The archive's manifest records input hashes.

**[CONJECTURAL / exactly what remains unproved]**

1. The value of the tower boundary into the new Z/2 layer class, and its independence from the existing sphere summand if it survives.
2. The Moore and length-2 Adams/Adams–Novikov differentials at 3, the two connecting-map images, and any positive lower bound for c.
3. Exact 2-primary layer homotopy and connecting maps, and the multiplication-by-2 extensions distinguishing a from b.
4. Exact a,b,c, a positive lower bound for b, and a second independent sphere summand. The existing certified lower bound remains a>=1.

**[CITED]** Primary sources:

- Nervo, Propositions 1.3.1 and 3.3.2, Theorem 1.2.11, Lemma 3.3.1: https://arxiv.org/html/2609.31269v1
- Arone–Mahowald, Theorem 3.17: https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/arone-mahowald.pdf
- Chang, Theorem 1(2): https://arxiv.org/pdf/2009.02834
- Beauvais-Feisthauer–Chatham–Chua dataset: https://doi.org/10.5281/zenodo.8021736
- Belmont/Wang source and old data: https://github.com/ebelmont/MinimalResolution/tree/Z_mod_3e40 and https://github.com/ebelmont/ANSS_data
- Mahowald, printed page 107 and Proposition 7.19, for the earlier split order-two sphere class: https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Mahowald-ImJ.pdf



# Appendix B. Early upper bounds and secondary Adams calculations



---

**Recovered source:** `pi200_c_bound_11_addendum.md`

# Research addendum: a tighter conditional bound on the 3-primary rank in π₂₀₀(S³)

**Result.** Subject to the supplied notebook's complete Moore-spectrum Adams–Novikov \(E_2\) ranks and its Goodwillie exact-sequence and layer computations,
\[
\boxed{1\le c\le 11}.
\]
The lower bound \(c\ge1\) remains conditional on the separate beta-family/nonvanishing argument in `pi200_c_nonvanishing_addendum.md`. The new work here proves **\(c\le11\)** under the explicit notebook hypotheses. The exact value of \(c\) is still unknown.

## Published theorem and exact constants

Burklund–Hahn–Senger, *On the boundaries of highly connected, almost closed manifolds*, *Acta Mathematica* **231** (2023), Theorem 12.2, Definition 11.2, and Proposition 11.6:

https://archive.intlpress.com/site/pub/files/_fulltext/journals/acta/2023/0231/0002/ACTA-2023-0231-0002-a001.pdf

For \(p=3\), the BP-synthetic sphere's *strong finite-page* vanishing line has slope \(1/23\), intercept \(331/23\), and torsion level 8. It implies, for any connective BP-nilpotent complete spectrum such as the mod-3 Moore spectrum \(M(3)\),
\[
E_{10}^{s,n+s}(M(3))=0\qquad\text{if }23s>n+331.
\]
This is a **finite-page** result; it is stronger here than merely an \(E_\infty\) vanishing bound. The 3-primary BP Adams–Novikov differential sparseness permits only \(d_5,d_9,d_{13},\ldots\), so every disappearance by \(E_{10}\) occurs via \(d_5\) or \(d_9\).

## Five forced high-filtration deaths in stem 194

The notebook's archived Moore ANSS \(E_2\) dimensions are:

| Adams–Novikov filtration \(s\) | \(6\) | \(10\) | \(14\) | \(18\) | \(26\) | \(34\) | \(38\) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Dimension | 2 | 2 | 4 | 1 | 3 | 1 | 1 |

All five classes with \(s=26,34,38\) disappear by \(E_{10}\), as \(23s>525\). Therefore \(\dim E_\infty(194)\le9\).

## Two more low-filtration deaths forced by adjacent stems

The same BHS theorem makes every \(E_{10}\) class in stems 191–193 and filtration \(s\ge23\) vanish.

* At bidegree **(stem 191, filtration 37)**, the archived \(E_2\) has precisely **one** class. It cannot support an outgoing \(d_5\) or \(d_9\): the corresponding bidegrees \((190,42)\) and \((190,46)\) are empty. Since it must disappear, it **must be hit** by a \(d_5\) from \((192,32)\), or a \(d_9\) from \((192,28)\). Each of these latter bidegrees is one-dimensional.
* At **(193,23)** there are two classes, and at **(193,27)** one. All three must disappear by \(E_{10}\). Their only possible outgoing differentials have targets \((192,28)\) or \((192,32)\). But the preceding bullet shows that at least **one** of those two target classes has to **be a source** of a differential into \((191,37)\); it cannot also be a target of a differential. Hence **at most one** of these three stem-193 classes can disappear by outgoing differentials.
* Therefore **at least two** of those three stem-193 classes must be **hit by incoming differentials from stem 194**. Degree and filtration constrain those sources to \((194,14)\) or \((194,18)\): via \(d_9\) to filtration 23, via \(d_5\) to filtration 23, or via \(d_9\) to filtration 27. These are below the vanishing line, so they are two *additional* independent cancellations, beyond the five already counted.

Thus at least seven of the 14 Moore \(E_2\) generators in stem 194 die, giving
\[
\log_3 |\pi_{194}(S/3)|\le \dim E_\infty^{*,194+*}(S/3)\le14-5-2=7.
\]
The notebook's layer bound \(\log_3|\pi_{197}W^1(2)|\le4\) and the long exact sequence imply
\[
\boxed{c\le7+4=11}.
\]

## What is and is not established

- The published vanishing theorem and the finite-dimensional degree argument are mathematical statements independent of guessed differentials.
- The *application* depends on correctness of the notebook's Moore ANSS \(E_2\) dataset and Goodwillie-stage identification. The script `pi200_c_BHS_certificate.py` checks the exact input dimensions and arithmetic, **not** the spectral sequence's construction or the theorem's hypotheses.
- A separate mixed-integer matching calculation found **two** as the minimum number of extra low-filtration stem-194 deaths when high-filtration vanishing is imposed on stems 184–204. Thus these constraints **alone** cannot force \(c\le10\); some new topological differential, product, or connecting map is needed.
- The exact value of \(c\) has **not** been determined.



---

**Recovered source:** `forced_differential_lemma_and_toda_audit_2026-11-17.md`

# Forced differentials in the 3-primary Moore BP-ANSS: finite-page vanishing audit

Date: November 17, 2026. **Research status:** New explicit differential consequences of the existing *conditional* archived BP-ANSS E2 chart and the stated BHS E10 vanishing line. **No new numerical bound on c has been proved.** This is not an independently verified construction of the Moore spectral sequence.

## Setup and assumptions

Let M=S/3, n=t-s denote stem, and s the BP Adams–Novikov filtration. Our archived Moore ANSS E2 chart is `upper/256_mod_p_BPAANSS_table.txt`; parse `[s-index]` as s, `deg=(n,a)` as stem n and ordinary Adams filtration a, and ignore lines marked `<-`. Mod-3 BP ANSS is sparse: before E10, possible differentials are d5,d9 only. Assume the Burklund–Hahn–Senger finite-page vanishing theorem applies with E10^{s,n+s}(M)=0 for 23s>n+331. This is an assumption taken from the archived research; check its hypotheses independently before publishing.

## LEMMA 1 — A forced exact d5 three-term complex

The archived chart gives these dimensions:

- E2 in (n,s)=(195,21) has dimension 2.
- E2 in (194,26) has dimension 3.
- E2 in (193,31) has dimension 1.
- Possible other d5/d9 inputs and outputs in the required slots vanish: (194,22), (195,17), (193,35), (192,36), (192,40) have E2 dimension 0.

All classes at (193,31) and (194,26) must disappear by E10 because they satisfy 23s>n+331. The unique class at (193,31) can neither support an outgoing d5/d9 nor be hit by a d9; therefore it is hit by a d5 from (194,26), rank=1. The 3-dimensional middle group has only one possible outgoing differential (rank1) and only one possible incoming differential, d5 from (195,21), of maximum rank2. All three middle classes must die; thus the latter has rank2. Hence the E5 three-term complex is exact at the middle:

   F3^2 --d5 rank2--> F3^3 --d5 rank1--> F3.

The two differentials are **actual nonzero d5's conditional on the complete E2 data and vanishing theorem**, not merely bidegree-compatible conjectures.

## LEMMA 2 — A second forced d5 in stem194

The unique high class at (193,39) must disappear by E10. It has no outgoing d5/d9 target; its only incoming option is (194,34) via d5: the d9 source (194,30) is absent. Therefore

   d5: E5^{34,228}(M) -> E5^{39,232}(M)

has rank exactly1. Hence all three (194,26) classes and the one (194,34) class die already on E6. The fifth high class at (194,38) must die by E10, but no new below-line cancellation is thereby forced.

## LEMMA 3 — A specific forced nonzero d9

The high classes (193,23) (dimension2) and (193,27) (dimension1) must all vanish by E10. Their outgoing differential targets are restricted to (192,28) and (192,32), each dimension1; (192,36) is absent. The high class (191,37) is one-dimensional, must vanish, and cannot support an outgoing differential because (190,42),(190,46) are absent. It must therefore receive a d5 from (192,32) or a d9 from (192,28). This uses one of the at-most-two outgoing target slots from (193,23/27), so at most one high class in stem193 can die via an outgoing differential to stem192. Thus at least two must be hit from stem194. The sole (194,18) generator can kill at most one; the other must come from (194,14), specifically by d9 to (193,23) (the other potential d5 target (193,19) is not among the forced high classes). Consequently

   rank d9:E9^{14,208}(M)->E9^{23,216}(M) >=1.

This **identifies the page and bidegree of a nonzero differential**, but it is one of the 2 already forced low-filtration deaths counted in the archived c<=11 proof.

## New conjectural product lever — Toda d5

The published sphere differential d5(beta_{3/3})=alpha1 beta1^3, if transferred by the sphere module Leibniz rule, suggests the degree-correct candidate d5:

   (stem194,s14) -> (stem193,s19).

Take z in Moore E2 (stem160,s12), a 2-dimensional F3-vector space. In the archived basis its elements have algebraic Novikov filtration q=a-s:

   v3[12-6]: q=1;
   v1 v2^6[12-0]: q=7.

The target Moore E2 (stem193,s19) is 2-dimensional with q=2,3. Under the usual multiplicative algebraic Novikov filtration, multiplication by the sphere factor alpha1 beta1^3, q=0, cannot map the q=7 source to a target of smaller filtration. Thus **only the q=1 source has possible nonzero leading products into these two target coordinates.** The core uncomputed coefficient vector is 1x2:

   (alpha1 beta1^3)*v3[12-6] = a*v2^2[19-8] + b*v2^3[19-6] (on the relevant associated graded), a,b∈F3.

Neither a nor b was computed. Moreover, to deduce d5(beta_{3/3}z)=(alpha1 beta1^3)z, one must account for beta_{3/3} d5(z) and verify the source survives to E5 and the product actually survives to the target E5. Simply finding coefficient support in E2 is not a differential certificate. In particular, **do not assert c<=10 from this conditional mechanism**.

## Matching-model sensitivity results

The LP relaxation simultaneously enforces possible d5,d9 arrows, one source/target usage per E2 basis class, and required elimination of all above-line E10 classes in a large bidegree window. Minimum number of **low-filtration** stem194 deaths:

- Unconditional within archived constraints: 2 -> m<=14-5-2=7, c<=11.
- Also impose the forced d9 from (194,14) to (193,23): still 2; no new bound.
- If **additionally** nonzero d5 from (194,14) to (193,19): 3 -> m<=6, c<=10, but no such differential is proved.
- If **additionally** nonzero d5 from (194,6) to (193,11): 3 -> m<=6, c<=10, but unproved.
- If **additionally** nonzero incoming d5 from (195,9) to (194,14): 3 -> m<=6, c<=10, but unproved.

The LP is a degree-based *necessary-conditions* relaxation, not a realization of topological differential matrices; any forced rank in the relaxation is also forced under the stated spectral-sequence assumptions. Its feasibility does not establish an actual consistent spectral sequence.

## Reproduce and verify

- `forced_arrows_lemma.py`: inspect forced rank lower bounds globally via `scipy.optimize.linprog`, list nine forced arrows near stems190–197.
- `forced_d9_certificate_2026-11-17.py`: compact, direct rank/degree proof of the stem194 d9.
- `conditioned_low_rank_2026-11-17.py`: audit which additional conjectural arrows actually improve bound.
- `toda_product_filter_audit.py`: parse q filtration of small multiplicative target.

Published source for Toda differential: Belmont–Shimomura, *Beta families arising from a v_2^9 self map on S/(3,v_1^8)*, https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/belmont-shimo.pdf ; the original Toda d5 is also documented in contemporary sphere beta-family literature. BHS: Burklund, Hahn, Senger, *On the boundaries of highly connected, almost closed manifolds*, Acta Mathematica 231 (2023). All bibliographic input should be re-checked in publication-level verification.

## Final outcome

We have explicit conditionally forced differential **ranks**, including a rank-two d5 and a specified nonzero d9, but these are exactly within the previously counted cancellations. No provable numerical improvement over the **conditional** 2<=c<=11 interval resulted.



---

**Recovered source:** `pi200_c_secondary_audit_2026-11-16.md`

# Independent resolution audit: the unresolved 3-primary Adams differential for W¹(2)

**Research status, 16 November 2026.** The exact value of the remaining Adams `d₂` has **not** been obtained. No new bound on the rank `c` in `π₂₀₀(S³)` is claimed. The new calculations below *do* establish completeness of the primary Adams chart in the relevant stems and, separately, an exact auxiliary homotopy group, conditional on the archived input minimal Steenrod resolutions and their identification with `H*W¹(2)`.

## 1. The single coefficient that remains unknown

At `p=3`, let `F=W¹(2)`, Nervo's layer spectrum. The saved resolution has one generator

- `e_(7,42)` in filtration 7 and internal degree 205, detecting `v∈E₂^(7,205)` (stem 198);
- `e_(9,25)` in filtration 9 and internal degree 206, detecting `z∈E₂^(9,206)` (stem 197).

The unresolved topological differential is `d₂(v)=λ z` for `λ∈F₃`. In the Baues–Jibladze **secondary** free resolution, the coefficient `λ` is (up to the usual choice of normalized generators) the constant coefficient of `e_(7,42)` in the secondary degree-`−1` correction `δ(e_(9,25))`. This is not a coefficient present in the ordinary differential `d`.

The archived ordinary resolution contains

```
d(e_(7,42)) = P^6 e_(6,33) - P^11 P^2 e_(6,22)
              - (P^9 P^3 + P^12)e_(6,26).
```

This equation is an ordinary Steenrod relation. It does **not** determine the secondary correction `δ`. Computing `δ(e_(9,25))` requires a lift of the Steenrod resolution to the secondary Steenrod pair algebra and the secondary cohomology module `H^(2)F`, or an equivalent topological attaching-map calculation. Nervo gives a cofiber description of `F` but not the required explicit secondary correction in this bidegree. Baues–Jibladze's general theorem identifies the Adams E₃-term with secondary Ext, and justifies precisely this missing datum.

## 2. New independent high-filtration completeness audit

The archived 3-primary minimal ordinary Steenrod resolution was constructed through internal degree 226, filtration 11. We extended it *in homological filtration*, maintaining the same exact linear algebra over F₃, without changing the earlier generators.

Filtration 12 has **exactly six minimal generators** through degree 226, at internal degrees

```
216, 217, 218, 219, 225, 226.
```

Filtration 13 has no minimal generators through internal degree 226. In a minimal resolution of a bounded-below module over the connected graded Steenrod algebra, every successive minimal generator has strictly greater degree than the lowest generator at the previous filtration (differentials use positive-degree Steenrod operations). Thus all generators at filtration `s≥13`, if any, have degree at least `227+(s−13)`.

In particular, there can be **no generators of stem 197**, where internal degree would equal `197+s`, in any filtration `s≥12`. Nor can there be additional generators of stems 196 or 198 in these filtrations. Consequently, the archived chart in stem 197 is complete, rather than merely truncated:

| `(s,t)` | `dim E₂` |
|---|---:|
| `(4,201)` | 1 |
| `(5,202)` | 1 |
| `(8,205)` | 1 |
| `(9,206)` | 1 |
| all other `(s,s+197)` | 0 |

The potential Adams `d₂` touching these terms are unchanged. The previous conditional Leibniz result says `d₂:(4,201)→(6,202)` vanishes; the remaining candidate is `(7,205)→(9,206)`. Hence `dim E₃` in stem 197 is **either 3 or 4**; the value depends on `λ`.

## 3. New auxiliary group determined from Adams survival

The complete archived `E₂`-chart in **stem 209** consists of exactly two one-dimensional terms:

```
E₂^(8,217)(F) = F₃{a},
E₂^(10,219)(F) = F₃{b}.
```

No other filtration occurs, by the same generator-degree audit above (at filtration 12 the required internal degree 221 is absent).

The archived exact Yoneda chain maps show that, for `v∈E₂^(7,205)` and the sphere class `h₁∈E₂^(1,12)`:

```
v*h₁ = a ≠ 0,
z*h₁ = 0,
v*(E₂^(3,13)(S⁰)) = 0.
```

Because `d₂(h₁)∈E₂^(3,13)(S⁰)`, the **topological** Leibniz rule gives `d₂(a)=d₂(v)h₁ ±v d₂(h₁)=0`, whatever `λ` is. No incoming `d₂` to `a` exists, and all incoming/outgoing `d_r` for `r≥3` have zero E₂ target/source by degree. Similarly, `b` has neither an incoming nor an outgoing `d_r` for any `r≥2`.

Thus **both** classes are permanent cycles, so

```
dim_F₃ E∞^( *, *+209)(F) = 2.
```

Nervo's discussion of the Cohen–Moore–Neisendorfer exponent theorem implies 3-exponent for the layer; therefore, assuming the archived Ext and convergence inputs,

```
π₂₀₉(W¹(2))_(3) ≅ (Z/3)^2.
```

This is a new *auxiliary* result; it does **not** increase the lower bound on `c` in `π₂₀₀(S³)`.

## 4. What actually advances c, and what does not

Our currently advertised interval **2≤c≤11** remains *conditional on the other earlier notebook and stable-product inputs*. The new filtration audit makes the layer's E₂ count more secure, but does not change the homotopy rank. Even if `λ` were computed nonzero, the resulting improvement `c≤10` would still depend on the previously archived Goodwillie/Moore identifications and the Moore Adams–Novikov E₂ data.

For a decisive next step, the precise computational deliverable is:

> Construct a secondary resolution for the realized spectrum `F=W¹(2)` at the prime 3, and evaluate the scalar `coeff_(e_(7,42)) δ(e_(9,25)) ∈ F₃`. Give its value `0,1,2` with a check of the secondary chain identities.

Without the secondary nullhomotopies/module structure, rerunning additional *ordinary* Yoneda products cannot reliably decide this coefficient.

## Sources

- M. Nervo, *An abelian model for the Goodwillie tower of the circle* (2026), Example 1.3.13 and §1.3.2, https://arxiv.org/html/2609.31269v1.
- H.-J. Baues and M. Jibladze, *Computation of the E₃-term of the Adams spectral sequence*, Theorem 6.1 and Definition 3.4, https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/baujib2.pdf.
- Archived exact primary Steenrod and Yoneda computations supplied as input; SHA-256 of `structural_resolution_p3_k2_T226.json`: `f6b6118825b5a66db7aa7f62b8b9a82ce6b1fc863d4d3329eaeb216608a313b4`.



---

**Recovered source:** `pi200_W2_d2_result.md`

# The Adams d₂ on the filtration-4 class in stem 197 of W¹(2)

**Date:** November 16, 2026. **Prime:** 3. **Status:** Computer-assisted algebraic certificate plus a general topological Leibniz argument. This result depends on the correctness and completeness of the archived mod-3 minimal Steenrod resolutions. It does **not** establish the desired improvement `c <= 10`.

## Claim

Let `F = W¹(2)` be the second Goodwillie layer of the fiber of double suspension, localized at 3, and let

    x ∈ E₂^{4,201}(F) ≅ F₃,
    y ∈ E₂^{6,202}(F) ≅ F₃.

Then, conditional on the archived resolution of `H^*F`, **the topological Adams differential is**

    d₂(x) = 0.

Consequently the previously proposed differential `d₂(x) = λ y` has `λ=0`, not `λ≠0`. The numerical bound `2 <= c <= 11` is unchanged.

## Rigorous mechanism

Let

    u ∈ Ext_A^{2,181}(H^*F,F₃)   (stem 179),
    g₀∈ Ext_A^{2,20}(F₃,F₃)     (stem 18),
    q ∈ Ext_A^{4,21}(F₃,F₃)     (stem 17).

The relevant sphere Ext bidegrees are one-dimensional. A chain-map lift using the archived minimal resolutions gives the **primary Yoneda products**

    u·g₀ = 2x  in Ext_A^{4,201}(H^*F,F₃),
    u·q  = 0   in Ext_A^{6,202}(H^*F,F₃).

The first product is nonzero, and the second is exactly zero. Moreover,

    Ext_A^{4,182}(H^*F,F₃) = 0,

so the *topological* Adams differential on `u` has zero target:

    d₂(u) = 0.

For degree reasons, the topological sphere differential `d₂(g₀)` lies in the one-dimensional vector space spanned by `q` (its actual coefficient is immaterial). The Adams spectral sequence of `F` is a module over the Adams spectral sequence of the sphere, with `d₂` satisfying the Leibniz rule. Thus

    2d₂(x) = d₂(u·g₀) = d₂(u)·g₀ ± u·d₂(g₀) = 0.

Because 2 is a unit in F₃, `d₂(x)=0`. This is a determination of a **topological** Adams differential using topological naturality and multiplicativity, not a declaration that an algebraic `E₂` differential is zero.

## Machine certificate

The archive computes the following products by lifting a map of free Steenrod resolutions and reading the augmentation coordinate. All generator IDs below are **zero-based** and refer to the archived JSON ordering:

- In `F`: `u = level2 generator34 (t=181)`, `x=level4 generator55 (t=201)`, `y=level6 generator45 (t=202)`.
- In the sphere: `g0=level2 generator4 (t=20)`, `q=level4 generator2 (t=21)`.
- The lift to sphere resolution level2 at the `x` generator is `2·generator4`, yielding `u·g0=2x`.
- The lift to sphere resolution level4 at the `y` generator is zero, yielding `u·q=0`.
- Independently, direct degree inspection gives the vanishing of `Ext_F^{4,182}`.

`pi200_W2_d2_zero_certificate.py` recomputes those assertions using `ext_module_action_generic.py`. A separately written calculator, `test_product18.py` and `test_product_g0_target.py`, agrees.

Archived input SHA256 hashes:

    structural_resolution_p3_k2.json:
    abd3f90bf8a879c6eaef65791ee5d899fdabbd9a98144b4f38dae5a4567b2aa8

    structural_resolution_p3_k0.json:
    4b2b4b329d240a4f60d1500aa8f72f7cb6a113a4289dc96c3584340ef9d18362

To run (with Python 3):

    python pi200_W2_d2_zero_certificate.py

## What remains for c<=10

In stem 197, the `E₂`-classes lie at filtrations 4, 5, 8, and 9. The outgoing `d₂` on the filtration-4 generator vanishes by the argument above; other outgoing `d₂` targets are zero by bidegree. The only potential **incoming** `d₂` killing a stem-197 class is

    d₂: E₂^{7,205}(F) [stem198] -> E₂^{9,206}(F) [stem197].

Both these groups are one-dimensional, but the scalar is uncomputed. If this map is nonzero, it reduces the conditional bound `r=log₃|π₁₉₇ F|` from `r<=4` to `r<=3`, hence `c<=10` under the previously assumed Moore and Goodwillie estimates. Other possible higher differentials can also reduce `r`, but are not computed here.

**Limitations:** The finite Steenrod-module resolutions themselves are archived computational inputs, not a proof-assistant verification. The argument applies to the specified identification of those modules with the actual spectrum `W¹(2)` from Nervo, *An abelian model for the Goodwillie tower of the circle*, Example 1.3.4. The Yoneda products are rigorously calculated *within the saved resolution*; independent topological validation of the resolution remains a separate obligation. We do not claim any nonzero differential or an improved numerical bound in this report.

## Sources

- Marco Nervo, *An abelian model for the Goodwillie tower of the circle* (2026), Proposition 1.3.1 and Examples 1.3.4, 1.3.13, https://arxiv.org/html/2609.31269v1 .
- Bruner and Rognes, *The Adams spectral sequence for the image-of-J spectrum*, for structural comparison on cofiber sequences, https://arxiv.org/html/2105.02601 .
- Baues and Jibladze, *Secondary derived functors and the Adams spectral sequence* (Topology 45, 2006), secondary Ext context. These references do not independently supply the computed numerical Yoneda coefficients.



---

**Recovered source:** `pi200_W2_remaining_d2_report.md`

# Research audit: the remaining Adams \(d_2\) of \(W^1(2)\) in stem 197

**Date:** 16 November 2026. **Prime:** 3. **Status:** Verified finite-range *primary* Ext product calculations; the *topological* differential remains unknown. **There is no newly certified improvement of \(c\le 11\).**

## Mathematical target

Write \(F=W^1(2)\) for Nervo's second Goodwillie layer of the fiber of double suspension, and use the standard Adams bidegree convention \(E_2^{s,t}=\operatorname{Ext}_{\mathcal A}^{s,t}(H^*F,\mathbb F_3)\).

The archived free resolutions give one-dimensional classes

\[
 v\in E_2^{7,205}(F), \qquad z\in E_2^{9,206}(F).
\]

These are the two endpoints of the remaining possible Adams differential into stem 197:

\[
 d_2(v)=\lambda z,\qquad \lambda\in\mathbb F_3.
\]

The previous conditional topological computation established \(d_2:E_2^{4,201}(F)\to E_2^{6,202}(F)\) is **zero**, assuming the archived resolutions are correct. A nonzero \(\lambda\) here would force \(\dim E_\infty^{*,197}(F)\le 3\), hence the previous conditional argument would give \(c\le 10\). No such nonzero coefficient is established here.

## New finite calculations

The \(F\) resolution file has the generator for \(v\) at level 7, index 42 (0-indexed), degree 205. The target \(z\) is level 9, index 25, degree 206. The sphere's archived resolution only includes filtrations through 7 and internal degrees through 86.

1. Enumerating all *available* decompositions of \(v\) into a product of a positive-filtration \(F\) class with a positive-filtration sphere class gives **30 basis-level product coefficients**. All 30 are zero. This proves absence of these factors **within the saved truncation only**; it does not establish global indecomposability because sphere classes of larger internal degree and higher filtration were not computed.

2. The analogous scan for \(z\) gives **43 available basis-level product coefficients**, exactly 3 of which are nonzero. These include the particularly simple relation

\[
 \boxed{z=w h_1,\qquad w\in E_2^{8,194}(F),\quad h_1\in E_2^{1,12}(S^0).}
\]

The other two products, with nonzero coefficients \(2\in\mathbb F_3\), are

\[
 E_2^{7,170}(F)\cdot E_2^{2,36}(S^0)\to E_2^{9,206}(F),
\]
\[
 E_2^{6,146}(F)\cdot E_2^{3,60}(S^0)\to E_2^{9,206}(F).
\]

These three are *all the nonzero products encountered in the truncated data*, not necessarily all nonzero sphere-module products.

3. The source generator has a short minimal-resolution differential, written using \(e_{s,i}\) for level \(s\), zero-based generator \(i\), and interpreting coefficient 2 as \(-1\) mod 3:

\[
 \partial e_{7,42}=P^6e_{6,33}-P^{11}P^2e_{6,22}-(P^9P^3+P^{12})e_{6,26}.
\]

This explicit syzygy is a manageable starting point for a *secondary* Steenrod calculation. But the ordinary free-resolution differential alone cannot supply the required secondary nullhomotopies or their degree-one correction; treating its coefficients as the topological Adams \(d_2\) would be invalid.

## Next mathematically decisive calculation

Resolve the displayed syzygy in the **secondary** Steenrod algebra for \(F\), carrying the actual topological realization of Nervo's cofiber

\[
 \mathbb S^{14}/3\longrightarrow\Sigma^{-1}S^5(1)\{3\}\longrightarrow W^1(2).
\]

The secondary obstruction projects onto the 1-dimensional target generated by \(z\), giving \(\lambda\in\mathbb F_3\). One can equivalently attempt to show via a map of spectra that \(z=wh_1\) survives to \(E_3\); that would force \(\lambda=0\). **Neither topological argument has been completed.**

## Reproducibility and limitations

The bundled script `pi200_W2_remaining_d2_certificate.py` independently enumerates the 30 and 43 products and verifies the three nonzero coefficients, reading the exact archived resolutions with SHA-256 digests

- F: `abd3f90bf8a879c6eaef65791ee5d899fdabbd9a98144b4f38dae5a4567b2aa8`
- Sphere: `4b2b4b329d240a4f60d1500aa8f72f7cb6a113a4289dc96c3584340ef9d18362`

Run `python pi200_W2_remaining_d2_certificate.py` from the directory containing the bundled files; outputs `pi200_W2_remaining_d2_certificate.json`. This is a conditional machine-assisted primary Ext verification, **not** a topological \(d_2\) certificate. The underlying module identification and the completeness of the archived minimal resolutions remain assumptions for this calculation.

## Literature

- Marco Nervo, *An abelian model for the Goodwillie tower of the circle* (2026), Proposition 1.3.1 and Examples 1.3.4 and 1.3.13: https://arxiv.org/html/2609.31269v1
- H.-J. Baues and M. Jibladze, *Computation of the E3-term of the Adams spectral sequence* (2004): https://arxiv.org/abs/math/0407045
- Previous proof attempt: `pi200_W2_d2_result.md` (earlier result \(d_2(E_2^{4,201})=0\)).



---

**Recovered source:** `pi200_W2_d2_followup_2026-11-16.md`

# Continuation of the unresolved Adams d₂ for W¹(2) at p=3

**Research status:** New, independently repeated *ordinary* Ext-module calculations and a conditional nonzero **topological E₃-class**. The coefficient λ of d₂(v)=λz is **not determined**. The previous conditional range **2 ≤ c ≤ 11** remains unchanged.

Let F=W¹(2), the **layer**, not the Goodwillie stage, and use Adams bidegrees (s,t). The unresolved arrow is

    d₂: E₂^{7,205}(F) = F₃{v} -> E₂^{9,206}(F) = F₃{z}.

The previous computation conditionally found that the other relevant Adams d₂, from E₂^{4,201}(F) to E₂^{6,202}(F), is zero.

## Extension of the archived finite resolution

The archived F minimal mod-3 Steenrod resolution stopped at internal degree 213. I extended the **same exact kernel/image linear algebra** through internal degree **226** and Adams filtration **11**, preserving and asserting every saved original generator and differential through degree 213. Each newly found generator is checked to have zero composite differential and to be minimal; exactness is checked in each of the new bidegrees. This calculates ordinary Steenrod Ext only, *not* secondary operations.

Additional Ext dimensions:

- E₂^{8,217}(F)=F₃{a} (stem 209);
- E₂^{10,218}(F)=F₃{b} (stem 208);
- E₂^{6,216}(F)=0 (stem 210);
- E₂^{9,225}(F)=0 (stem 216);
- E₂^{11,226}(F)=F₃ (stem 215).

## New affirmative result: a class surviving to E₃ in stem 209

Let h₁ ∈ E₂^{1,12}(S⁰) be the sphere Ext class in stem 11. Direct exact chain-map lifting gives:

    v h₁ = a ≠ 0    in E₂^{8,217}(F);
    z h₁ = 0       in E₂^{10,218}(F).

The unique possible target of the sphere d₂(h₁) lies in E₂^{3,13}(S⁰). A third chain-map computation gives

    v · E₂^{3,13}(S⁰) = 0   in E₂^{10,218}(F).

Therefore the **topological Adams Leibniz rule** implies, for either λ ∈ F₃,

    d₂(a) = d₂(vh₁) = d₂(v) h₁ ± v d₂(h₁) = λ zh₁ ± 0 = 0.

There is no incoming d₂ from E₂^{6,216}(F), which is zero. Since a was already nonzero on E₂, it determines a **nonzero E₃ class in bidegree (8,217)**, conditional on the correctness of the archived F spectrum and its module resolution. This does **not** mean it is a permanent cycle or a class in π₂₀₉(F), and it does not improve c.

## New negative result: the g₀ route cannot solve λ

Let g₀ ∈ E₂^{2,20}(S⁰) (sphere stem 18), and let q span E₂^{4,21}(S⁰), the possible target of d₂(g₀). On the extended resolution:

    vg₀=0  (since E₂^{9,225}(F)=0),
    zg₀=0  (verified Yoneda coefficient zero in E₂^{11,226}(F)),
    vq=0   (verified Yoneda coefficient zero in E₂^{11,226}(F)).

Applying Leibniz to vg₀=0 gives 0=λ(zg₀)±v d₂(g₀)=0, so the equation **cannot constrain λ**. Even knowing that the sphere differential on g₀ is nonzero cannot change this conclusion.

More generally, I scanned all sphere Ext generators in filtrations 1 and 2 and internal degrees at most 20. Their products with z vanish in every degree computed. The **only nonzero product with v** in this tested range is v h₁. This is a *bounded-range* statement, not an assertion about all higher sphere classes.

## An improvement to the completeness of the earlier factorization audit

The earlier 30-term product scan was not exhaustive because the archived sphere resolution only reached internal degree 86. I independently inspected every possible sphere **filtration-one** generator at p=3 whose degree can contribute to v: the Bockstein a₀ and P^{3^j} giving h₀,h₁,h₂,h₃. The first has no source; h₀ has a source but coefficient 0; the rest have no source. Thus **v has no factor from a positive-filtration-one sphere Ext class**, relative to the saved F resolution. This stronger result does not depend on the truncation of the sphere resolution at 86.

## What is and isn't proved

**Proved conditionally from the finite primary data + Adams Leibniz:** v h₁ determines a nonzero E₃ class in stem 209; the obvious h₁ and g₀ constraints provide no equation fixing λ; no degree-compatible sphere Ext¹-factor of v exists.

**Not proved:** either value of d₂(v), survival of v, z, or a to E∞, a new numerical bound on r=log₃|π₁₉₇(F)|, or a new bound on c. The numerical range remains **2 ≤ c ≤ 11 conditional**, and the missing input is **secondary Steenrod cohomology / a topological attaching-map invariant** determining the coefficient of z in the secondary lift of the generator (7,205).

Relevant references: Marco Nervo, *An abelian model for the Goodwillie tower of the circle*, Example 1.3.13 and Proposition 1.3.1 (https://arxiv.org/html/2609.31269v1); H.-J. Baues and M. Jibladze, *Computation of the E₃-term of the Adams spectral sequence* (https://arxiv.org/abs/math/0407045).

## Verification package

In the associated zip archive:

- `extend_resolution_213_to_226.py`: repeats exact minimal resolution from degree 214 to 226 and filtration 11;
- `pi200_W2_d2_extended_checks.py`: computes the h₁/g₀/q Yoneda coefficients and tests that all old generator indices are unchanged;
- `scan_low_sphere_action_on_vz.py`: enumerates all sphere Ext products at filtration 1 and 2 with internal degree ≤20;
- input archives `structural_resolution_p3_k2.json`, `structural_resolution_p3_k0.json`, extended `structural_resolution_p3_k2_T226.json`;
- support modules, JSON output and SHA-256 hashes.

All outputs are arithmetic over F₃. No software in this package pretends to compute a secondary differential coefficient without the extra topological data.



# Appendix C. Lower-bound attempts, products and attaching maps



---

**Recovered source:** `pi200_c_nonvanishing_addendum.md`

# A nonvanishing criterion for the 3-primary part of π₂₀₀(S³)

**Status:** New deduction from published beta-family results and the saved finite Adams resolution in `pi200_S3_research (4).ipynb`. The computation of the resolution was not independently reconstructed in this pass; the saved matrix certificate is checked by hash. This is therefore a **conditional computer-assisted lower bound**, not a fully independently certified calculation.

Let M=S/3 and F=W¹(2). In Nervo's notation the second Goodwillie stage has a fiber sequence of based spaces

    W¹_2 → Ω^∞Σ³M → Ω^∞ΣF.

This defines a homomorphism on homotopy groups ∂:π₁₉₄M→π₁₉₆F.

## Lemma (precomposition, without any infinite-loop hypothesis)

For a based map f:X→Y, any α∈π_k^S, and any u∈π_n X with n large enough to realize α as a map S^{n+k}→S^n, one has

    f_*(u∘α)=f_*(u)∘α.

This is the strict associativity of composition of maps of spaces. It does **not** require f to be a map of spectra or to preserve stable Adams filtration.

Under the infinite-loop adjunctions for the domain and codomain, the usual action of π_*^S on π_*M and π_*F is given by this precomposition. Therefore ∂(y β₁⁴)=(∂y)β₁⁴ for y∈π₁₅₄M, where the degrees of ∂y and β₁⁴ are 156 and 40.

## Finite filtration calculation

The saved minimal mod-3 Steenrod resolution for F, complete through stem 201, gives:

* Ext in stem 156: dimension one at s=7 and one at s=9, and zero otherwise.
* Ext in stem 196: dimension one at s=5, one at s=6, two at s=9, and zero otherwise.

This means every homotopy class in π₁₅₆F has ordinary Adams filtration ≥7, while F^10_Adams π₁₉₆F=0. Since β₁ is detected in ordinary Adams filtration 2, β₁⁴ has filtration ≥8. Multiplicativity of the stable Adams filtration then forces

    (π₁₅₆F)·β₁⁴ ⊂ F^15_Adams π₁₉₆F = 0.

Hence **∂ annihilates the entire subgroup (π₁₅₄M)β₁⁴**.

## An actual nonzero class in that subgroup

Set y=i_*(β₁₀)∈π₁₅₄M and x=i_*(β₁₀ β₁⁴)∈π₁₉₄M. The product β₁₀β₁⁴ is nonzero by Shimomura (2000), and independently by Davies (2025). Shimomura–Wang's decomposition of π_*(L₂S) contains the β₁₀β₁⁴ class in a direct ℤ/3 summand in stem 194. Therefore the class is not a triple in π₁₉₄S: if x=3z, its L₂ image would be divisible by 3 within a direct ℤ/3 summand. The cofiber long exact sequence of S --3→S→M then shows x≠0 in π₁₉₄M.

The previous lemma gives ∂x=0, so x lifts nontrivially to π₁₉₇W¹_2. The saved resolution of W¹(3) has zero stable homotopy in degrees 196 and 197, so π₁₉₇W¹_2≅π₁₉₇W¹_3. Nervo, Proposition 3.3.2, identifies π₁₉₇W¹_3 with π₂₀₀(S³)_(3), since 197 is in range and not the exceptional stem.

Under these inputs, π₂₀₀(S³)_(3)≠0, giving **c≥1**.

## Additional annihilation result

The same argument gives ∂((π₁₄₄M)β₁⁵)=0. Indeed, β₁⁵ has ordinary Adams filtration at least 10, whereas F^10 π₁₉₆F=0. The saved resolution additionally gives nonzero Ext for π₁₄₆F only in filtrations 3,3,4,6, making the product filtration at least 13. Thus **any** nonzero Moore class in the β₁⁵-image would also survive into the Goodwillie stage. No second independent such class was identified in this pass.

There is also a targeted upper-bound computation worth doing: the length-two Ext chart has a source in stem 182, filtration 3, and a potential class in stem 197, filtration 4. If the latter is a product with the ordinary mod-3 Adams class in stem 15, filtration 1, then the classical nonzero d₂ of that stem-15 class could induce the proposed (197,4)→(196,6) differential. This requires *both* Yoneda products to be computed nontrivially. No such computation was performed, so this does not yet prove c≤15.

## Remaining checks and limitations

* The stored resolution's SHA256 is `abd3f90bf8a879c6eaef65791ee5d899fdabbd9a98144b4f38dae5a4567b2aa8`, matching the saved independent verification record. The supplied short script reproduces the degree and filtration inequalities. It does not rerun all 3638 original matrix rank checks.
* This does not prove c≥2. To do so by the same method, one could find two independent nonzero classes in the image of multiplication by β₁⁴:π₁₅₄M→π₁₉₄M (or from another high-filtration stable product annihilating the connecting target).
* This does not change the previous conditional upper bound c≤16; determining connecting-map ranks or additional Adams differentials is still needed.

## Sources

* Nervo, *An abelian model for the Goodwillie tower of the circle*, arXiv:2609.31269v1, Remark 1.3.5 and Proposition 3.3.2: https://arxiv.org/html/2609.31269v1
* Shimomura, *On the action of β₁ in the stable homotopy of spheres at the prime 3* (2000).
* Shimomura and Wang, *The homotopy groups π_*(L₂S⁰) at the prime 3*, Topology 41 (2002): https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/shimo-wang2.pdf
* Davies, *Revisiting the β₁-action on the 3-primary stable homotopy groups of spheres* (2025): https://arxiv.org/abs/2511.02324



---

**Recovered source:** `pi200_cge3_independence_report.md`

# Conditional three-generator test for pi_200(S^3) at the prime 3

**Status (17 November 2026): no proof of c>=3.** This note isolates a precise sufficient condition and confirms the available primary Ext calculation. The currently advertised interval 2<=c<=11 is conditional on earlier archived computational inputs.

Put M=S/3 and F=W^1(2). From the second Goodwillie-stage exact sequence, the size of pi_200(S^3)_(3) is at least the F_3-rank of
K=ker(partial_G:pi_194 M -> pi_196 F).

## A sufficient condition requiring *no new Goodwillie differential*

Let
X=beta_10 beta_1^4, Y=(beta_{6/3})^2 beta_1^3 in pi_194^S,
and E=alpha_1 beta_11 beta_1^2 in pi_193^S.
Their degree formulas are 154+4*10=194, 2*82+3*10=194, and 3+170+2*10=193.
Davies, Theorem A/C (arXiv:2511.02324v1), proves all three are nonzero. Their nonvanishing alone does NOT imply independence modulo 3.

Write q:pi_194^S -> pi_194M for bottom-cell inclusion, and delta:pi_194M -> pi_193^S for the Moore boundary. There is an exact sequence
0 -> pi_194^S/3 -> pi_194M -> pi_193^S[3] -> 0.

Our earlier conditional calculations give partial_G(qX)=0, and, by the new chain-level computation reproduced in the companion archive,
partial_G(qY)=0.
To see the latter: qY=q((beta_{6/3})^2) beta_1^3, so naturality of the based Goodwillie map under stable precomposition yields
partial_G(qY)=partial_G(q((beta_{6/3})^2)) beta_1^3.
The input lies in pi_166 F; in the archived ordinary Adams chart its lowest filtration is 3. Since beta_1^3 has filtration at least 6 and target pi_196 F has filtration at most 9, the only possible associated graded product is
Ext_F^(3,169) --beta_1^3--> Ext_F^(9,205) (dimension 1 to 2).
The explicit chain lift computes (0,0). Any hidden correction would have filtration >=10, where the target Ext vanishes. Thus the whole homotopy product vanishes, conditional on the archive and its convergence.

As established in the earlier lower-bound note, there is a Moore lift w of alpha_1 beta_11 beta_1^2 with delta(w)=E !=0 and partial_G(w)=0.

### Conditional lemma
**If X and Y give linearly independent classes in pi_194^S/3 pi_194^S, then c>=3.**

Proof: The exact Moore cofiber sequence makes qX and qY independent in pi_194 M. They belong to K by the calculations above, and delta(qX)=delta(qY)=0. But delta(w)=E !=0. Hence qX,qY,w are independent in K, so K has F_3-rank at least 3; surjection from the relevant Goodwillie stage onto K gives c>=3, under the previous stage identification. QED (conditional on stated input).

## Why this is not already a proof

Davies proves X and Y nonzero, but does not establish that their residue classes in pi_194^S/3 are independent. In principle Y could be congruent to a nonzero scalar multiple of X modulo 3, or Y could be 3-divisible. Either possibility defeats the lemma.

The archived BP Adams-Novikov E2 page of the Moore spectrum has TWO classes in stem 194, filtration 10 (and two more in filtration 6). These are *available slots*, not proof that X and Y occupy distinct associated-graded coordinates. A decisive calculation would identify qX and qY in the 2-dimensional filtration-10 group, prove rank 2 of the resulting 2x2 coordinate matrix, and rule out later differentials/hidden 3-divisibility. Equivalent K(2)/L2 detection that separates X and Y would also suffice, but cannot be assumed from their distinct names.

## Alternative stable-stem 193 route

The known candidate gamma=alpha_1 beta_2 (beta_{6/3})^2 in pi_193^S is nonzero by Davies Theorem C. To use it, one needs (i) gamma independent of E, and (ii) the relevant Goodwillie boundary of its Moore lift to vanish. Earlier work reduces (ii) to a possible hidden beta_2-action on pi_170 F; it does NOT settle that action. Also, eta_2=alpha_1 beta_10 beta_2 beta_1 has the same leading chromatic product as eta_1 in the cited Toda relation, so it must not be counted automatically as independent.

## New independent computational cross-checks

The companion script reproduces the stem-194 Moore BP E2 filtration dimensions {6:2,10:2,14:4,18:1,26:3,34:1,38:1}. It also computes the ordinary Ext action of alpha_1 in the archived F-resolution: maps (stem190, filtration4)->(193,5) and (190,8)->(193,9) have scalar 1; the map (193,5)->(196,6) has scalar 0. These primary operations do not settle the hidden beta_2 action or establish a third generator.

**Conclusion: c>=3 is not proved. The best next task is the *stable* two-product independence test for X and Y modulo 3**, not another primary Ext scan of F.

## References

- Davies, *Revisiting the beta_1-action on the 3-primary stable homotopy groups of spheres*, Theorems A and C, https://arxiv.org/html/2511.02324v1
- Carrick--Davies, *Nonvanishing of products in v_2-periodic families at the prime 3*, discussion of beta_1 beta_11 vs beta_10 beta_2, https://arxiv.org/html/2410.02564v2
- Shimomura--Wang, *The homotopy groups of L_2 S^0 at the prime 3*, https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/shimo-wang2.pdf
- Primary computation and previous conditional c>=2 notes in earlier conversation artifacts.



---

**Recovered source:** `pi200_c_beta63_filtration_addendum.md`

# Corrected beta_(6/3) obstruction analysis for c in π₂₀₀(S³)

**Date:** November 16, 2026 (local); follow-up to stem-114 research. **Status:** conditional computer-assisted deductions, not an exact calculation of c.

We use p=3, F=W¹(2). The ordinary mod-3 Adams spectral sequence of F is computed from the archived finite minimal Steenrod resolution. An additional *published* input is the 3-primary stable-stem group π₈₂^S_(3)≅Z/3 (Isaksen–Wang–Xu, *Stable homotopy groups of spheres*, PNAS 2020, Table 2). Davies, arXiv:2511.02324, also confirms β_{6/3}≠0 in this stem. Nervo, arXiv:2609.31269, §1.3.2, gives exponent three for the Goodwillie layer, from the Cohen–Moore–Neisendorfer theorem.

## 1. What was wrong with the previous products

The previous chain maps calculated multiplication by the ordinary mod-3 **Ext** generator `b₂∈Ext_A^{2,84}(F₃,F₃)`, where degree 82 is the stem. We had **not** established that this class was a permanent-cycle representative of the topological β_{6/3}. This distinction matters: β_{6/3} is represented in **Adams–Novikov** Ext filtration 2, which does not identify an ordinary mod-3 Adams detector of filtration 2.

The archived sphere ordinary Adams E₂ page has one-dimensional groups at `(stem, filtration)=(82,2),(82,3),(82,4)`, with generators `b₂,b₃,b₄`. The Bockstein action from the archived free differential is exactly

    a₀ b₂=b₃ (coefficient 1 mod 3)
    a₀ b₃=b₄ (coefficient 1 mod 3).

For an Adams `d_r`, an incoming differential to `(82,3)` requires a class in `(83,3-r)`, `r>=2`; to `(82,4)` one requires `(83,4-r)`. These source filtrations are among 0,1,2, and the archived sphere resolution has no classes in those stem-83 bidegrees (the input truncation includes every one of them). Thus neither `b₃` nor `b₄` can be an incoming boundary.

Suppose `b₂` is a permanent cycle. As `a₀` represents multiplication by 3 and is permanent, the Leibniz rule would make `b₃` and `b₄` permanent as well; neither can be an incoming boundary. That would give **at least three** associated-graded summands and hence `|π₈₂^S_(3)|>=27`, contradicting the known order 3. Likewise `b₃` cannot be permanent, because then `b₄` would be permanent as well, contradicting order 3. Therefore

    Adams filtration(β_{6/3}) >= 4.

**Conclusion:** the previous nonzero Ext products by `b₂` are NOT evidence of nonzero **topological multiplication** by `β_{6/3}`. The originally printed matrices remain valid *primary Ext computations*, and their topological interpretation is withdrawn. We have not computed the actual ordinary Adams detector or the topological product.

## 2. New rigorous size constraint conditional on the layer Ext chart

The saved F-resolution yields:

    stem 114: filtration 3 has dimension 1, filtration 4 has dimension 2, and no others.
    stem 113: filtration 1 has dimension 1, filtration 4 has dimension 1.
    stem 115: filtration 3 has dimension 2, filtration 4 has dimension 1.

Thus all three classes in stem 114 are forced permanent by degree and filtration, since no Adams `d_r` can enter or leave them. With strong convergence and the exponent-three structure, `π₁₁₄F≅(Z/3)^3`.

The saved resolution in stem 196 has precisely four E₂ classes:

    filtration 5: dimension 1
    filtration 6: dimension 1
    filtration 9: dimension 2.

The Adams filtration on `β_{6/3}` is at least 4, while every element of `π₁₁₄ F` has filtration at least 3. Stable action by β_{6/3} therefore takes the entire group into the `Adams filtration >=7` subgroup of `π₁₉₆F`. The latter group has order at most `3²`, because only the two filtration-9 E₂ generators can contribute. Consequently, multiplication by β_{6/3}` from an order-27 group into a subgroup of order at most 9 has kernel of order at least 3. Thus:

    dim_F3 ker[ π₁₁₄F --β_{6/3}--> π₁₉₆F ] >= 1.

This is a legitimate topological action constraint once the finite resolutions and published stable group are accepted, and it requires **no** guesses about the higher differentials in F.

## 3. What this does not establish

For the potential Moore lift `u∈π₁₁₂(S/3)` of `α₁β₂β_{6/3}`, we still must show that its specific Goodwillie boundary `∂_G u∈π₁₁₄F` lies in this nonzero kernel. The existence of a kernel element does **not** imply that an arbitrary `∂_G u` is killed by multiplication. We must also prove that the candidate sphere class corresponding to `α₁β₂(β_{6/3})²` is independent of the already-used class corresponding to `α₁β₁₁β₁²` if we want a third lower-bound generator.

Hence our earlier **conditional** numerical interval `2<=c<=11` is unchanged. The surviving progress is an exact filtration obstruction and a nontrivial kernel for the stable multiplication map on a 3-dimensional auxiliary group.

## 4. Reproduction and sources

Run `python pi200_c_beta63_corrected_audit.py` from the verification folder with the original archived resolutions. The script checks their SHA-256 hashes, the exact Bockstein coefficients and adjacent Ext groups, the 114/196 dimensions, and reproduces the superseded Ext-product matrices strictly as algebraic checks.

Published sources:
- D. Isaksen, G. Wang, Z. Xu, *Stable homotopy groups of spheres*, PNAS 117 (2020), 24757–24763, Tables 1–2: https://people.math.rochester.edu/faculty/doug/otherpapers/IWX-published.pdf
- J. M. Davies, *Revisiting the β₁-action on the 3-primary stable homotopy groups of spheres*, arXiv:2511.02324v1: https://arxiv.org/html/2511.02324v1
- M. Nervo, *An abelian model for the Goodwillie tower of the circle*, arXiv:2609.31269v1, §1.3.2: https://arxiv.org/html/2609.31269v1



---

**Recovered source:** `pi200_c_stem114_progress.md`

# Progress toward the 3-primary rank c in π_200(S^3)

November 16–17, 2026. **Not a solution for c.** All claims involving computed Ext are conditional on the saved mod-3 Steenrod resolutions representing the correct Goodwillie layer W¹(2).

## 1. Exact lower-stem auxiliary calculation

Let F=W¹(2), and use mod-3 Adams coordinates (s,t), stem n=t−s. The saved minimal free resolution of H*F has the following complete E2 chart in three adjacent stems:

| stem | nonzero filtrations (multiplicity) |
|---|---|
| 113 | 1(1), 4(1) |
| 114 | 3(1), 4(2) |
| 115 | 3(2), 4(1) |

An Adams d_r has degree (n,s)→(n−1,s+r), with r≥2. Thus each of the three classes in stem 114 has no possible outgoing differential (stem113 has nothing in filtration ≥5) and no possible incoming differential (stem115 has nothing in filtration ≤2). All three are permanent, assuming strong convergence. Nervo's discussion of Cohen–Moore–Neisendorfer gives exponent three for the Goodwillie layers at odd primes. Therefore:

    π_114(F)_(3) ≅ (Z/3)^3.

This is a new exact auxiliary group, *not a third class in π_200(S³)*.

## 2. Explicit low-stem multiplication calculation

The archived sphere Steenrod resolution has a one-dimensional E2 group in (s,t)=(2,84), stem82, the expected β_(6/3) detector. Chain-map lifting using the archived F and sphere resolutions computes multiplication on the E2 term:

    E2^(3,117)(F) × E2^(2,84)(S) → E2^(5,201)(F): [1]
    E2^(4,118)(F) × E2^(2,84)(S) → E2^(6,202)(F): [2,1]

Thus the **algebraic leading product has rank one in each of two filtrations**. These matrices were reproduced by `verify_beta63_on_F114.py` using the saved exact resolutions. This does not itself establish the topological β_(6/3) multiplication map: one must verify that the specified E2 sphere detector represents β_(6/3) and survives, and rule out differentials affecting the indicated product classes.

Why this matters: take γ=α1 β2 (β_(6/3))² ≠0 in stable stem193, from Davies Theorem C. Since α1β2β_(6/3) is 3-torsion, it has a Moore lift u∈π_112(S/3). Precomposing u with the degree-82 β_(6/3) is now in the stable suspension range, unlike the earlier degree-164 attempt. The Goodwillie boundary of u β_(6/3) equals (∂_G u) β_(6/3), with ∂_G u∈π_114(F). The newly computed matrices give a small, explicit obstruction calculation but do **not** show its vanishing. To turn this into c≥3 one would additionally need a proof that the γ-boundary class is independent of the previously used stable-stem193 class η=α1β11β1². No independence claim is made here.

## 3. What the remaining d2 implies in the target stem

The saved F E2 chart for stem197 has dimensions one in filtrations 4, 5, 8, 9. The only d2's touching these classes are:

    d2: (stem197, fil4) → (stem196, fil6),
    d2: (stem198, fil7) → (stem197, fil9).

The earlier computer-assisted multiplicative calculation established the first arrow to be zero, conditional on the archived resolutions. Therefore **the E3 page of F in stem197 has dimension exactly 3 or 4**, depending on the scalar of the remaining arrow. In particular the classes in filtrations 4, 5, 8 survive to E3. This does not imply that three generators survive to π_197(F), because d4 and d5 are still possible.

## 4. Research status

The conditional interval for the sphere remains 2≤c≤11. No new bound for c is claimed. Determining the secondary Steenrod coefficient d2: E2^(7,205)(F)→E2^(9,206)(F) would yield c≤10 if nonzero. Alternatively, a lower-bound route requires evaluating (∂_G u)β_(6/3) for a specific Moore lift u and proving independence in stable stem193.

Sources: M. Nervo, *An abelian model for the Goodwillie tower of the circle* (2026), Example 1.3.13, §1.3.2 and Proposition 3.3.2; J. M. Davies, *Revisiting the β1-action on the 3-primary stable homotopy groups of spheres* (2025), Theorems A and C.

Reproduce: `python /mnt/data/pi200_c_stem114_audit.py`, reading `/mnt/data/pi200_archive/structural_resolution_p3_k2.json` (SHA256 abd3f90bf8a879c6eaef65791ee5d899fdabbd9a98144b4f38dae5a4567b2aa8) and `/mnt/data/pi200_archive/verify_beta63_on_F114.py`.



---

**Recovered source:** `pi200_c_survival_dichotomy.md`

# A conditional survival theorem for the 3-primary calculation of π₂₀₀(S³)

Status: **New structural constraint; no new numerical bound on c.** All finite Ext input is conditional on the previously archived minimal 3-primary Steenrod resolution of `F = W¹(2)` and its identification with the intended realized spectrum.

In the ordinary Adams E₂ page, stem 197 has one-dimensional groups at filtrations `4,5,8,9`. Let `a` and `z` denote the filtration-8 and -9 generators. The only possible incoming Adams differentials are

- `d₄: (stem 198, filtration 4) → (stem 197, filtration 8)`;
- `d₂: (stem 198, filtration 7) → (stem 197, filtration 9)`;
- `d₅: (stem 198, filtration 4) → (stem 197, filtration 9)`.

There are no outgoing Adams differentials from `a` or `z`, because their possible targets in stem 196 and filtration at least 10 or 11 are zero. Each incoming source is one-dimensional. Since the sources for `d₄(a)` and `d₅(z)` are the *same* group, those two differentials cannot both be nonzero: a class that supports a nonzero `d₄` no longer exists as a source on the `E₅` page.

**Lemma (conditional on the E₂ chart).** If the currently unknown `d₂: E₂^{7,205}(F) → E₂^{9,206}(F)` vanishes, at least one of `a,z` is a permanent cycle. In particular, `π₁₉₇(F)_(3) ≠ 0`.

**Proof.** If `d₄` from `(198,4)` is nonzero, it kills `a` and removes its source before the `d₅` page. Then `z` cannot be hit by `d₅` and, by hypothesis, cannot be hit by `d₂`, so it survives. If that `d₄` is zero, `a` has no possible incoming differential and survives. QED.

The Goodwillie-stage long exact sequence provides the short exact sequence

`0 → coker(π₁₉₅ M(3) → π₁₉₇ F) → π₁₉₇ W¹₂ → ker(π₁₉₄ M(3) → π₁₉₆ F) → 0`.

Let `k` be the dimension of that kernel and `q` the dimension of the cokernel. Using Nervo's comparison `π₁₉₇ W¹₂ ≅ π₂₀₀(S³)_(3)` and the exponent-3 theorem, `c=k+q`. Our existing conditional lower bound constructs two independent classes in the kernel: `k≥2`.

Thus, **`c=2` if and only if `k=2` and `q=0`.** Equivalently, *exactly* those two Moore-spectrum classes survive, and the incoming Goodwillie map `π₁₉₅ M(3) → π₁₉₇ F` is surjective. If the unknown `d₂` vanishes, our lemma further forces `π₁₉₇ F≠0`, so the latter surjectivity would require a nonzero incoming map.

This does **not** prove `c≥3` or `c≤10`. It identifies a second concrete computation (surjectivity of the incoming Goodwillie map) that would constrain the conjecture `c=2`.

Input resolution: `structural_resolution_p3_k2_T226.json` (included in the verification ZIP). Verification: `pi200_c_survival_dichotomy.py`.



---

**Recovered source:** `pi200_gray_fiber_filtration_report.md`

# Goodwillie attaching-map audit at the prime 3

**Status:** New structural and low-filtration constraints on the Gray layer map. This does **not** compute a nonzero Goodwillie connecting-map image and does **not** lower the existing conditional numerical bound on \(c\).

## Context and notation

Let \(F=W^1(2)\), the spectrum that is the second nontrivial Goodwillie layer of the double-suspension fiber. Nervo's Gray calculus theorem gives a fiber sequence

\[
F\longrightarrow E=\Sigma^{-3}S^7(1)\xrightarrow{h}A=\Sigma^{-1}S^5(1).
\]

His Example 1.2.4 identifies the layer spectra at \(p=3\) as

\[
E\simeq\Sigma^3X_{12},\qquad A\simeq\Sigma^3X_8,
\quad X_j=\Sigma^\infty(B\Sigma_3/B\Sigma_3^{(j)})_{(3)}.
\]

Write \(\phi:X_{12}\to X_8\) for the desuspension of \(h\).

## Result 1: \(\phi\) is mod-3 cohomologically zero

From Nervo's explicit bases (Examples 1.2.7 and 1.3.4):

- \(H^*A\) has one basis class in degrees \(4i+2,4i+3\), for each \(i\ge3\).
- \(H^*E\) has one basis class in degrees \(4i+2,4i+3\), for each \(i\ge4\).
- \(H^*F\) has one class in each degree \(4i+1,4i+2\) for \(i\ge3\), and one additional class in \(4i+2,4i+3\) for \(i\ge4\).

Consequently \(\dim H^dF=\dim H^dE+\dim H^{d+1}A\) in every degree. The cohomology long exact sequence for \(F\to E\xrightarrow{h}A\) gives the identity

\[
\dim H^dF=\dim H^dE+\dim H^{d+1}A-\operatorname{rank}(h_d^*)-\operatorname{rank}(h_{d+1}^*).
\]

Both ranks must be zero for all \(d\). Thus \(\boxed{\phi^*=0\text{ on }H^*(-;\mathbb F_3)}\). In particular \(\phi\) has mod-3 Adams filtration at least one, and its homotopy action raises Adams filtration by at least one.

## Result 2: low Adams filtrations in stable stem 194 vanish

I adapted the existing exact minimal free resolution code to Nervo's single-operation cohomology modules \(H^*(X_8)\) and \(H^*(X_{12})\). The module actions were independently checked for 300 degree/operation combinations against Nervo's coefficients \(C_i^\alpha=(-1)^\alpha\binom{2i-1}{\alpha}\), including the beta variants. Finite resolutions were checked for minimality, exactness, and \(d^2=0\) at each computed degree.

In Adams bidegrees \((s,t)=(s,194+s)\), the computed dimensions are:

| filtration \(s\) | \(\operatorname{Ext}_{\mathcal A}^{s,194+s}(H^*X_8,\mathbb F_3)\) | \(\operatorname{Ext}_{\mathcal A}^{s,194+s}(H^*X_{12},\mathbb F_3)\) |
|---:|---:|---:|
| 0 | 0 | 0 |
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 0 | not computed |

Thus every actual \(\pi_{194}X_{12}\) class has Adams filtration at least 3. By Result 1, \(\operatorname{im}(\phi_*:\pi_{194}X_{12}\to\pi_{194}X_8)\subseteq F^4_{\mathrm{Adams}}\pi_{194}X_8\).

At the same time \(\pi_{194}X_8\) has filtration at least 4. Therefore we **have not** proved a rank bound for \(\phi_*\), nor produced a class in the quotient \(\operatorname{coker}\phi_*\).

## What this changes about our search

The previous reduction gives a factorization of the Goodwillie boundary on the stable Moore summand through a first-stage attaching homomorphism

\[
k_5:\pi_{194}^{S}\to\pi_{194}X_8,
\qquad
\partial_G(i_*\alpha)=\partial_h(k_5(\alpha)).
\]

Because \(\operatorname{im}\phi_*\subseteq F^4\), any **nonzero** associated-graded contribution to \(k_5(\alpha)\) in filtration less than 4 would force a nonzero Goodwillie boundary. However the computed \(\operatorname{Ext}\) vanishes at those filtrations, so this quick route does **not** exist.

The first plausible target is filtration 4 or above, where a nontrivial calculation of the attaching map \(k_5\) and/or \(\phi_*\) is still necessary. Alternatively one can pursue \(k_7:\pi_{193}^{S}[3]\to\pi_{193}X_{12}\), for which no value has yet been computed.

**Numerical result:** No improvement of the previous conditional working interval \(2\le c\le11\). No value of \(k_5\), \(k_7\), or \(\operatorname{rank}\partial_G\) has been determined.

## Reproducibility and references

The package contains both finite Steenrod resolutions and the scripts computing them, plus a degree-count audit. This is a verification of ordinary algebraic Ext dimensions from Nervo's stated cohomology modules, not a proof of all higher topological differentials or attaching maps.

- Marco Nervo, *An abelian model for the Goodwillie tower of the circle* (2026), Theorem 1.3.7, Examples 1.2.4, 1.2.7, and 1.3.4, https://arxiv.org/html/2609.31269v1.



---

**Recovered source:** `pi200_k7_stem82_audit.md`

# Targeted Gray/Goodwillie attaching-map calculation for π₂₀₀(S³) at p=3

**Research status (17 November 2026).** A smaller *topological* target and a reproducible finite *primary Ext* calculation. **No value of the attaching map or new numerical bound on c has been determined.** The working interval 2 ≤ c ≤ 11 remains conditional on previous spectral-sequence inputs.

## 1. Reduction by valid unstable precomposition

Let X₁₂ = Σ∞(BΣ₃/BΣ₃^(12))_(3), and let

k₇: π_d^S ≅ π_(d+4) Ω³ Q S⁷ → π_d X₁₂

be the connecting homomorphism for the first Goodwillie stage of S⁷, as reconstructed from Nervo's calculus Gray sequence. Put B=β_(6/3)∈π⁸²_S and A=α₁β₂∈π²⁹_S. Davies proves γ=A B²∈π¹⁹³_S is nonzero.

The connecting map of a based fiber sequence commutes with precomposition by an actual map of spheres. To compose with A on an input of stem 82, the relevant source sphere dimension is 86, and the stable class A desuspends there because 86≥29+2. To compose further with B on an input of stem 111, the source dimension is 115, and B desuspends there because 115≥82+2. Therefore

    k₇(A B²) = (k₇(B) · A) · B.

Here multiplication is precomposition in the displayed stable range. We have reduced the first missing value to

    k₇(β_(6/3)) ∈ π₈₂ X₁₂.

This is **not** a proof of nonvanishing. If B is in the image of π₈₉(S⁷)→π₈₂^S, then its image in the first Goodwillie approximation S⁷₁ lifts and k₇(B)=0. However, nonvanishing would require evaluating k₇(B), not merely its ordinary Ext support.

## 2. Reproduced ordinary Adams E₂ in stem 82 and 111

Using the truncated cohomology module H*(X₁₂;F₃) and the exact minimal free Steenrod resolution, computed through internal degree T=143 and homological filtration 20, the nonzero Ext dimensions in the tested stems are:

    stem 82: {1:1, 2:1, 3:1, 4:1, 5:2, 12:1, 13:2, 14:1, 16:1, 17:1}
    stem111: {4:2, 5:1, 9:1, 10:1, 11:2, 14:1, 16:1, 19:1, 20:2}

These are finite **E₂** charts through filtration 20, not stable homotopy groups or complete E∞ pages.

The mod-3 sphere resolution has a unique E₂^(3,32)(S⁰) class, equal to the Yoneda product of the filtration-one class detecting α₁ and the filtration-two class detecting β₂. It is therefore the primary Ext representative of A=α₁β₂.

Using chain-map lifting we computed all eight degree-compatible products between the displayed Ext groups in stems 82 and 111:

    (source filtration, source index, target index, coefficient)
    (1,10,37,0), (1,10,38,0), (2,17,40,0),
    (13,13,26,1), (13,14,26,0),
    (16,2,22,0), (17,0,16,0), (17,0,17,0).

In particular, **every low-filtration product (s≤5) vanishes**, but one product in filtration 13 is nonzero. Thus primary Ext multiplication does not vanish identically. A zero product on a leading E₂ class also does **not** exclude a hidden higher-filtration homotopy product.

## 3. Exactly what remains

The new exact decision problem is to compute **the actual topological class** k₇(B)∈π₈₂ X₁₂, not just a possible E₂ detector. Then compute its product with A and B, accounting for higher Adams filtration, differentials, and indeterminacy. Proving k₇(AB²)≠0 would give a positive rank for the Goodwillie map and conditionally reduce c≤11 to c≤10. Conversely, k₇(B)=0 would rule out *this specific route*, but not other nonzero Goodwillie images.

The strongest concrete alternate input is the unstable desuspension question B∈im[π₈₉(S⁷)→π₈₂^S]. A positive answer immediately forces k₇(B)=0; a negative answer alone does not establish k₇(B)≠0 because a class could still lift to the polynomial approximation S⁷₁.

## Sources and reproducibility

- Nervo, *An abelian model for the Goodwillie tower of the circle*, Theorem 1.3.7 and Example 1.2.4: https://arxiv.org/html/2609.31269v1
- Davies, *Revisiting the β₁-action on the 3-primary stable homotopy groups of spheres*, Theorem C: https://arxiv.org/html/2511.02324v1
- `verify_k7_lower_stem.py` checks all eight Ext products against the archived sphere resolution and newly built minimal X₁₂ resolution.
- All results above are conditional on the cohomology-module/model identifications and the arithmetic of the supplied Steenrod resolution. They are **not** a completed topological attaching-map calculation.



---

**Recovered source:** `pi200_product_audit_report.md`

# Targeted product audit — 3-primary ANSS, November 17, 2026

## Exact question
Calculate the element

\[
P=i_*(\beta_1^2 x_{75}x_{99})\in E_5^{14,208}(M(3)),\quad M(3)=S/3.
\]
The notation is (Adams–Novikov filtration, internal degree), so this is stem 194. Its nonzero value would yield an additional incoming d5 in stem 194 using the published sphere differential d5(x96)=beta1^2 x75 and a permanent cycle x99.

## What was computed from the archived data

The target ANSS E2 has **dimension four**. The entries surviving the algebraic Novikov differentials are:

| Basis label in archived table | Ordinary Adams filtration |
|---|---:|
| `v3^1[14-9]` | 15 |
| `v2^1v3^1[14-7]` | 16 |
| `v2^3v3^1[14-3]` | 18 |
| `v1^1v2^6[14-3]` | 21 |

The immediate product `x75*x99` lives at (stem 174, ANSS filtration 10), **also four-dimensional**, with labels:

| Basis label | Ordinary Adams filtration |
|---|---:|
| `v3^1[10-9]` | 11 |
| `v2^1v3^1[10-7]` | 12 |
| `v2^3v3^1[10-3]` | 14 |
| `v1^1v2^6[10-3]` | 17 |

These labels strikingly correspond by incrementing the bracket homological degree by 4, but that resemblance **does not certify multiplication by beta1^2**, because basis names designate leading terms of nontrivial cocycles.

The putative source `x96*x99` lives at (195, 9). The three E2 generators have ordinary Adams filtrations **9, 11, 18**. Since the factors have ordinary Adams filtrations at least **5 and 5**, their product has ordinary Adams filtration at least 10. Hence its component in filtration 9 is **proved zero**. This leaves only two possible source filtration groups for that product.

Similarly, x75 and x99 each have ordinary Adams filtration at least 5, and beta1^2 at least 4. Therefore P has ordinary Adams filtration at least 14. The target has **no associated-graded class at filtration 14**, so the filtration-14 component is identically zero; **all four actual candidate target generators start at filtrations 15 or higher**, so this does not decide P.

## Result and limitation

- **One source coordinate is forced zero** by filtered multiplicativity.
- The initial ordinary-Adams-filtration-14 component of P is zero, since that graded piece is absent.
- **The four coefficients of P have not been computed.** They cannot be determined from a table of degrees and leading-term names. In particular the basis correspondence of the two 4-dimensional groups is not a multiplication table.
- The published differential is verified independently, but the full ANSS product is neither shown zero nor nonzero. The earlier conditional upper bound **c<=11 is unchanged**.

To actually evaluate P, one needs the cocycle representatives and either the product `x75*x99` in the stem-174 group plus the beta1^2 multiplication matrix from stem 174 to 194, or a direct BP cobar evaluation. Those maps are absent from the archived 256 degree/name output; this report does *not* pretend they have been reconstructed.

## Reproduction
`pi200_target_product_audit.py` parses the original archive file `256_mod_p_BPAANSS_table.txt`, excludes algebraic Novikov cancellation pairs, and prints the complete low-filtration basis inventory plus filtration constraints. Run: `python pi200_target_product_audit.py` (requires the archive's directory structure). Captured output: `pi200_target_product_audit.txt`.

## Sources
- Eva Belmont and Katsumi Shimomura, *Beta families arising from a v2^9 self map on S/(3,v1^8)*, Lemma 3.4 (d5(x96)=beta1^2 x75; x99 permanent), https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/belmont-shimo.pdf
- Eva Belmont, [ANSS_data](https://github.com/ebelmont/ANSS_data) README, notes on chart degrees, cycle leading-term names and multiplicative tables.
- Archived `256_mod_p_BPAANSS_table.txt` generated for M(3) (`mr_BP_comod 256 66 mod_p`) in the supplied project ZIP.



# Appendix D. November 21 exact-reduction chain and auxiliary stable computations



---

**Recovered source:** `pi200_c_upper10.md`

# A strict conditional reduction: 2 ≤ c ≤ 10

**November 21, 2026.** This note advances the project's accepted starting interval $2\le c\le11$ to

\[
\boxed{2\le c\le10.}
\]

The new result is a forced **nonzero incoming BP Adams–Novikov differential**

\[
d_5:E_5(195,9;S/3)\longrightarrow E_5(194,14;S/3).
\]

Here $E_r(n,f;X)$ uses **stem $n$** and **BP Adams–Novikov filtration $f$**. This is a conditional computer-assisted deduction within the existing project, not an exact computation of $c$ or an independent audit of the project's topology. The previous comparison with the Goodwillie tower, the layer bound $r\le4$, the BHS vanishing-line application, and the previously obtained lower bound remain inputs. The new product coefficients and the distinctness of the additional cancellation are supplied below.

## 1. A lemma that avoids guessing a differential

Let $E_r(X)$ be a module spectral sequence over a multiplicative spectral sequence. Suppose $a$ is a class and $V$ a source vector space. Let $W$ contain every possible value of $d_r(V)$. Write

\[
B(v)=d_r(a)v,\qquad C(w)=aw.
\]

Modulo $aW$, the Leibniz rule gives

\[
[d_r(av)]=[B(v)].
\]

Consequently,

\[
\operatorname{rank}d_r\big|_{aV}
\ \ge\ \dim\frac{B(V)+aW}{aW}
=\operatorname{rank}[B\ C]-\operatorname{rank}C.
\]

This follows because the displayed quotient map factors through the image of $d_r$. The same argument works after any natural map of module spectral sequences. Signs do not affect the rank statement. In particular, **one need not prove $d_r(v)=0$** before using this lemma.

## 2. The two products that force the new differential

The public Belmont–Wang chart supplies one-dimensional sphere groups

\[
E_5(161,7;S)=\mathbb F_3\{x\},\qquad
E_5(160,12;S)=\mathbb F_3\{y\}.
\]

Their leading names in the resolution are `v3^1[7-9]` and `v3^1[12-6]`. These groups lie within that chart's existing internal-degree range. Let $i:S\to M=S/3$ be the bottom-cell map. The new calculation gives two independent classes $e_1,e_2\in E_5(194,14;M)$ such that, with suitable unit normalizations,

\[
i_*(\alpha_1\beta_1^3x)=e_1,
\qquad
i_*(\beta_{3/3}y)=e_1+2e_2.
\tag{1}
\]

The coefficient matrix is

\[
\begin{pmatrix}1&1\\0&2\end{pmatrix},
\qquad \det=2\ne0\quad\text{in }\mathbb F_3.
\]

Toda's differential is

\[
d_5(\beta_{3/3})=\epsilon\alpha_1\beta_1^3,
\qquad \epsilon\in\mathbb F_3^\times.
\]

This is recorded, for example, in Belmont–Shimomura, Lemma 2.5 and Table 6. Since the only possible $d_5$ target for $x$ is the line spanned by $y$, write $d_5x=\lambda y$. Naturality and the Leibniz rule now give, absorbing the sign convention into the units,

\[
d_5\bigl(i_*(\beta_{3/3}x)\bigr)
=(\epsilon+\lambda)e_1+2\lambda e_2.
\tag{2}
\]

This is nonzero for **every** $\lambda\in\mathbb F_3$: if its second coordinate vanishes, then $\lambda=0$, and its first coordinate is the nonzero unit $\epsilon$. Thus the indicated Moore differential has rank at least one. Its source is in stem $34+161=195$, filtration $2+7=9$, and its target is in $(194,14)$, as required.

This proves nonzero rank without determining the scalar $\lambda$. It is stronger than listing a degree-compatible differential.

## 3. Why the finite-precision terms do not invalidate (1)

The C++ arithmetic works modulo $3^{40}$. Its raw output must therefore be treated as coefficient-$S/3^{40}$ Ext, rather than silently identified with sphere Ext. Put $M_{40}=S/3^{40}$ and let $\rho:M_{40}\to M$ be reduction. The sphere map $i$ factors through $M_{40}$.

Use the auxiliary algebraic Novikov filtration $\nu$, printed as the second `deg` coordinate in the raw algebraic Novikov table. At fixed BP Adams–Novikov filtration $f$, this is $f$ plus the coefficient-ideal weight. It is used here **as a filtration on BP Ext**, not as an unproved assertion about the topological Adams filtration of a homotopy element.

The coefficient quotient is filtered. On the associated graded coefficient rings it sends $v_0$ to zero and retains the other $v_i$. The source and target use the same reduced $P$-resolution: all five saved reduced-model files agree byte for byte, with hashes included. Thus the natural comparison on the algebraic Novikov starting page retains each $v_0$-free leading monomial in that common basis. When that monomial survives in both tables, it gives the corresponding nonzero associated-graded map on BP Ext.

The complete raw target group $E_2(194,14;M_{40})$ has four order-three basis classes:

| Symbol | Raw leading name | Auxiliary filtration $\nu$ |
|---|---|---:|
| $a$ | `v3^1[14-9]` | 15 |
| $b$ | `v2^3v3^1[14-3]` | 18 |
| $h_1$ | `v0^39v2^1v3^1[14-7]` | 55 |
| $h_2$ | `v0^39v1^1v2^6[14-3]` | 60 |

The mod-3 Moore target has four basis classes of auxiliary filtrations **15, 16, 18, 21**. Therefore its filtration is zero above 21, and filtered naturality proves

\[
\rho_*h_1=\rho_*h_2=0.
\]

The leading classes $a$ and $b$ map to the nonzero corresponding leading terms in filtrations 15 and 18. Hence $\rho_*a$ and $\rho_*b$ are independent: in a nontrivial linear combination, its lowest nonzero filtration cannot cancel. Define $e_1=\rho_*a$, $e_2=\rho_*b$.

The two relevant products, **before discarding anything**, are

\[
B_{40}=a+h_1+h_2,
\qquad
C_{40}=a+2b+h_1+2h_2.
\tag{3}
\]

Reduction gives exactly (1). The extra terms have been killed by a specified natural map with a verified filtration cutoff; they have not been assumed to vanish in the raw group.

For the source class $x$, the finite-precision chart has a low class of filtration 8 and an extra class of filtration 53. For $y$, the filtrations are 13 and 58. The corresponding Moore groups have maximum filtrations 14 and 19. Consequently the high terms in choices of finite-precision lifts also reduce to zero. Multiplication is natural, so these choices do not change either product after reduction.

The verifier checks the full raw vectors in (3). The three intermediate $\beta_1$ steps have zero full residual against the exported vectors. The final $\alpha_1$ step has the displayed high-filtration residual, which reduction kills. Computing $\alpha_1$ before the three $\beta_1$ steps gives the same two low coordinates. No relevant product is among the converter's undetermined entries.

The converter reports other residuals globally. Its proposed full “first-copy” splitting is **not** used as an algebraic identification in this proof. Only the local raw vectors, their filtrations, and the natural reduction just described are used. An exploratory global differential constraint system was not used as a certificate.

## 4. Why this is an additional cancellation

The accepted Moore chart has fourteen stem-194 classes:

| Filtration | 6 | 10 | 14 | 18 | 26 | 34 | 38 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Dimension | 2 | 2 | 4 | 1 | 3 | 1 | 1 |

The BHS $E_{10}$ vanishing line used by the project is $23f>n+331$. It forces the five stem-194 classes in filtrations 26, 34 and 38 to die.

Here is a small dimension argument proving **two further outgoing deaths** from low-filtration stem 194. It replaces reliance on an optimization output for this step.

Let

\[
U=E_2(193,23)\oplus E_2(193,27),\quad \dim U=3,
\]
\[
V=E_2(192,28)\oplus E_2(192,32),\quad \dim V=2,
\]
\[
W=E_2(191,37),\quad \dim W=1.
\]

Every one of these groups lies above the vanishing line. Before $E_{10}$, only $d_5$ and $d_9$ can occur.

1. The class in $W$ has no outgoing target and can only be hit from $V$. Thus at least one of the two dimensions of $V$ is consumed by an outgoing differential.
2. At most one dimension of $V$ remains available to receive differentials from $U$.
3. All three dimensions of $U$ must die. Their only other possible cancellations are incoming differentials from $(194,14)$ and $(194,18)$. Therefore at least two independent low stem-194 classes must support outgoing differentials.

The zero slots needed here are $(190,42),(190,46),(192,36),(194,22)$; the verifier checks them in the accepted chart.

The new incoming $d_5$ in (2) kills a **third** low stem-194 dimension. An incoming $d_5$-boundary cannot also support a nonzero outgoing $d_5$, because $d_5^2=0$, or an outgoing $d_9$, because it is already zero on $E_6$. Consequently the new death cannot be one of the two outgoing deaths just counted.

There are therefore at least $5+2+1=8$ distinct deaths among fourteen classes. Hence

\[
m=\log_3|\pi_{194}M|\le14-8=6.
\]

Using the accepted relation $c=m+r-u-v$, with $r\le4$ and $u,v\ge0$, gives

\[
\boxed{c\le6+4=10.}
\]

The previously accepted lower bound remains $c\ge2$.

## 5. What has and has not been determined

The new information is a nonzero differential rank and the resulting strict upper-bound improvement. It does not compute the full differential matrix, the later Adams–Novikov differentials, the layer differential scalar, or the Goodwillie attaching-map ranks $u,v$. Those remain obstacles to an exact value of $c$.

A separate attempt using $x_{153,3}\beta_1^4$ did not establish a new independent kernel element. In particular, the existing product $\alpha_1\beta_{11}\beta_1^2$ has zero leading product on $E_2$, so its possible hidden higher-filtration representative cannot be distinguished merely by comparing the formal sums of the factors' filtrations. No claim $c\ge3$ is made.

## 6. Reproduction and dependencies

Run `python3 verify_c10.py` inside the extracted certificate directory. It requires Python's standard library only. It checks the product vectors, determinant, all six unit/scalar possibilities, filtration cutoffs, multiplication-by-three entries, source chart dimensions, and the small dimension argument above. The script verifies finite algebra; the naturality and filtration lemmas are the mathematical arguments in this note.

To regenerate the new tables, unpack `source_input.zip`, use its `three_resolution_checkout/MinimalResolution-Z_mod_3e40` directory, and apply the two replacement source files supplied under `reproduction/`. Then run:

```sh
bash BPtable_compile
bash BP_comod_compile
OMP_NUM_THREADS=4 ./BPtab 208
OMP_NUM_THREADS=4 ./mr_BP_comod 208 22 sphere
OMP_NUM_THREADS=2 ./mr_BP_comod 208 22 mod_p
python3 scripts/convert_e5.py . OUTPUT_DIRECTORY --ext-mod-3-40 --prefix 208_sphere
```

The modified driver also writes the six theta tables for the sphere-coefficient run. The modified converter exports its basis vectors and raw product payloads to `basis.json`; the certificate uses the retained raw vectors rather than treating all projected rows as exact sphere products. An earlier run at internal degree 220 and resolution length 30 gave the same critical low vectors; the retained degree-208 run contains every bidegree needed for this proof.

The established starting topology and archived chart have not been independently audited, as requested. The new finite calculation uses the archived resolution implementation and its BP-comodule models. Thus the result has the same project-conditional status as the preceding $c\le11$, together with the explicit new algebra and filtered comparison given here. It is not a claim of independent formal verification of the implementation or a peer-reviewed determination of the unstable group.

Sources:

- E. Belmont and K. Shimomura, *Beta families arising from a $v_2^9$ self-map on $S/(3,v_1^8)$*, Algebraic & Geometric Topology 23 (2023), Lemma 2.5, Lemma 2.6, Table 6. https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/belmont-shimo.pdf
- E. Belmont's public prime-3 Adams–Novikov data, revision `f530898`, for the source groups and the documented Bockstein/theta product recipe. https://github.com/ebelmont/ANSS_data
- Project inputs: `pi200_progress_certificate.zip` and `pi200_bound_11_audit.zip`; their relevant data and reproduction source are included. The BHS theorem application and Goodwillie comparison are inherited assumptions, rather than newly checked claims.



---

**Recovered source:** `PI200_S3_2026-11-21_c10_independent_review.md`

# Review of the Work report `pi200_c_upper10(1).md`

**Date:** 2026-11-21. **Scope:** Examination of the submitted 205-line manuscript, comparison with the previously archived mod-3 Moore BP-ANSS chart, and inspection of Belmont–Shimomura, *Beta families arising from a v₂⁹ self map on S/(3,v₁⁸)*, Lemma 2.5 and Fact 2.3. The manuscript's `verify_c10.py`, product `basis.json`, modified C++ sources, and `source_input.zip` were **not attached** and therefore have not been executed or independently checked.

## Precise status

**Work reports an improved, project-conditional interval `2 ≤ c ≤ 10`.** The proposed new input is a nonzero `d5: E5(195,9;S/3) → E5(194,14;S/3)`. The formal consequence is mathematically sound **provided the two displayed products in (1) really are linearly independent in the target BP Adams–Novikov E₅ term**, and provided the previously accepted Goodwillie, BHS and complete E₂ chart inputs apply. The independent reviewer **has not verified that crucial product computation or the associated `S/3^40 → S/3` comparison**, and hence does **not** endorse this as a fully verified new numerical bound.

## What could be checked independently

1. **Published topological differential:** Belmont–Shimomura, Fact 2.3 states `E2=E5` for the sphere and S/3 at p=3; Lemma 2.5(2) explicitly cites Toda's differential `d5(β_{3/3})=α₁β₁³` (up to units). This is a genuine d₅, not merely a degree-compatible hypothetical arrow.
2. **Formal Leibniz deduction:** On the reported target basis `(e1,e2)`, the expression `(epsilon+lambda, 2 lambda)` is nonzero over `F3` for both `epsilon∈{1,2}` and all `lambda∈{0,1,2}`. The determinant of the reported product matrix `[[1,1],[0,2]]` is `2 mod 3`.
3. **Archived dimensions:** The archived file `moore_BP_256_table.txt` indeed has stem-194 dimensions `[2,2,4,1,3,1,1]` in filtrations `[6,10,14,18,26,34,38]`; dimensions of `(193,23),(193,27)` are `[2,1]`; `(192,28),(192,32)` are `[1,1]`; `(191,37)` has dimension `1`. The cited zero slots `(190,42),(190,46),(192,36),(194,22)` are zero in that archived chart. The proposed `U–V–W` dimension argument then forces two outgoing low-stem-194 deaths, and an independent incoming d₅ would be a third distinct low death. Five additional high-filtration deaths would give eight losses among fourteen, producing `m ≤ 6`, and the previously assumed `r ≤ 4` would yield `c ≤ 10`.

## The missing proof obligation

The Work manuscript asserts two specific **new** BP-product vectors in an Ext computation performed with `3^40` coefficients, and infers their independent nonzero images under reduction to S/3. These are the mathematical bottleneck. A printed leading-term name (e.g., `v3^1[14-9]`) is an abbreviation for a cycle, potentially involving other terms; agreement of names or identical `P`-resolution files is not by itself a chain-level proof of the map on Ext. To validate the stated independent target classes, obtain the `verify_c10.py` and raw product `basis.json`/theta tables and inspect actual chain representatives, filtration-preserving map and boundaries for the two products. Also verify that the asserted target dimensions survive the coefficient reduction and that no conversion residual contaminates the two local product coefficients. This is not resolved by the attached Markdown alone.

**Research status:** A credible **conditional improvement claimed by Work**, not yet an independently reproduced fully computed bound. Retain the previous conditional `c ≤ 11` as the last independently chart-audited project bound; track `c ≤ 10` explicitly as `pending product-certificate verification`. Neither bound is a completely validated ordinary unstable homotopy theorem pending foundational audits.

### Independent reproduction

Run `python3 check_c10_logic.py` from the accompanying audit ZIP. It reads the included archived Moore E₂ table and checks all the finite dimension data and F₃ arithmetic above. This **does not reproduce the new BP product calculations**.

### Sources

- User-supplied Work report `pi200_c_upper10(1).md` (Nov. 21, 2026).
- Belmont–Shimomura, *Algebraic & Geometric Topology* 23 (2023), Fact 2.3 and Lemma 2.5. https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/belmont-shimo.pdf
- Archived `pi200_bound_11_audit.zip` within `PI200_S3_Claude_Research_Bundle.zip`.



---

**Recovered source:** `PI200_S3_2026-11-21_new_lower_bound_c3.md`

# New conditional lower-bound construction for the 3-primary part of π₂₀₀(S³)

**Date:** November 21, 2026. **Status:** Conditional improvement **c ≥ 3** (previously c ≥ 2), contingent on the mathematical and bibliographic assumptions below. This is NOT a fully certified computation of π₂₀₀(S³).

## 1. Two independent stable 193-stem boundary detectors

Write B = β_{6/3} ∈ π₈₂ˢ, ξ = x₈₁^(0) = ⟨α₁, α₁, β₅⟩ ∈ π₈₁ˢ. Define two elements in stable stem 193:

η = α₁ β₁₁ β₁²,         3+170+20 = 193;
ζ = ξ B β₁³,             81+82+30 = 193.

Davies (November 16, 2026, arXiv:2511.02324v2, Theorem C (1.2), Proposition 4.7) proves η is nonzero and represented by an ANSS permanent class in filtration 7 (1+2+2+2).

Davies, Theorem C (1.4), Proposition 4.7, **appears to assert** ζ ≠ 0, represented by an ANSS permanent class in filtration 11 (3+2+2+2+2). **Bibliographic ambiguity:** the first product in displayed formula (1.4) is printed β_{6+9w/9}, whereas the paper's Table 1, the declaration of the families, Proposition 3.10, and the other occurrences in the statement consistently use β_{(6+9w)/3}. At w=0 the printed β_{6/9} does not designate the advertised family. The conditional argument here explicitly assumes the intended formula is β_{(6+9w)/3} and that the τ-torsion-free survival conclusion applies to ζ. Author confirmation or a corrected version is required before this assumption is fully certified.

**AN-filtration independence argument.** The individual β-classes have AN-filtration 2, α₁ has filtration 1, and ξ has filtration 3. The product representatives are nonzero mod τ in their stated bidegrees and τ-torsion-free by the cited theorem/propositions, hence represent nonzero elements in ANSS E∞ of respective filtrations 7 and 11. Nonzero elements with distinct *exact* AN filtration cannot be scalar multiples in the filtered 3-primary stable homotopy group. Both η and ζ are killed by multiplication by 3, since they contain the order-3 class α₁ or B. Thus, **conditionally,** dim_F3 π₁₉₃ˢ[3] ≥ 2, via explicit independent η and ζ.

## 2. Two Moore lifts with controlled Goodwillie boundaries

Let M = S/3, F = W¹(2). The Moore cofiber exact sequence contains

  0 → π₁₉₄ˢ/3 → π₁₉₄M —δ_M→ π₁₉₃ˢ[3] → 0.

Define θ_η = α₁β₁₁, θ_ζ = ξ B β₁. Both lie in π₁₇₃ˢ and are 3-torsion. Choose u_η,u_ζ ∈ π₁₇₄M with δ_M(u_η)=θ_η and δ_M(u_ζ)=θ_ζ. Set

  w_η = u_η·β₁²,      w_ζ = u_ζ·β₁²      ∈ π₁₉₄M.

Then δ_M(w_η)=η and δ_M(w_ζ)=ζ. Thus the two Moore elements have independent boundary images, irrespective of any hidden Moore extensions.

The project assumes a stage connecting map ∂_G : π₁₉₄M → π₁₉₆F arising from a map of based spaces. Precomposition by β₁² ∈ π₂₀ˢ is valid on the representing spheres here, well into the Freudenthal stable range. Therefore

  ∂_G(w_i) = ∂_G(u_i)·β₁²,          ∂_G(u_i) ∈ π₁₇₆F.

The existing archived F resolution shows π₁₇₆F's ordinary mod-3 Adams E₂ is concentrated in filtrations s=5 (dimension 1), s=8 (dimension 2), while the target stem 196 has s=5:1,6:1,9:2 and no filtration ≥10. β₁² has ordinary Adams filtration 4; all products except s=5→9 vanish by the filtration cutoff. The archived *chain-level* lift for s=5→9 has zero vector (0,0), reproduced by the separate `verify_beta1_sq_on_F176.py` verifier, so `(π₁₇₆F)·β₁²=0` (conditional on that resolution realizing the desired F and appropriate Adams convergence). Hence w_η,w_ζ ∈ ker ∂_G.

## 3. Third class and improved numerical bound

The existing conditional c≥2 project supplied x=q(β₁₀β₁⁴) ∈ π₁₉₄M, nonzero, with ∂_G(x)=0 and δ_M(x)=0. This uses a separate nondivisibility claim for the stable sphere class β₁₀β₁⁴, which is *not* newly verified here. Since w_η and w_ζ have independent Moore boundary images while x has zero boundary, the three elements generate a subgroup of ker ∂_G of order at least 3³. Thus

   |ker ∂_G| ≥ 27,

and the Goodwillie stage surjects onto this kernel. Under Nervo's asserted stage comparison and the established 3-exponent for S³, this implies the **strict conditional improvement**

                    c ≥ 3.

Combined with the earlier *conditional* upper bound c≤11, this gives **3≤c≤11** as a working range, not an unconditional theorem.

## 4. Exactly what remains unverified

1. **Correct the source typo / author confirmation:** Davies v2 (1.4) prints β_{6+9w/9}; we infer it is meant to be β_{(6+9w)/3}. Verify its proof covers the explicit stem-193 ζ, including its exact AN filtration.
2. **Independent resolution realization:** validate H*W¹(2), convergence, and the rank-zero β₁² product; the archived chain scripts prove a finite algebraic computation on a supplied resolution, not the identification with the Goodwillie layer.
3. **Nondivisible x:** certify β₁₀β₁⁴ is nonzero *modulo 3* in stable stem 194 and verify its stage boundary vanishes. Without x, the argument only establishes the earlier bound c≥2.
4. **Stage equivalence:** verify the Goodwillie fiber sequence, stage shifts, next-layer vanishing, and applicability of Nervo's Proposition 3.3.2 at target (200,3).

These assumptions are not silently discharged by the synthetic nonvanishing theorem. The improvement is a new two-boundary-detector route, requiring no new Goodwillie differential coefficient; it uses the **same already computed β₁² action** for both new lifts.

## Sources

- Jack Morgan Davies, *Revisiting the β₁-action on the 3-primary stable homotopy groups of spheres*, arXiv:2511.02324v2 (Theorem C (1.2), (1.4), Proposition 3.10 and Proposition 4.7). https://arxiv.org/html/2511.02324v2
- Christian Carrick and Jack Morgan Davies, *Nonvanishing of products in v₂-periodic families at the prime 3*, Advances in Mathematics 502 (2026), Theorem B (1.8) and Proposition 3.13 (underlying x₈₁ and B products). https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/carrick6.pdf
- Marco Nervo, *An abelian model for the Goodwillie tower of the circle*, arXiv:2609.31269; compare the project's handoff and original notebook for exact stage indices.
- Archived certificate `pi200_c_lower_bound_2_verification.zip` and `verify_beta1_sq_on_F176.py`; `pi200_c_lower_bound_2.md`.



---

**Recovered source:** `pi200_c_3_to_9.md`

# The 3-primary rank in π₂₀₀(S³)
  
**November 21, 2026.** Under the project's standing Goodwillie comparison, vanishing-line and lower-bound assumptions, the working interval improves to
\[
\boxed{3\leq c\leq9}.
\]
The new upper bound comes from a rank-two Moore differential. The previous estimate counted one of its images. A separate calculation reduces the Moore contribution to one zero-or-nonzero question in the sphere Adams–Novikov spectral sequence.

| Sphere differential from stem 194 and filtration 6 | Moore group order | Conditional bound on the unstable rank |
|---|---:|---:|
| Nonzero \(d_9\) | \(3^3\) | \(3\leq c\leq7\) |
| Zero \(d_9\) | \(3^5\) | \(4\leq c\leq9\) |

Throughout, \(E_r(n,f)\) uses stem \(n\) and BP Adams–Novikov filtration \(f\). Write \(M=S/3\), \(b=\beta_1\), \(B=\beta_{6/3}\), and \(a=\alpha_1\). Products in the tables use one choice of units in \(\mathbb F_3\). The conclusions use ranks. The previous lower-bound note supplies three independent classes in the Goodwillie kernel, including sphere boundary classes of exact filtrations 7 and 11, as well as the nondivisibility input described below.

## A second independent image

Consider the bottom-cell images of sphere classes \(P,Q\in E_5(195,9)\) with respective resolution names \([9-12]\) and \(v_1v_2[9-10]\). In the following identities one can take all sphere products first and then apply the bottom-cell map \(i\). The calculation in internal degree at most 220 gives

\[
 aQ=0,\qquad
 aP=\beta_2 z+B b^2x_{96},\qquad \beta_2 E_5(171,13)=0.
\]
Here \(z\in E_5(172,8)\) has leading name \([8-11]\). The last group is one-dimensional before applying \(\beta_2\). In the two coordinates of \(E_5(198,10)\), the three entries for \(aP,\beta_2 z,Bb^2x_{96}\) are \((1,2),(1,0),(0,2)\). The product \(i(Bb^4x_{75})\) in \((197,15)\) is nonzero. Its leading name is \(v_2^3v_3[15-3]\).

Belmont and Shimomura’s Lemma 3.4 gives \(d_5 x_{96}\doteq b^2x_{75}\), where \(\doteq\) means equality up to a nonzero scalar. Both \(B\) and \(\beta_2\) are permanent. Since \(d_5z\) belongs to \(E_5(171,13)\), the Leibniz rule yields
\[
 a\,d_5(iP)\doteq i(Bb^4x_{75})\ne0,\qquad
 a\,d_5(iQ)=0.
\]
The earlier nonzero image is exactly the line from \(Q\). Indeed \(\beta_{3/3}x=2Q\) for the generator \(x\in E_5(161,7)\). Toda’s \(d_5(\beta_{3/3})\doteq ab^3\) gives \(d_5(iQ)\ne0\) because the coordinates of \(i(ab^3x)\) and \(i(\beta_{3/3}y)\) are \((1,0)\) and \((1,2)\), where \(y\) spans the possible target of \(d_5x\). This works for every value of \(d_5x\). Applying \(a\) therefore distinguishes two nonzero images of the same differential. It follows that the incoming Moore \(d_5\) at \((194,14)\) has rank at least two and that its restriction to the two sphere bottom-cell classes has rank exactly two.

The accepted Moore chart has 14 classes in stem 194. Five above the vanishing line die. Two further low classes must support outgoing differentials by the previously established dimension count. Briefly, the three classes in \((193,23)\) and \((193,27)\) must die. Their two possible outgoing target dimensions in \((192,28)\) and \((192,32)\) must themselves spend one dimension hitting \((191,37)\). This leaves at least two dimensions to be hit from low stem 194. An incoming boundary cannot also support one of these outgoing differentials. Thus
\[
 m=\log_3|\pi_{194}M|\leq14-5-2-2=5.
\]
The project's exact sequence gives \(c=m+r-u-v\), where \(r=\log_3|\pi_{197}W^1(2)|\leq4\) and \(u,v\) are the base-three logarithms of the orders of the incoming and outgoing attaching-map images. This proves \(c\leq9\).

## A single sphere differential decides the Moore term

The only sphere filtrations below the project's \(E_{10}\) vanishing line in these two stems are as follows. The entries give \(E_5\) dimensions.

| Stem | Groups below the line, listed as (filtration, dimension) |
|---|---|
| 193 | (7,1), (11,1), (15,2), (19,1) |
| 194 | (6,1), (10,1), (14,2) |

The three accepted lower-bound classes use filtrations 7 and 11 of sphere stem 193 and a nonzero mod-3 reduction from sphere stem 194. The last sphere element is \(X=\beta_{10}b^4\). It has filtration at least 10 and its assumed nonzero reduction forces exact filtration 10, since the rank-two differential has removed filtration 14 and the higher groups vanish.

Two more applications of the same published differentials settle most of the remaining chart.

1. The generator in \((192,20)\) supports a nonzero \(d_5\). Up to a unit it is \(\beta_2 b^7x_{96}\), and \(\beta_2 b^9x_{75}\) has coordinates \((1,2)\) in \((191,25)\). Thus the entire \((193,15)\) group has zero outgoing \(d_5\). Its only possible incoming \(d_5\) is from the permanent filtration-10 line. Both dimensions remain on \(E_9\).
2. Put \(y=b^6x_{75}\). This class is a \(d_5\)-cycle since \(b^2x_{75}\) is a \(d_5\)-boundary. The generator in \((193,19)\) is \(\beta_4y\). By \(d_5(\beta_4)\doteq ab^2\beta_{3/3}\) its differential spans the first coordinate of \((192,24)\). The other coordinate is spanned by \(Bb^{11}\), a product of \(d_5\)-cycles. Thus \(E_9(192,24)\) is one-dimensional.
3. Ravenel’s \(d_9(a\beta_4)\doteq b^6\), multiplied by \(Bb^5\), hits the surviving class \(Bb^{11}\). The two-dimensional group \(E_9(193,15)\) consequently has a one-dimensional outgoing kernel \(K\). The class in \(E_5(194,6)\) survives to \(E_9\). Its possible incoming \(d_5\) is from the permanent image-of-\(J\) line in filtration 1, and its only outgoing \(d_5\) target is the accepted permanent line \((193,11)\).

Define \(\kappa:E_9(194,6)\to K\) to be the incoming \(d_9\). Both domain and codomain are lines. If \(\kappa\ne0\), both lines disappear. If \(\kappa=0\), both survive. Indeed, for \((194,6)\) the potential \(d_{13}\) target \((193,19)\) has already died. Every higher possible target is above the vanishing line or empty. For \((193,15)\), every target from \(d_{13}\) onward is above the line, and the remaining possible source in \((194,2)\) is zero. This exhausts the sphere pages in the two stems.

To count the abutment, use
\[
 0\longrightarrow\pi_{194}^S/3\longrightarrow\pi_{194}M
 \longrightarrow\pi_{193}^S[3]\longrightarrow0
\]
at the prime 3. In stem 193 the two earlier elements are killed by 3 and have exact filtrations 7 and 11. A possible third line in filtration 15 is the final nonzero graded piece and hence also lifts to an element killed by 3. In stem 194 the only possible hidden extension would make the filtration-10 generator \(X\) divisible by 3 from filtration 6. Its nonzero mod-3 reduction, an explicit input of the earlier lower bound, excludes this. The two sphere contributions are therefore 2 and 1 when \(\kappa\ne0\), and 3 and 2 when \(\kappa=0\). This proves the two asserted values of \(m\).

## A fourth unstable class in the zero branch

When \(\kappa=0\), the surviving filtration-15 line of sphere stem 193 supplies another element of the Goodwillie kernel. The point is to realize this particular survivor as a product that has a Moore lift with controlled boundary.

Multiplication by \(b^3\) on \(E_5\) has the following matrices in the resolution bases.

| From | To | Matrix |
|---|---|---|
| (163,9) | (193,15) | \(I_2\) |
| (162,14) | (192,20) | \((1)\) |
| (162,18) | (192,24) | \(I_2\) |
| (163,13) | (193,19) | \((1)\) |

These rows imply that the first map remains an isomorphism on \(E_9\). Naturality and the second row force its entire source to be a \(d_5\)-cycle, and an incoming boundary there would multiply to a boundary in \((193,15)\), which has none. The third map is injective on \(E_9\). Indeed every \(d_5\)-boundary at its target lifts to a boundary by the fourth row, and the third row is injective on \(E_5\).

Choose the preimage at \((163,9)\) of a nonzero permanent class in \(K\). The injection just established forces its \(d_9\) to vanish. From \(d_{13}\) onward its possible targets have filtration at least 22 in stem 162 and vanish by the project's \(23f>n+331\) line. An incoming differential cannot kill this preimage while its product survives. We obtain \(t\in\pi_{163}^S\) with \(tb^3\) of exact filtration 15 in stem 193.

The element \(tb\in\pi_{173}^S\) is killed by 3, so it has a Moore lift in \(\pi_{174}M\). Multiplying that lift by \(b^2\) gives an element of \(\pi_{194}M\) with Moore boundary \(tb^3\). The prior calculation \((\pi_{176}W^1(2))b^2=0\) puts this lift in the Goodwillie kernel by the same precomposition argument used for the filtration-7 and filtration-11 lifts. The three Moore boundary images are independent because all three have order 3 and distinct exact filtrations. The fourth kernel element is the earlier bottom-cell reduction of \(X\), which has zero Moore boundary. This proves \(c\geq4\) in this branch.

## Finite inputs and scope

The accompanying script checks 22 local product identities against the raw product payloads, using the extended sphere-coefficient resolution through internal degree 220. The earlier baseline and its unstable comparisons remain hypotheses. The two-branch calculation additionally uses the stated exact filtrations, order-three representatives, and nondivisibility from the earlier lower-bound note.

The native computation uses coefficients modulo \(3^{40}\). At each checked bidegree the verifier counts the number \(g\) of cyclic summands in sphere Ext from the mod-3 coefficient exact sequence. The number of Moore generators at \((n,f)\) is \(g(n,f)+g(n-1,f+1)\). The normalized cobar filtration bound \(4f\leq n+f\) starts this recursion at fixed internal degree. The verifier checks the relevant raw finite-coefficient groups have exponent three and that only \(g\) basis vectors lie at or below the largest Moore auxiliary filtration. Under the filtered coefficient comparison used by the project, every higher vector reduces to zero. The bottom-cell map has rank \(g\) by exactness and factors through these finite coefficients. Hence their reduction has precisely the sphere bottom-cell image, and the low vectors give coordinates on it. Exponent three in the raw group also excludes a higher-order cyclic summand in the corresponding sphere Ext, since its quotient by \(3^{40}\) injects into that raw group. Every discrepancy between an exported product and its raw payload in the 22 identities is above the target Moore filtration cutoff. No global differential solver is required for the deductions.

The remaining unknowns for the unstable rank include \(\kappa\), the order of the ordinary layer group in stem 197, and the attaching-map images. Deciding \(\kappa\) alone settles the Moore term exactly.

**References.** E. Belmont and K. Shimomura, *Beta families arising from a v₂⁹ self-map on S/(3,v₁⁸)*, Algebraic & Geometric Topology 23 (2023), Lemmas 2.5, 2.6, 3.4, 5.3 and Table 6. [Paper](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/belmont-shimo.pdf). E. Belmont and G. Wang, [prime-3 ANSS data and product conventions](https://github.com/ebelmont/ANSS_data). The Goodwillie comparison, the vanishing-line application, and the prior filtration and nondivisibility assumptions are those recorded in the project's November 21 upper- and lower-bound notes.



---

**Recovered source:** `pi200_c_3_to_7.md`

# The 3-primary rank in π₂₀₀(S³) lies between 3 and 7

**November 21, 2026.** Write \(M=S/3\) for the mod-3 Moore spectrum and \(F=W^1(2)\) for the second layer. On the standing hypotheses of the project's previous 3-to-9 calculation, the sphere differential that distinguished its two branches is nonzero. Consequently
\[
  |\pi_{194}M|=27,\qquad 3\le c\le 7.
\]
There is a further restriction. Let \(r=\log_3|\pi_{197}F|\) and \(u=\log_3|\mathrm{im}(\partial:\pi_{195}M\to\pi_{197}F)|\). Then
\[
 c=3+r-u,\qquad 1\le r\le4,\qquad u\in\{0,1\}.
\]
Thus equality at the lower endpoint requires a layer of order three and an attaching map onto that layer. Below, sphere and Moore Adams–Novikov bidegrees use (stem, filtration). The ordinary mod-3 Adams filtration is identified explicitly when used.

## The sphere differential

Put \(b=\beta_1\) and \(h=\alpha_1\beta_4\). Ravenel's differential gives \(d_9h\doteq b^6\), where \(\doteq\) allows a nonzero scalar. The previous note found a line \(K=\ker(d_9:E_9(193,15)\to E_9(192,24))\) inside a two-dimensional space. The unresolved differential was
\[
  \kappa:E_9(194,6)\longrightarrow K.
\]
Its domain is generated by \(g\). Both coordinates of \(E_5(193,15)\) survive to \(E_9\), and the line \(E_5(194,10)\) is permanent. These are inputs from the preceding note.

The following multiplication matrices are from the sphere calculation through internal degree 240. Columns correspond to source coordinates. The entries lie in \(\mathbb F_3\).

| Factor | Source | Target | Matrix |
|---|---|---|---|
| \(b^4\) | (153,7) | (193,15) | \(\begin{pmatrix}0&1&0\\2&0&1\end{pmatrix}\) |
| \(b^4\) | (152,12) | (192,20) | \((1)\) |
| \(b^4\) | (152,16) | (192,24) | \(I_2\) |
| \(b^4\) | (153,11) | (193,19) | \((1)\) |
| \(b^2\) | (193,15) | (213,19) | \(I_2\) |
| \(b^2\) | (194,10) | (214,14) | \((1)\) |
| \(b^2\) | (194,6) | (214,10) | \((1)\) |

**Lifting the kernel.** Choose \(0\ne k\in K\). The first two rows provide an \(E_9\) preimage \(t\) with \(b^4t=k\). Indeed, pick an \(E_5\) preimage. Its \(d_5\) vanishes by injectivity of the second row and the fact that \(d_5 k=0\). It cannot be an incoming boundary since its image is nonzero on \(E_9\). The third row remains injective on \(E_9\). Every incoming \(d_5\)-boundary at its target lifts to an incoming boundary at its source by the fourth row, and the third row is already injective on \(E_5\). It follows that \(d_9t=0\) from \(b^4d_9t=d_9k=0\).

**Detecting the differential.** The fifth row sends \(k\) to a nonzero class on \(E_9\). The only incoming \(d_5\) at \((213,19)\) would come from \((214,14)\), and the sixth row generates this group from a permanent cycle. Thus \(b^6t=b^2k\ne0\) on \(E_9\). Leibniz gives
\[
   d_9(ht)\doteq b^6t\ne0.
\]
The entire \(E_5(214,10)\) is one-dimensional, generated by \(b^2g\) by the last row. Since \(ht\) is nonzero there on \(E_9\), it is a nonzero multiple of \(b^2g\) on that page. Therefore \(b^2d_9g=d_9(b^2g)\ne0\). In particular \(\kappa\ne0\).

In the sphere Moore-cofiber sequence the survivors now contribute one factor of 3 from \(\pi_{194}^S/3\) and two from \(\pi_{193}^S[3]\), so \(|\pi_{194}M|=27\). The three independent Moore elements of the previously accepted lower bound are all in the outgoing Goodwillie kernel. They exhaust a group of order 27, so the map \(\partial:\pi_{194}M\to\pi_{196}F\) is zero. The stage exact sequence then gives \(c=3+r-u\). The archived layer chart gives \(r\le4\).

## The incoming attaching map has image of order at most three

Use \(i:S\to M\) for the bottom cell and \(j:M\to\Sigma S\) for the pinch. Here all spectra and sphere homotopy groups are localized at 3. The sphere group in stem 194 has order 3 and is generated by \(X=\beta_{10}b^4\). Since \(\beta_{10}\) is killed by 3, it has a Moore lift in degree 155. Multiplying this lift by \(b^4\) lifts \(X\) to \(\pi_{195}M\). Its Goodwillie boundary is zero. Before multiplication, the boundary is in \(\pi_{157}F\) of ordinary Adams filtration at least six. Multiplication by \(b^4\) adds at least eight, and stem 197 has maximum filtration nine. The stable operation of degree 40 is represented on the highly suspended source spheres here.

It remains to bound the boundary on the image of \(i_*:\pi_{195}^S\to\pi_{195}M\). The possible sphere Adams–Novikov filtrations below the project's \(E_{10}\) line are 1, 5, 9, 13 and 21, of dimensions 1, 1, 2, 1 and 2. Filtration 9 supports the earlier rank-two \(d_5\). Both dimensions of filtration 21 must hit \((194,26)\) by \(d_5\). Those two target dimensions are above the \(E_{10}\) line, their outgoing \(d_5,d_9\) slots are empty, and the competing incoming \(d_9\) source \((195,17)\) is empty.

* The filtration-one image-of-\(J\) generator is represented, up to a unit, by \(jv_1^{49}i\). Here \(v_1:\Sigma^4M\to M\) is the Adams self-map. In the stable adjoint of the bottom-cell image, keep the ten rightmost copies as precompositions of highly suspended Moore spaces. The smallest Moore suspension among these is 158, so these degree-four maps and the bottom-cell inclusion have space-level representatives. Postcompose the remaining map with the based Goodwillie boundary first. By adjunction into the layer spectrum each of the ten precompositions raises ordinary mod-3 Adams filtration by at least one, since \(v_1\) induces zero in mod-3 cohomology. The resulting class vanishes in stem 197.
* The filtration-13 generator is \(b^2\) times the generator in \((175,9)\). The latter is permanent. The incoming slots \((176,4),(176,0)\) and the outgoing slots \((174,14),(174,18)\) are empty. From \(d_{13}\) onward the targets are above the line. Thus if the filtration-13 class survives it is an actual \(b^2\)-multiple, and there is no surviving higher filtration to correct. Its boundary is zero because \((\pi_{177}F)b^2=0\). To see this, the first multiplication by \(b\) lands in ordinary filtration at least six in stem 187, hence at least seven by the gap in that stem. The Yoneda multiplication from filtration seven in stem 187 to filtration nine in stem 197 has coefficient zero. Filtration ten in stem 197 vanishes.

Only the one-dimensional filtration-five quotient can contribute. Together with the explicit zero-image lift of \(X\), this proves \(u\le1\), independently of additive extensions in the source.

## A nonzero filtration-five layer class

Write \(A_2(n,s;Y)\) for the ordinary mod-3 Adams term in stem \(n\) and filtration \(s\) of a spectrum \(Y\). Let \(k\) span \(A_2(82,2;S)\). A chain-map calculation in the Steenrod resolutions gives
\[
  A_2(115,3;F)\cdot k\longrightarrow A_2(197,5;F),
  \qquad (1,0)
\]
in the two source coordinates. Take \(w\) to be the first source class and \(y=wk\ne0\). Both source classes have zero product with the Bockstein \(a_0\).

We use a map out of the Moore spectrum to realize this product. The topological inputs are given here so that this refinement can be checked separately from the interval.

1. **The bottom-cell image of \(k\) is permanent in the ordinary Moore Adams sequence.** In the sphere BP Adams–Novikov sequence, the 3-primary 81-stem is \((\mathbb Z/3)^2\), both generators in exact filtration 3 by Belmont–Shimomura, Lemma 3.3. The 82-stem has \(\beta_{6/3}\) in filtration 2 and a filtration-10 line. The latter is killed by \(d_5(\beta_2 x_{57})\doteq\beta_2^2b^3\), nonzero in the product calculation. Thus \(\pi_{82}M\) has order 27. The bottom-cell image of \(\beta_{6/3}\) has exact BP filtration 2 by the coefficient exact sequence on \(E_2\) and the absence of incoming differentials there. Every element of BP filtration at least 6 maps under the pinch to filtration at least 6 in stem 81, which is zero. It would therefore belong to the bottom-cell line of exact filtration 2. Hence the entire Moore group is accounted for in BP filtration 2. All three entries in \(E_2(82,2;M)\) survive.
   
   One of these entries, \([2\! -\! 6]\), has auxiliary filtration 2 and leading coefficient 1. In the minimal BP resolution its reduction modulo \(I=(3,v_1,v_2,\ldots)\) is a nonzero basis vector in \(\operatorname{Ext}_P^{2,84}(\mathbb F_3,\mathbb F_3)\), where \(P\) is the polynomial part of the dual Steenrod algebra. This is the reduction-to-the-minimal-\(P\)-resolution property used in the computation. Under the map from the BP to the mod-3 Adams spectral sequence the vector maps into the bottom cell. On cobars the inclusion of the polynomial part with bottom-cell coefficient has a left inverse: project the dual Steenrod algebra onto \(P\) by killing the exterior generators, then project the restricted Moore comodule onto its bottom cell. The latter projection is a comodule map because the only top-to-bottom coaction term contains \(\tau_0\). Thus the image is nonzero and equals \(i_*k\) up to a unit. No incoming ordinary differential can hit filtration 2 here: its only possible source is the empty filtration-zero group in stem 83. Comparison with the permanent BP class gives the asserted permanence.

2. **The factor \(w\) extends to a permanent class on \(T=\operatorname{Map}(M,F)\).** The mod-3 cohomology extension for the two cells of the dual Moore spectrum supplies an Ext sequence with connecting map multiplication by \(a_0\). Since \(a_0w=0\), \(w\) lifts in the same filtration to \(A_2(115,3;T)\). Possible outgoing targets lie in stem 114 and filtration at least 5. They vanish because both stems 114 and 115 of \(F\) have maximum filtration 4. Possible incoming sources lie in stem 116 and filtration at most 1. They vanish because stems 116 and 117 of \(F\) have minimum filtration 2. The lift realizes a map \(\Sigma^{115}M\to F\).
   
3. **Evaluation realizes \(y\).** Pair the two permanent classes under \(T\wedge M\to F\). At \(E_2\) the product is \(wk=y\) by restriction to the bottom cell. Its incoming sources in stem 198 would have filtration at most 3, and that stem starts in filtration 4. Hence \(y\) is a nonzero \(E_\infty\)-class in stem 197. This yields \(r\ge1\).

## A concrete test of the lower endpoint

If the sphere filtration-5 generator in stem 195 is an actual \(b\)-multiple modulo the filtration-13 subgroup, then \(c\ge4\). Indeed every \(b\)-multiple in \(\pi_{187}F\cdot b\) has ordinary filtration at least 6 in stem 197. The source starts in filtration 3, and the product from filtration 3 to filtration 5 has coefficient zero. The other possible attaching inputs have already been killed. Thus the attaching image cannot contain the exact-filtration-5 class \(y\).

In \(E_5(185,3)\) choose coordinates \(e_0,e_1\) with \(be_0=0\) and \(be_1\) generating \(E_5(195,5)\). Both classes reach \(E_9\), since \(b:E_5(184,8)\to E_5(194,10)\) is injective and the target line in filtration 10 is permanent. There are no incoming differentials to filtration 3. The only possible outgoing differential for \(e_0,e_1\) from this point is \(d_9:E_9(185,3)\to E_9(184,12)\). The \(d_{13},d_{17}\) targets are absent, and the later ones are above the line. The target of \(d_9\) has dimension at most one. Indeed \(E_5(184,12)\) has dimension two, and \(b\) maps the filtration-7 source in stem 185 nontrivially into the earlier injective rank-two \(d_5\) in stem 195. Therefore at least one dimension in \((184,12)\) is already a \(d_5\)-boundary.

It follows that \(c=3\) requires this \(d_9\) to have kernel **exactly** \(\mathbb F_3e_0\). For any other kernel a permanent preimage of the filtration-5 generator exists, yielding \(c\ge4\). This particular kernel has not been decided. Independently, \(c=3\) requires the ordinary layer differential \(d_2:A_2(198,7;F)\to A_2(197,9;F)\) to be nonzero. Otherwise the two classes in stem 197 of filtrations 8 and 9 have no outgoing target, and share at most one possible incoming source, the filtration-4 line in stem 198. At least one then survives alongside \(y\), giving \(r\ge2\) and \(c\ge4\).

## Scope and reproduction

The numerical upper bound uses the standing unstable Goodwillie comparison, the sphere and Moore chart identifications, the project's \(E_{10}\) vanishing line \(23f>n+331\), and the accepted three kernel elements with their filtration and nondivisibility data. The structural refinements involving \(F\) use the archived ordinary Steenrod resolution and convergence as well. The value of \(c\) and the remaining attaching coefficient are open in this calculation.

The accompanying archive includes the sphere chart through internal degree 240, local raw finite-coefficient and Moore comparison data, and the archived layer resolution for the four new Yoneda products. Run `python3 verify.py` and `python3 layer/verify_layer.py` after extraction. These tests check 18 product identities across 43 local sphere groups, 97 multiplication-by-three rows, and the four indicated layer products. They verify the new finite input to the arguments. The 3-to-9 note supplies the preceding rank-two differential and the two-branch abutment argument.

**References.** E. Belmont and K. Shimomura, *Beta families arising from a v₂⁹ self-map on S/(3,v₁⁸)*, especially Lemmas 2.5, 3.3 and 5.3 and Table 6. [Published paper](https://msp.org/agt/2023/23-9/agt-v23-n9-p09-s.pdf). G. Wang, *Computations of the Adams–Novikov E₂-term*. [Paper](https://doi.org/10.1007/s11401-021-0277-2). M. Nervo, *An abelian model for the Goodwillie tower of the circle*. [Preprint](https://arxiv.org/abs/2609.31269).



---

**Recovered source:** `pi200_c_exact_reduction.md`

# The 3-primary rank of \(\pi_{200}(S^3)\) is reduced to one stable Adams class

November 21, 2026

Let \(A_r(n,s;X)\) denote the ordinary mod-3 Adams spectral sequence of a spectrum \(X\), in stem \(n\) and filtration \(s\). Thus \(d_r\) goes from \((n,s)\) to \((n-1,s+r)\). Write \(S\) for the 3-local sphere spectrum, \(M=S/3\), and \(F=W^1(2)\) for the second layer in the project's Goodwillie comparison. All lengths below are base-three logarithms of orders.

**Conditional theorem.** On the standing hypotheses of the project's \(3\)-to-\(7\) calculation,
\[
 \left|\pi_{197}F\right|=81,\qquad
 \boxed{\displaystyle c=7-\dim_{\mathbb F_3}A_{11}(195,9;S).}
\]
The group on the right has dimension zero or one. Its generator on \(A_2\) will be denoted \(P\). There are no possible incoming differentials, and \(P\) survives to \(A_6\). The following are the two numerical conclusions.

| Result in the ordinary sphere Adams spectral sequence | \(c\) |
|---|---:|
| \(P\) supports a nonzero differential on one of pages \(6,7,9,10\) | 7 |
| \(P\) survives all four pages | 6 |

The unresolved datum is an actual stable homotopy differential. The comparison with \(BP\) proves survival through \(d_5\). It does not calculate \(d_6(P)\).

## Standing hypotheses and the order calculation

I use the project's Goodwillie comparison in this degree, its sphere and Moore chart identifications and convergence, its \(BP\)-Adams–Novikov vanishing region \(23f>n+331\) from \(E_{10}\), and the three kernel classes with their earlier nondivisibility data. In particular the previous sphere \(d_9\) calculation gives \(|\pi_{194}M|=27\), the outgoing attaching rank is zero, and the only possible incoming image is the bottom-cell image of one sphere class in \(BP\) filtration five. The preceding note also supplies permanence of the filtration-five class of \(F\) in stem 197. These are inputs. No fresh verification of the earlier unstable comparison is claimed here.

With \(u=\log_3|\operatorname{im}(\pi_{195}M\to\pi_{197}F)|\), the two consecutive boundary maps in the tower give
\[
 c=3+\log_3|\pi_{197}F|-u,\qquad u\in\{0,1\}.
\]
This is an order identity from the long exact sequence. Any hidden extensions inside a layer preserve that order. The exponent-three theorem for the 3-primary homotopy of \(S^3\) identifies the order exponent of the final group with \(c\).

## All four layer classes survive

The local ordinary \(A_2\) chart is as follows. Each listed group has dimension one unless a multiplicity is indicated.

| Stem | Nonzero filtrations of \(F\) |
|---:|---|
| 196 | \(5,6,9\) (dimension two in filtration 9) |
| 197 | \(4,5,8,9\) |
| 198 | \(4,7,9\) |

The computations below use natural maps of spectra, the Leibniz rule for spectral sequences, and exact linear algebra over \(\mathbb F_3\). The finite resolutions compute the cohomology maps and products on \(A_2\). The arguments give their implications for the later pages.

**1. The incoming \(d_2\) and \(d_4\) vanish.** Let \(C(m,\ell)\) be the parity-\(m\) stable summand of \(\Sigma^{-2m}(\mathbb{CP}^{m+2\ell}/\mathbb{CP}^{m-1})_{(3)}\) under complex conjugation. Its cells have degrees \(4j\), \(0\le j\le\ell\). The reduced powers are \(P^a e_j=\binom{m+2j}{a}e_{j+a}\), and the Bockstein is zero. Dualizing the top pinch and smashing with \(F\) gives
\[
 f_{m,\ell}:F\longrightarrow Q(m,\ell)=\Sigma^{4\ell}\mathrm{Map}(C(m,\ell),F).
\]
For \((m,\ell)=(13,12)\) the induced map kills \(A_2(198,7;F)\) and detects \(A_2(197,9;F)\). Thus \(d_2:(198,7)\to(197,9)\) is zero. For \((m,\ell)=(7,13)\) the map kills \((198,4)\) and detects \((197,8)\). The earlier incoming sources \((198,6)\) and \((198,5)\) in this comparison target vanish. The detected class has zero outgoing by naturality from \(F\). This proves \(d_4:(198,4)\to(197,8)\) is zero.

**2. The incoming \(d_5\) also vanishes.** Take \(Q=Q(2,2)\). In \(Q(198,4)\) the image of the possible source is \(v b_2\), with \(v\) in \((92,2)\) and \(b_2\) the permanent order-three sphere class in ordinary bidegree \((106,2)\). The class \(v\) comes from \(F\), and \(F(91,4)\) maps to zero in \(Q\), so \(d_2v=0\). All its other possible targets are empty. This product has zero outgoing differential on every page where it is defined.

It remains to show that the image of the target \(z\in F(197,9)\) stays nonzero through \(A_5(Q)\). The map from \(F\) gives the coordinate \((0,1)\) in \(Q(197,9)\). The projection to \(\Sigma^8 F\) gives row \((1,0)\) on both \(Q(198,7)\) and \(Q(197,9)\). The nine signed Leibniz equations in the certificate have sum
\[
 d_2^F(190,7)+d_2^S(11,1)=0
\]
in the specified one-dimensional coordinates. The second coefficient is nonzero by Nakamura's \(d_2(h_1)=\pm a_0b_0\). Thus a source from \(Q(198,7)\) with nonzero first coordinate has image with nonzero first coordinate. The complementary source comes from \(F\) and has zero \(d_2\) by step 1. No \(d_2\) hits \((0,1)\). The possible \(d_3\) source \(Q(198,6)\) is zero.

The possible \(d_4\) source is the product \(w h_3\), with \(w\in Q(91,4)\) and \(h_3\in A_2(107,1;S)\). Here \(a_0w=0\), so \(w\) lifts to the same filtration in \(\mathrm{Map}(M,Q)\). Its outgoing targets there are zero by the filtration bounds on \(Q\) in stems 90 and 91. A boundary would restrict to a boundary on \(w\) in \(Q\), whose sole possible source is the \(d_2\)-cycle \(v\). On the Moore side, \(b_2\) has order three and exact filtration two. It therefore lifts to \(\pi_{107}M\) under the pinch in filtration at most two. The only nonzero ordinary Moore slot there through filtration two is the filtration-one bottom-cell image of \(h_3\). Pairing the two lifts under evaluation gives the product in \(Q\). It has zero \(d_4\) if it reaches that page. Consequently \((0,1)\) survives to \(A_5(Q)\). Naturality with \(v b_2\) forces \(d_5:(198,4)\to(197,9)\) in \(F\) to be zero. Together with the standing filtration-five class, filtrations 5, 8 and 9 in stem 197 are now permanent. The classical inputs for this step are Nakamura's Theorem 2.1 and Ravenel's discussion of \(b_2\) in Chapter 6, §4 and Table 7.5.3.

**3. The last outgoing \(d_5\) is zero.** Write \(x\in F(197,4)\). The two restrictions below use the same bases for \(F\). In \(F(196,9)\) there is no earlier incoming boundary since \(F(197,7)=F(197,6)=0\) and \(F(197,5)\) is permanent. Thus its \(A_5\)-term is a subspace of the original two-dimensional vector space, and the following lines can be intersected there.

| Comparison | Restriction on \(d_5x\) in \(A_2(196,9;F)\) |
|---|---|
| Skeletal quotient of the lens spectrum | \(\mathbb F_3(1,0)\) |
| Cofiber of \(\alpha_1\) | \(\mathbb F_3(2,1)\) |

For the first restriction use \(Y=\Sigma^2\widetilde{B\Sigma_3}\) and the stunted lens spectrum \(T=\Sigma^{-2}S^5(1)\). The quotient \(Y\to T\) followed by the Gray boundary \(T\to F\) consists of stable maps. The transfer of Adams filtration one on \(Y(197,4)\) is the row \((1,2)\) to \(S(195,5)\), and on \(Y(196,6)\) it is the unit \(2\) to \(S(194,7)\). The sphere \(d_2\) between these groups is nonzero by the algebraic Novikov row for \([5\!-\!21]\) and the odd-primary \(d_2\) comparison. Thus the \(d_2\)-kernel on \(Y(197,4)\) is spanned by \((1,1)\). The quotient to \(T(197,4)\) has row \((1,1)\) and is nonzero on this vector. The \(d_3\) targets for \(Y,T\) vanish. The map on the \(d_4\) targets \(Y(196,8)\to T(196,8)\) is zero. This gives an \(A_5\)-lift of \(x\) from \(T\) and also proves that \(x\) reaches \(A_5\). On the \(d_5\) target, \(T\to F\) has matrix \(\left(\begin{smallmatrix}1&0\\0&0\end{smallmatrix}\right)\).

For the second restriction let \(B=C\alpha_1\) have cells 0 and 4, and put \(Q_\alpha=\Sigma^4 D B\wedge F\). The image of \(x\) is the product of a \((91,2)\) cycle with \(b_2\). The low cycle has vanishing \(d_2\) by the map from \(F\) and has no later target. The target comparison sends \((u,v)\) to \((0,u,v)\). Two Leibniz identities force every incoming \(d_2\)-boundary here to lie on \((0,2,1)\). The \(d_3\) source is zero. Of the two possible \(d_4\) sources, one comes from the permanent \(F(197,5)\). The other is the image of \(F(190,4)\) under a coextension of \(\alpha_1\) across \(B\), which exists because \(\alpha_1^2=0\). Two further Leibniz identities give \(d_2F(190,4)=0\) and \(d_2F(189,8)=-d_2S(11,1)\ne0\). Hence \(F(190,4)\) has an empty \(d_3\) target and its \(d_4\) target has already died. This excludes both incoming \(d_4\)'s in \(Q_\alpha\) and proves the second restriction.

The intersection is zero. All later targets out of \(x\) vanish, and it has no incoming source. The four length-one associated graded pieces in stem 197 now give \(|\pi_{197}F|=3^4\).

## The attaching coefficient

The earlier sphere and Moore analysis leaves at most one class \(z\) to test, in \(BP\)-filtration five of sphere stem 195, modulo inputs already known to have zero image. Its Thom reduction in filtration five vanishes. Ordinary filtrations 6, 7 and 8 are empty. The image-of-\(J\) generator has ordinary filtration greater than 10 from its \(v_1^{49}\) presentation. A possible \(BP\)-filtration-13 class has ordinary filtration at least 13. The sole ordinary class in filtration 10 is killed by \(d_2[8\!-\!13]=v_0[9\!-\!12]\). Consequently \(P\), if permanent, detects an exceptional \(z\) of exact ordinary filtration nine. If \(P\) dies, each possible \(z\) has filtration at least eleven or is absent.

Here is the effect on the attaching map. Twice loop the bottom-cell boundary and take its stable adjoint. On \(QS^1\) it factors on homotopy as the third James–Hopf map \(j_3\) followed, after suspension, by a stable map \(g:\Sigma D_3S^1=Y\to F\). Indeed the relevant Goodwillie approximation is cubic on the first nonzero homogeneous layer. The linear component is zero since \(\pi_2F=0\), and the quadratic extended power of \(S^1\) vanishes at 3. The Snaith splitting gives the cubic projection.

The cubic projection lowers ordinary Adams filtration exactly one on nonzero elements of this finite positive sphere stem. For the lower estimate, in a sequence of \(s\) maps of two-stage fiber sequences with mod-3 homology-zero maps on both ends, the composite middle map has filtration at least \(s-1\). To see this, if the layers are \(A_i\to B_i\to C_i\) and \(J=\mathrm{fib}(S\to H\mathbb F_3)\), pass after the first step to \(B_i\times_{C_i}(J\wedge C_i)\). After smashing with \(H\mathbb F_3\) these objects split naturally as the sum of their two ends, because \(H\mathbb F_3\wedge J\to H\mathbb F_3\) is null as a module map. The remaining \(s-1\) middle maps are homology-zero. Apply this to the odd summand of the cubic tower, whose ends are the linear and cubic layers. For equality, Kuhn's Whitehead theorem supplies a stable map \(h\) of filtration at least one for which \(hj_3\) acts by an automorphism on the positive sphere stem. It preserves every Adams-filtration subgroup and is bijective on each by finiteness. Equality follows.

Gray naturality identifies the restriction of the boundary with the looped boundary for \(S^5\) followed on the layer by \(T\to F\). The latter is an isomorphism on \(H_{13}\) by its stable fiber sequence. The \(S^5\) boundary has nonzero image on \(\beta Q^3[x_4]\) in degree 15, since its target is 14-connected and its fiber has \(H_{15}=0\) in the comparison range. Three homology suspensions take \(\beta Q^3[x_1]\) to this class. Hence \(g^*\) is nonzero on \(H^{13}\). In internal degrees through 208 the Steenrod-module map \(H^*F\to H^*Y\) is determined up to a unit by this bottom coefficient. The normalized resolution map is the unit on \(A_2(197,8)\). The target is permanent by the layer computation. Thus an exceptional \(z\) of exact filtration nine gives a nonzero attaching image in filtration eight. If \(z\) has filtration at least eleven, its image has filtration at least ten, where \(F\) is zero. This proves
\[
 u=\dim_{\mathbb F_3}A_\infty(195,9;S).
\]
The certificate includes the detailed polynomial factorization, the two-stage filtration lemma, the geometric identification of the cohomology map, and the chain calculation.

## The final ordinary sphere calculation has a finite cutoff

The sphere \(BP\)-class with unit leading term \([9\!-\!12]\) maps to \(P\). The inclusion of the polynomial cobar into the full dual Steenrod cobar has a left inverse given by killing the exterior generators. Sparseness in \(BP\) gives survival through \(d_4\). Both possible \(BP\) targets of \(d_5\) in \((194,14)\) have coefficients in \((3,v_1,v_2,\ldots)\). Their Thom reductions vanish. By naturality \(d_5P=0\), even though its \(BP\) preimage supports a nonzero \(d_5\). Stem 196 has zero ordinary \(A_2\) in filtrations at most seven, so \(P\) has no incoming differential.

For the outgoing targets we obtain the following upper bounds from the odd-primary algebraic Novikov chart. In each row the target has ordinary dimension at most one after \(d_2\). The names identify its possible associated graded class.

| Ordinary page | Target filtration in stem 194 | Chart label |
|---:|---:|---|
| 6 | 15 | \(v_3[14\!-\!9]\) |
| 7 | 16 | \(v_2^6[10\!-\!6]\) |
| 9 | 18 | \(v_2^3v_3[14\!-\!3]\) |
| 10 | 19 | \(v_2^9[10\!-\!0]\) |

One extra algebraic slot occurs in filtration 26. Its sole ordinary \(A_2\) generator is the Thom image of \([26\!-\!8]\). On the standing \(BP\) chart the \(d_5\) from \((195,21)\) is onto \((194,26)\). Both of its source vectors, \(v_2[21\!-\!9]\) and \(v_2^3[21\!-\!5]\), have zero Thom reduction. Thus the image of \([26\!-\!8]\) is already zero on ordinary \(A_5\). This eliminates page 17.

**Why the list is exhaustive.** At an odd prime the split Cartan–Eilenberg description identifies the ordinary sphere \(A_2\) with the sum of the algebraic Novikov input groups. In the corresponding grading the leading part of the ordinary \(d_2\) is the algebraic \(d_2\). Hence the dimension of ordinary \(A_3\) in any bidegree is bounded above by the dimension after taking homology with that algebraic differential. Further terms in the ordinary \(d_2\) can only reduce this bound.

Mori's Theorem 1 gives \(A_2(194,s;S)=0\) for \(s>48\). Apply it to a sphere of large odd dimension, for example 401. In relative stems \(193,194,195\), every lambda-algebra word already meets the first-index instability bound, so the calculation agrees with the stable one. At prime three the relative stem 194 has \(\varphi_{401}(194)=48\). The exceptional towers in Mori's quotient \(T(N)\) have relative stem zero or \(4i-1\), so none occur here.

The algebraic chart uses coefficients modulo \(3^{40}\). The following argument accounts for the upper edge of its range. Write \(a\) for polynomial-cobar degree, \(k\) for ideal degree, \(t\) for the \(BP\) internal degree, and \(s=a+k,\ n=t-a\). Write \(G_k=\mathrm{gr}_I^k BP_*\). There is an exact sequence of polynomial-part comodules
\[
 0\to G_{k-40}\xrightarrow{q_0^{40}}G_k
   \to\mathrm{gr}_I^k(BP_*/3^{40})\to0
\]
with negative subscripts zero. Its Ext sequence shows that the kernel of integral-to-finite comparison at \((n,s)\) comes from \(q_0^{40}\) on \((n,s-40)\), and its cokernel from the kernel of \(q_0^{40}\) on \((n-1,s-39)\), with the matching \(a,t\).

The ordinary Ext calculation gives the first nonzero filtrations in stems \(193,194,195\) as \(9,7,5\) respectively, each one-dimensional, and the next single filtration is empty in each case. Thus \(q_0\) kills each of these three low classes. The comparison is an isomorphism for stem 194 through filtration 47, and for the incoming stem 195 through filtration 45. In \((194,48)\) the one finite-coefficient vector is accounted for by the cokernel from \((193,9)\). The integral group there is zero. Naturality of algebraic \(d_2\) now bounds integral homology through 47 by the finite-coefficient homology. All needed \(BP\) internal degrees are at most 240 by \(t=n+a\equiv0\bmod 4\). The script counts the paired sources as well as the paired targets. The only remaining target filtrations at or above 15 are \(15,16,18,19,21,23,26,29\), before excluding 26 as above.

**Two algebraic \(d_3\)'s remove filtrations 21 and 23.** Work over \(\mathbb C\) in the 3-complete motivic Adams sequence. On \(A_2\), a class with polynomial-cobar degree \(a\) and ideal degree \(k\) in stem \(n\) generates a free \(\mathbb F_3[\tau]\)-summand of top weight \((n+a)/2\). Reduction modulo \(\tau\) gives the algebraic Novikov comparison. Realization inverts \(\tau\). For a top generator of ideal degree \(k\), a possible term of \(d_r\) has ideal degree \(i\le k+r-1\) with \(i\equiv k+r-1\bmod 4\), by internal degree and weight. Thus if \(k=1\), both \(d_2\) and \(d_3\) can have only their top-weight target terms. This degree observation applies to the motivic differential on a lift. To use it after realization one must also exclude earlier boundaries of powers of the target. These facts follow from the comparison diagram and the weight calculation in Wang–Zhang, §§2–3.

The algebraic \(d_3\) from \(v_3[17\!-\!7]\) at \((195,18)\) hits \(v_2^3[18\!-\!7]\) at \((194,21)\). Its top source is a motivic \(d_2\)-cycle by \(k=1\) and survives modulo \(\tau\). The target is the only ordinary \(A_2\) class in that slot and the earlier incoming source \((195,19)\) is empty. No power of the target can be an earlier boundary, so the motivic \(d_3\) remains nonzero on realization.

The algebraic \(d_3\) from \(v_3[22\!-\!4]\) at \((194,23)\) hits \(v_1v_2v_3[23\!-\!1]\) at \((193,26)\). Again the source has \(k=1\). In the earlier incoming source \((194,24)\), there are three algebraic generators. Two support algebraic \(d_2\)'s with independent leading images, and the third receives an algebraic \(d_2\). Hence the ordinary outgoing rank from that bidegree is exactly two, by \(d_2^2=0\). The two leading boundary vectors have polynomial-cobar degrees 11 and 19. Their span cannot contain the pure degree-23 class in question, since their leading coordinates are independent and both occur in strictly lower filtration. Thus its top representative remains nonzero on realization on \(A_3\). This second \(d_3\) therefore also remains nonzero. The only possible surviving line in \((194,23)\) disappears.

**Weight 108 removes filtration 29.** The 3-complete motivic group \(\pi_{194,108}S_{\mathbb C}\) is zero on the standing \(BP\) data. Indeed, in the motivic \(BP\)-Adams–Novikov sequence, filtration \(a<22\) has top weight below 108, and the classical group in filtration 22 is empty. Both vectors in filtration 26 receive the onto classical \(d_5\) from filtration 21. Over \(\mathbb C\) this leaves torsion of length two under \(\tau\), in weights 110 and 109. For \(a\ge30\) the standing \(E_{10}\) line removes all classical entries. A classical boundary of length at most 9 leaves motivic torsion of length at most four, and the difference \((194+a)/2-108\) is at least four in this range. The intervening \(BP\) filtrations are empty by sparseness. This uses Stahn, Proposition 2.4.8.

Suppose the ordinary line at \((194,29)\) reaches \(A_{20}\). On \(A_3\) its motivic counterpart is a free tower with top generator of weight 110. For details, on the motivic \(A_2\)-complex with differential \(d_2\), cancel the unit pivots of the differential modulo \(\tau\). In each bidegree the remaining free generators correspond to the algebraic \(E_3\) classes, with the same weights. This is ordinary graded Gaussian elimination over \(\mathbb F_3[\tau]\), degree by degree. Here there is just one residual generator, \(v_2^3[26\!-\!2]\). Since its localized homology is nonzero by supposition, the remaining incoming and outgoing \(d_2\)'s at this rank-one free term both vanish. Thus its weight-108 multiple \(\tau^2v_2^3[26\!-\!2]\) maps nontrivially to the ordinary line.

At weight 108 all possible later outgoing targets, in stem 193 and filtrations at least 32, are zero already on motivic \(A_3\). In fact the algebraic \(E_3\) has no generator in stem 193, filtrations \(31,\ldots,48\), of top weight at least 108. Mori removes higher filtrations in this relative stem as well. At that weight all chart entries in this test have ideal degree less than 40, since their polynomial-cobar degrees are at least 23. Likewise stem 195 in filtrations at most 21 has no algebraic \(E_3\) generator of weight at least 108. Thus all incoming sources on pages \(r\ge8\) are zero at that weight. An earlier incoming boundary on the displayed multiple would, by realization, kill the ordinary line before \(A_{20}\). It follows that the multiple would give a nonzero class in \(\pi_{194,108}S_{\mathbb C}\), a contradiction. This excludes \(d_{20}(P)\).

**Filtrations 15 and 16 cannot both be available.** The top-weight class \(x=v_2^3v_3[9\!-\!6]\) at \((195,13)\) supports an algebraic \(d_3\) to the unique class in \((194,16)\). Its only possible motivic \(d_2\) has target a multiple of the unique line in \((194,15)\). If that \(d_2\) is nonzero, it kills the ordinary filtration-15 line since the motivic \(A_2\) target is free over \(\mathbb F_3[\tau]\). If it is zero, \(x\) reaches motivic \(A_3\) by reduction to the algebraic sequence. Its \(d_3\) then kills the filtration-16 line on realization. The latter has no earlier incoming source, since \((195,14)\) is empty, and is the only target generator at \((194,16)\). This proves the claimed incompatibility without deciding which line remains.

This proves \(A_{11}(195,9;S)=A_\infty(195,9;S)\). A single nonzero outgoing differential will settle \(c=7\). A realization of \(P\) by a sphere element of exact ordinary Adams filtration nine will settle \(c=6\) without testing the outgoing pages separately. The general higher-differential comparison of Wang and Zhang has range restrictions which exclude \(P\) itself.

## Research record and sources

**A further nonzero differential in stem 224.** Let \(g\in E_9^{BP}(194,6)\) be the source of the previous note's nonzero sphere differential, and put \(b=\beta_1\). Then the class \(b^3g\), with chart name \(v_2^3v_3[12\!-\!8]\), supports
\[
d_9^{BP}(b^3g)\ne0\quad\text{in } E_9^{BP}(223,21).
\]
The previous calculation showed \(b^2d_9g\ne0\) in \((213,19)\). To pass to \((223,21)\), compute \(b\) on the associated graded for the algebraic Novikov filtration. The two integral source classes have ideal degrees 1 and 6. In each ideal degree, the polynomial-part Ext spaces at \((213,19)\) and \((223,21)\) both have dimension one. The \(b\) matrix is \((1)\) in each. Reduction to the mod-3 Moore coefficient comodule is a unit on both target lines, with coefficients 1 and 2, respectively, in the chosen bases. Both Moore lines survive the algebraic Novikov spectral sequence by the archived degree-256 chart. Thus the integral target products also survive it, proving injectivity of \(b\) on the two-dimensional \(BP\) group. The sole possible \(BP\) \(d_5\)-boundary at \((223,21)\) comes from \((224,16)\), generated by \(b^3\) times the permanent class in \((194,10)\). Its \(d_5\) is zero. The nonzero product \(b^3d_9g\) therefore persists to \(E_9\), proving the displayed differential by Leibniz.

The last calculation tests a potential shortcut using commutativity of \(\alpha_1\) and \(\beta_2\) on a hypothetical element detected by \(P\). The leading terms can satisfy that commutativity after the filtration corrections. The new \(BP\) differential by itself gives neither value of \(c\).

**A shorter test for \(c=7\).** If \(P\) survives, the ordinary class \(b^2P=[13\!-\!12]\) at \((215,13)\) must be hit by one of
\[
d_5:A_5(216,8;S)\longrightarrow A_5(215,13;S),\qquad
d_6:A_6(216,7;S)\longrightarrow A_6(215,13;S).
\]
Indeed \(b^2\) kills the exceptional \(BP\)-filtration-five symbol of \(z\). Thus \(b^2z\) has \(BP\) filtration at least 13. The two classes in \(BP\) filtration 13 at stem 215 support an injective \(d_5\), since multiplication by \(b^2\) is an isomorphism on both the source and target of the known injective \(BP\) \(d_5\) from \((195,9)\). Consequently \(b^2z\) has \(BP\) filtration at least 17, hence ordinary filtration at least 17. But \(b^2P\) is a nonzero pure Ext product in ordinary filtration 13. If \(P\) is permanent this product has zero outgoing differential while present, so it must receive one.

There is no \(d_2\) source. For \(d_3\) the potential source is \((216,10)\). Multiplication by \(\alpha_1\) sends this source to zero on \(A_3\) because \((219,11)\) is a single algebraic \(d_2\)-boundary. It sends \(b^2P\) nontrivially to the pure class \([14\!-\!12]\) in \((218,14)\), which has no incoming \(d_2\) source. If \(P\) survives, this product is a \(d_2\)-cycle. Leibniz excludes the proposed \(d_3\). The \(d_4\) source \(v_4[8\!-\!2]\) at \((216,9)\) instead supports \(d_3\) to \(v_3^3[9\!-\!2]\) at \((215,12)\). Its ideal degree is one, so the top-weight \(d_3\) is detected modulo \(\tau\). The two bidegrees are one-dimensional, and the only earlier incoming source for its target, \(v_3^2[8\!-\!9]\) at \((216,10)\), has ideal degree two and zero algebraic \(d_2\). Since \(2+2-1=3<4\), there is no alternate target term in its motivic \(d_2\). This \(d_3\) therefore remains nonzero after realization. Sources in stem 216 below filtration seven are empty. This leaves precisely the displayed pair as necessary possibilities. Showing both maps miss \(b^2P\) would prove \(c=7\). An incoming differential to \(b^2P\) alone leaves both values possible.

There is an additional constraint on the shorter test. With a common normalization of \(d_5^{BP}\), the signed product identities give \(d_5^{BP}(219\_9\_1)=218\_14\_0\). Its target has ordinary Thom reduction \(\alpha_1 b^2P\), so the latter is zero by ordinary \(A_6\). If it reaches \(A_5\), the source comparison and Leibniz force the displayed \(d_5\) from \((216,8)\) to hit \(b^2P\). The possible earlier incoming \(d_4\) from \((219,10)\) is unresolved. The two-dimensional pure source at \((219,9)\) is calibrated using the kernel of multiplication by \(\alpha_1\). The detailed coefficient calculation is in **stable_products/commutation.md**.

The direct ordinary sphere product search found no factorization of \(P\) through positive-filtration sphere classes in the computed Ext range. The Moore route also gives a precise secondary problem. The bottom image of \([8\!-\!13]\) in the Moore spectrum is a candidate lift since the sphere has \(d_2[8\!-\!13]=a_0P\) up to unit. Its \(BP\) differential has several possible coordinates with different Thom reductions. Nonvanishing in \(BP\) alone does not decide the ordinary lift. Neither approach supplies the missing stable class or differential here.

The companion archive includes exact matrices, resolution data, the verifier, and the detailed comparison lemmas. The staging assumptions can be found in the project's [previous research note](https://chatgpt.com/library?file_id=libfile_8790997561308191a48420f652d7099c&account_id=personal).

- M. Nervo, *An abelian model for the Goodwillie tower of the circle*, especially Lemma 1.1.1, Example 1.2.4, Theorem 1.3.7 and Propositions 2.1.9 and 2.1.16. [Preprint](https://arxiv.org/abs/2609.31269)
- N. Kuhn, *The Whitehead conjecture, the tower of \(S^1\) conjecture, and Hecke algebras of type A*, Theorem 1.1, Lemma 1.6 and Remark 1.12. [Paper](https://arxiv.org/abs/1308.4441)
- O. Nakamura, *Some differentials in the mod 3 Adams spectral sequence*, Theorem 2.1. [Paper](https://u-ryukyu.repo.nii.ac.jp/record/2007001/files/No19p001_1.pdf)
- D. Ravenel, *Complex Cobordism and Stable Homotopy Groups of Spheres*, Chapter 6, §4 and Table 7.5.3. [Book](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/ravenel2.pdf)
- B. Gheorghe, G. Wang and Z. Xu, *The special fiber of the motivic deformation of the stable homotopy category is algebraic*, Theorem 1.19. [Paper](https://doi.org/10.4310/ACTA.2021.v226.n2.a2)
- M. Mori, *A vanishing theorem for the mod \(p\) Massey-Peterson spectral sequence*, Theorem 1 and the definition of \(T(N)\). [Paper](https://msp.org/pjm/1978/77-2/pjm-v77-n2-p12-s.pdf)
- X. Wang and Y. Zhang, *A correspondence between higher Adams differentials and higher algebraic Novikov differentials at odd primes*, Theorems 1.5 and 1.7. [Paper](https://arxiv.org/abs/2305.12630)
- S. Stahn, *The motivic Adams and Adams–Novikov spectral sequences at odd primes over \(\mathbb C\) and \(\mathbb R\)*, especially the motivic description of the classical Adams–Novikov differentials in dissertation Proposition 2.4.8. [Dissertation](https://www2.math.uni-wuppertal.de/~hornbost/DissertationStahn.pdf)



---

**Recovered source:** `pi200_c_three_survivors.md`

# One survivor in sphere stem 195 and the 3-primary rank of π₂₀₀(S³)

November 21, 2026. All statements about the unstable group use the Goodwillie comparison, layer computation, vanishing region and attaching-map identification in [the preceding reduction](https://chatgpt.com/library?file_id=libfile_751da12a2800819182bccbe94f5aaac3&account_id=personal). Write Aᵣ(n,s) for the ordinary mod-3 stable sphere Adams term in stem n and filtration s. Filtration without qualification means this ordinary filtration. Write b=β₁.

## Result

Of the following three classes, exactly one survives. Its filtration is the ordinary filtration of the exceptional BP-filtration-five class, modulo elements of higher ordinary filtration.

| Class | Ordinary bidegree | Algebraic-Novikov name | c if it survives |
|---|---|---|---:|
| P | (195,9) | [9−12] | 6 |
| Q | (195,11) | v₁v₂[9−10] | 7 |
| Z | (195,12) | v₂⁶v₃[5−3] | 7 |

The unique nonzero element of the 3-local stable 194-stem, up to a scalar, has **exact ordinary filtration 19**. The remaining target at filtration 18 must receive exactly one of d₉P, d₇Q and d₆Z. One of the two other sources hits a line of filtration 15 or 16. In particular c=7−dim A₁₀(195,9). The earlier A₁₁ cutoff improves by one page. None of these results decides the survivor yet.

## The filtration-19 product

Let T=V(1). Behrens and Pemmaraju prove that the homogeneous ordinary Adams class v₂⁹ detects a map g:S¹⁴⁴→T extending to a self-map U:Σ¹⁴⁴T→T that acts by v₂⁹ on K(2)-homology. Also choose u:S¹⁶→T detected by v₂. The duality DT≃Σ⁻⁶T gives a map u*:Σ¹⁰T→S. Form h=u*∘Σ¹⁰g. On dualizing this composite we get, up to units and suspension, ν∘U'∘u, where ν pinches the top cell and U' is the self-map dual to U. This uses that the dual of the bottom inclusion is the top pinch. Dualizing scalar multiplication on K(2)-homology preserves its scalar. On BP-homology the image of the bottom generator under U' is therefore a unit times v₂⁹. Indeed BP_* T=BP_*/(3,v₁), and its degree-144 part consists of the single monomial v₂⁹. Its nonzero image follows under extension to K(2) on the bottom coefficient generator. Thus the BP symbol of U'∘u is v₂¹⁰. The two connecting maps comprising ν give the Greek-letter symbol β₁₀, by the construction in Corollary 1.2 of Behrens–Pemmaraju. Duality on a map between spheres changes at most the unit. The product h b⁴ has BP symbol β₁₀b⁴, which survives nontrivially by the standing chart and the five-factor beta product theorem. This identifies h b⁴ with the generator X of the 194-stem. [Behrens–Pemmaraju, §§1, 3, 8, 9](https://academicweb.nd.edu/~mbehren1/papers/v2.pdf) · [Davies, introduction and main results](https://arxiv.org/abs/2511.02324)

Here is the filtration gain. Give every exterior generator τᵢ of the dual Steenrod algebra exterior degree one, and every polynomial generator ξᵢ degree zero. Coproducts, cobar differentials and the Ext pairing preserve this additional grading. The coefficient comodule H_* T is E(τ₀,τ₁), with top exterior degree two. Under self-duality, evaluation pairs complementary exterior degrees adding to two. This also follows by inspecting the four distinct cell degrees 0,1,5,6 and their complements. Consequently, in the conventions of the unshifted T, the evaluation product subtracts two from the sum of the exterior degrees. In the change-of-rings calculation for T, v₂ is the degree-one cobar class of τ₂ modulo τ₀,τ₁. The Ext classes detecting g and u have exterior degrees nine and one. The class b has exterior degree zero. This computation uses multiplication in Ext and evaluation of a spectrum against its dual. [Behrens–Pemmaraju, §3](https://academicweb.nd.edu/~mbehren1/papers/v2.pdf)

The three ordinary filtration estimates for g, u* and b² add to 9+1+4=14. The symbol of h b² in filtration 14 is therefore an Ext product in exterior degree 9+1−2=8. In (174,14) the entire sphere Ext group has exterior degree four. Hence this symbol vanishes, proving h b² has filtration at least 15. Multiplying by b² again proves X has filtration at least 19. Equivalently the only exterior degrees in (194,18) are 4 and 12. These two small checks use the raw Ext groups, before any higher differential. In the finite-coefficient chart their internal range is below 240 and their ideal degrees are below 40.

The earlier target computation excludes every permanent sphere entry above filtration 19 in stem 194. Its only remaining candidates were 21, 23, 26 and 29. For 29, the earlier weight-108 argument rules out survival even to A₈: its weight-108 multiple has no motivic outgoing target from A₃ and no motivic incoming source on pages 8 and later. On the supposition that the ordinary line reaches A₈, an earlier incoming boundary on that multiple is impossible by realization. The resulting permanent class contradicts the zero weight-108 abutment. The other three filtrations disappear by A₅. The nonzero product X must therefore give the unique permanent line (194,19).

## Why precisely two differentials must occur

The previous computation shows P reaches A₆ and has no incoming differential. For Q and Z the only low sources in stem 196 have filtrations 8, 9 and 10. The first two support algebraic d₂'s which remain nonzero ordinarily. The second source has ideal degree one, so its d₂ has only its top-weight term, hitting v₀²P. This leaves the Q line. The filtration-10 source has top motivic weight 102, whereas Z has top weight 100. It cannot hit Z on d₂. Earlier surviving sources for later incoming differentials are absent. The d₂ target for Q has top weight 100, below Q's 102. The d₃ target for Q and the d₂ target for Z are both the empty (194,14). Thus none of the three sources can disappear by any means except an outgoing differential to the indicated higher filtrations.

After the eliminations above there is one possible target at 18, and at most one usable target among 15 and 16. To see the latter, let R=v₂³v₃[9−6] in (195,13). If its motivic d₂ is nonzero, it removes the ordinary line at 15. Otherwise its algebraic d₃ to filtration 16 remains nonzero on realization. There is no earlier incoming source for that line. A d₃ from Z to filtration 15 concurrent with the second case would also consume the sole usable target in that pair. Filtration 19 is occupied by X. Therefore at most two of P,Q,Z can die.

Conversely at most one can survive. In sphere stem 195 the BP-filtration-nine group supports an injective d₅. BP filtration 13 or higher maps into ordinary filtration 13 or higher. The BP-filtration-one image-of-J generator has a lift of ordinary filtration above 12 from its v₁⁴⁹ construction. The only remaining BP contribution to the quotient of homotopy by ordinary filtration 13 has length at most one, the line in BP filtration five. Hence two independent ordinary associated-graded pieces below 13 are impossible. This proves the one-survivor claim and forces both targets to be used. Distinct Adams filtrations of the three sources make the arrow to filtration 18 unambiguous once its incoming page is known.

## A cofiber test for the remaining differential

Let C be the cofiber of α₁:S³→S, and i:S→C its bottom inclusion. Both Q and Z are α₁ multiples on ordinary A₂: their preimages are v₃²[8−6] and v₂⁶v₃[4−3] in stem 192. The BP product tables give these terms with the same ideal degree as the input. The leading products therefore give the stated ordinary products via the split Cartan–Eilenberg grading. Thus iQ=iZ=0. The bottom inclusion detects the line V=v₂³v₃[14−3] in (194,18), with matrix (2) over the field of three elements in exterior degree four.

If the image of V in C survives through A₇, neither Z nor Q can hit V on its respective page, by naturality. The count then forces d₉P≠0 and c=7. This gives two concrete comparison differentials to test. In C the incoming sources to iV on pages 2 and 6 are empty. Its sole possible d₃ source, in (195,15), maps under the top-cell pinch to the ideal-degree-two term v₃²[13−3] in sphere (191,15). That term supports an algebraic d₂. Its leading term remains nonzero on ordinary A₂, so the d₃ source disappears. This leaves one-dimensional comparison sources in (195,14) and (195,13), on pages 4 and 5 respectively. On any page before the ordinary V can die, iV has zero outgoing differential by naturality from the sphere. The earliest possible death of V in the sphere is d₆Z, and if iV remains nonzero then, that differential is impossible. Thus showing both comparison arrows miss iV suffices. A hit in C alone does not determine c. Attaching a third projective cell as in the parity summand with parameters (2,2) eliminates the exterior-degree-four comparison target itself at A₂, so that shortcut loses detection.

The companion archive includes chart checks, the finite cofiber resolution, and instructions for reproduction. Its output verifies the linear algebra on the algebraic pages. The remaining differential is topological.



---

**Recovered source:** `pi200_c_final_obstruction_audit_2026-11-21.md`

# Audit of the last claimed 3-primary ambiguity in π₍₂₀₀₎(S³)

**Date:** 21 November 2026  
**Status:** Exact value **not computed**. The claimed 6 ≤ c ≤ 7 remains conditional on earlier project assumptions.

## Target and assumptions

Write A_r(n,s;X) for the mod-3 ordinary Adams spectral sequence of X in stem n, filtration s. The research note `pi200_c_exact_reduction.md` asserts, conditional on its Goodwillie comparison, stable/unstable attaching identification, computed layer Ext module, and corresponding convergence, that

    c = 7 − dim_F3 A_10(195,9;S).

The generator P of A_2(195,9;S) is asserted to survive to A_6 and to have no possible incoming ordinary differential. The later note `pi200_c_three_survivors.md` claims precisely one of P=(195,9), Q=(195,11), and Z=(195,12) survives, with c=6 when P survives and c=7 when Q or Z survives.

## Local computations actually executed

Extracted `pi200_survivor_calculation.zip` and `pi200_c_exact_certificate.zip` from the project Library. Executed:

    python pi200_survivor_calculation/verify.py
    python pi200_survivor_calculation/narrow/exact/cp_sphere/detail_cp.py

Both completed successfully. Local table outputs:

    stem 174 filtration 14: exterior degrees [4]
    stem 194 filtration 18: exterior degrees [4, 12]
    putative Adams target filtrations: [15,16,18,19,21,23,26,29]
    C(alpha1) bottom inclusion: (194,18,k=4) -> nonzero matrix [2]
    C(alpha1) source (195,13): one algebraic coordinate (k=4)
    C(alpha1) source (195,14): one algebraic coordinate (k=9)
    C(alpha1) source (195,15): one algebraic coordinate (k=2)

A run of the large `pi200_c_exact_certificate/verify.py` also completed the projective-space, signed Leibniz, layer, sphere target, and lens portions, with the displayed checks passing, but the overall process exceeded the execution timeout before completing the remaining adjacent-stem and stable-product verifiers. Therefore **not all certificates were independently rerun to completion**.

These executions check **archived finite input / algebraic Ext**. They do not establish a genuine d_r in the *topological* Adams spectral sequence and do not independently prove the project-level comparison assumptions.

## Most economical remaining test, as of this audit

Let C=cofib(alpha1:S^3→S), with i:S→C and target V in A_2(194,18;S). The local algebraic chart claims i(V)≠0 at A_2, i(Q)=i(Z)=0. The remaining potentially effective **incoming** differentials into i(V) on the C spectral sequence are

    d_4: A_4(195,14;C) -> A_4(194,18;C),
    d_5: A_5(195,13;C) -> A_5(194,18;C).

The note argues the d_2, d_3 and d_6 sources vanish. **If both displayed d_4 and d_5 miss i(V),** then i(V) survives to A_7; by naturality, neither d_6 Z nor d_7 Q can hit V, so the required differential to filtration 18 is d_9 P, and c=7 under the standing hypotheses.

**Crucial asymmetry:** A nonzero d_4 or d_5 in C does *not* by itself prove c=6. It merely removes this sufficient route to c=7. Direct determination of d_9 P or explicit permanent-cycle realization of P would then be necessary.

## Additional shorter test

The project reports a second conditional test in sphere stem 215: if P is permanent, its β₁² multiple in A_2(215,13) must receive an incoming d_5 from (216,8) or d_6 from (216,7), after eliminating candidate d_2–d_4 sources. This is useful as an independent cross-check but still depends on the unproved BP-to-Adams product and filtration identifications.

## Published comparison range check

In Nervo, *An abelian model for the Goodwillie tower of the circle*, Theorem A states for odd n (at p=3) an equivalence below degree 4·3^(k+1)−2k−3 for S^3→S^3_k. At k=2 that cutoff is 101; at k=3 it is 315. Thus a calculation in degree 200 may rely directly on the theorem at k=3, but any reduction ignoring later layers requires a **separate** justified vanishing/identification of those layers.

Reference: https://arxiv.org/html/2609.31269v1

## Conclusion

**No certified exact integer c has been obtained.** The best conditional answer remains c∈{6,7}. The most focused unresolved *topological* problem is to show both cofiber comparison differentials above vanish, or compute the original d_9(P). Re-running existing E_2 matrices cannot decide it without new spectral-sequence information. Claims about exact stem-194 filtration and Goodwillie attaching coefficients require independent proof as well.

## Additional grading check derived from the archived bidegrees

Using the project's motivic top-weight convention `(n + a)/2` with polynomial-cobar degree `a=s−k`, the cofiber classes have these top weights:

| Class | (stem n, filtration s, exterior degree k) | a=s−k | top weight |
|---|---|---|---|
| Incoming d4 source | (195,14,9) | 5 | 100 |
| Incoming d5 source | (195,13,4) | 9 | 102 |
| Target iV | (194,18,4) | 14 | 104 |

If each generator admits the expected motivic lift and the target tower is free where needed, weight preservation forces the *motivic* d4 component toward iV to have the form `lambda4 * τ^4 iV` and the d5 component to have the form `lambda5 * τ^2 iV`, where lambda4,lambda5 lie in F3 and the d5 comparison is tested only if iV survives the d4 page. This identifies the two precise coefficients to compute. **Their values have not been computed.** A weight-compatible differential is not necessarily nonzero, and this calculation is conditional on the stated motivic lift identifications.



---

**Recovered source:** `pi200_beta3_continuation_2026-11-21.md`

# A vanishing coefficient and a forced d5 in the 3-primary calculation

**21 November 2026.** Research continuation toward determining the conditional rank parameter c of π₂₀₀(S³). The earlier reduction to c∈{6,7} and its Goodwillie tower hypotheses are **not independently established** here. We do not compute c exactly.

## I. The proposed β₃-product is zero in BP Adams–Novikov E₅

Put b=β₁ ∈ E₅(10,2), γ=β₃ ∈ E₅(42,2), and x=x₁₅₃,₃ ∈ E₅(153,3). (All bidegrees are (stem, BP-filtration).) Denote by e the generator of E₅(195,5), which has F₃-dimension one.

The archived finite BP chart gives:

- bγ=0 in E₅(52,4). This is an actual zero recorded in the β₁ multiplication table, not a failed operation.
- be is a **nonzero** vector 205_7_1 ∈ E₅(205,7).
- E₅(42,2), E₅(153,3), E₅(195,5) are all dimension one.

Write γx=εe, ε∈F₃. Associativity yields

    0=(bγ)x=b(γx)=ε(be).

Because be≠0, **ε=0**. Thus **β₃ x₁₅₃,₃=0 on E₅ in BP filtration five**, assuming correctness of the archived product data. This excludes the previously proposed route of establishing c=7 by a *nonzero leading filtration-five product*. This does **not** imply the actual homotopy product is zero: it may have higher Adams–Novikov filtration.

## II. A forced sphere d₅ kills the first test of the higher-filtration possibility

Let z∈E₅(172,8) be the chart vector 172_8_0, and let B=β_{3/3}∈E₅(34,2), which is **not** β₃. The archive verifies these products:

    Bz = 2*(206_10_0) ≠ 0,
    α₁ z = 175_9_0 ≠ 0,
    α₁ b² z = 195_13_0 ≠ 0,
    α₁ b³ z = 205_15_0 ≠ 0.

The group E₅(171,13) is one-dimensional, and B annihilates it. Consequently B·d₅z=0 regardless of the unknown d₅z. Applying the published differential

    d₅(β_{3/3}) = unit·α₁β₁³

to Bz via the Leibniz rule yields

    d₅(Bz) = unit·α₁β₁³z ≠ 0

in E₅(205,15). The target has dimension one, so **the entire BP E₅(205,15) line is killed by E₆**. In particular b(195_13_0) is a boundary on E₆, even though it is nonzero on E₅.

This explains why a naive use of the nonzero b-multiplication on the filtration-13 class does not exclude a higher-filtration value of γx. It does not determine that actual product or the final P differential.

## III. Remaining decisive obstruction

The project’s recent *conditional* calculation gives

    c = 7 − dim_F3 A₁₀(195,9; S),

where Aᵣ is the **ordinary mod-3 Adams spectral sequence**, and where P ∈ A₂(195,9) is the possible survivor. These are ordinary Adams bidegrees, not BP ones. P surviving would yield c=6; P dying would yield c=7, **provided all of the earlier Goodwillie/layer/attaching results hold**.

The new zero-product calculation eliminates the suggested undivided-β₃ shortcut. The new d₅ explains a secondary filtration loophole. Neither computes P’s actual differential. To decide c, one still needs a direct Adams differential or genuine topological detection of P, plus validation of the bridge to the unstable group.

## Reproduction and scope

`pi200_beta3_coefficient_certificate.zip` includes the saved finite charts and `check.py`; run `python3 check.py` in the extracted folder. It verifies source/target dimensions and local products and uses the **known** d₅(β_{3/3}) as an external topological input. The certificate does not verify charts against a published machine-readable independent computation and does not prove any unstable Goodwillie comparison.



# Appendix E. Earlier handoff, selected odd-primary sections


## C. The 3-primary approach: reduced finite calculation

At p=3, put **M=S/3** (mod-3 Moore spectrum) and **F=W¹(2)** (second nontrivial *layer* in Nervo's double-suspension fiber tower). The notation **W¹_k** is for a *stage*, not a layer. Using Marco Nervo's 2026 Goodwillie comparison, the project identifies π₂₀₀(S³)_(3) with π₁₉₇(W¹_3), and, via vanishing of the next layer in stems 196 and 197, with π₁₉₇(W¹_2).

A key stage fiber sequence is recorded as

\[W^1_2 \longrightarrow \Omega^\infty\Sigma^3 M \longrightarrow \Omega^\infty\Sigma F.\]

The resulting long exact sequence yields the short exact sequence

\[0\to \operatorname{coker}[\pi_{195}M\to\pi_{197}F]\to \pi_{197}W^1_2\to\ker[\partial_G:\pi_{194}M\to\pi_{196}F]\to0.\]

Write

- m=log₃|π₁₉₄ M|, working bound **2≤m≤7**;
- r=log₃|π₁₉₇ F|, working bound **0≤r≤4**;
- u=log₃|im(π₁₉₅ M→π₁₉₇ F)|;
- v=log₃|im(π₁₉₄ M→π₁₉₆ F)|.

Then the **conditional** order formula is **c=m+r−u−v**. For a genuine improvement below 11, show m≤6, r≤3, or u+v≥1, without double-counting cancellations. The unknown maps u and v are **Goodwillie attaching/connecting maps**, not ordinary Ext multiplications by default. This is a central obstacle.

### C1. Why m≤7 was claimed (Burklund–Hahn–Senger argument)

The archived BP Adams–Novikov E₂ page for M in stem 194 was reported as:

| BP-ANSS filtration s | 6 | 10 | 14 | 18 | 26 | 34 | 38 |
|---|---:|---:|---:|---:|---:|---:|---:|
| dim over F₃ | 2 | 2 | 4 | 1 | 3 | 1 | 1 |

Total **14** classes. The cited Burklund–Hahn–Senger strong finite-page vanishing line is written in project files as **E₁₀^{s,n+s}(M)=0 if 23s>n+331**. The project asserts that at p=3, only d₅ and d₉ can act before page E₁₀. At stem n=194, all five classes in filtrations 26,34,38 are forced to disappear. A degree/filtration matching argument with neighboring stems forces at least **two additional, distinct, low-filtration deaths** from stem 194. Thus **m≤14−5−2=7**. Combine with r≤4 for **c≤11**.

This is the **only claimed route for c≤11**; carefully verify (a) the exact finite E₂ dataset and its indexing, (b) the BHS theorem and its applicability to this spectrum, (c) the allowed differential degrees, and (d) the distinctness of cancellations. A matching optimization showed that these restrictions by themselves do NOT force c≤10.

### C2. Specific *conditionally forced* BP-ANSS differentials (do not double-count)

A November 17 audit extracted the following conditional consequences of the same E₂ data and BHS vanishing line:

- A three-term d₅ complex at `(stem,filtration)` **(195,21) → (194,26) → (193,31)** with dimensions **2→3→1** and ranks **2** and **1**, respectively.
- A forced rank-one **d₅** from **(194,34)→(193,39)**.
- A forced nonzero **d₉** from **(194,14)→(193,23)**.

These are not independent reductions of c: they fit within the seven cancellations already counted. They are explicitly *conditional* on the dataset and applicability of the vanishing theorem.

Possible **additional** new differentials that *would* give m≤6 and hence c≤10 include:

- d₅: **(194,14)→(193,19)**, if established without reusing the forced d₉'s same source class;
- d₅: **(194,6)→(193,11)**;
- d₅: **(195,9)→(194,14)**, where a new incoming death is counted.

The existing LP/degree checks do **not** compute their actual coefficients. A product approach invokes the known sphere differential d₅(β_{3/3})=α₁β₁³. The target product coefficient vector on a selected Moore class `v3[12-6]` in the (193,19) slot has **not** been evaluated. Another attempted target P=i_*(β₁²x₇₅x₉₉) ∈ E₅^{14,208}(M) had four candidate coordinates; filtration rules eliminated only one leading possibility, not the actual product. These are open, not solved, calculations.

### C3. Layer F = W¹(2) ordinary mod-3 Adams chart

The project reports **complete**, conditional on saved minimal resolutions, E₂ charts:

- stem **196**: filtration 5 has dimension 1; 6 has dimension 1; 9 has dimension 2.
- stem **197**: filtrations **4,5,8,9**, all dimension 1; hence r≤4.
- stems **196 and 197** of layer **W¹(3)**: zero.

Two natural d₂'s touch stem 197:

1. **d₂: E₂^{4,201}(F)→E₂^{6,202}(F)** was reported **zero** via a computer-verified primary Yoneda product and the **topological** Adams Leibniz rule. The class x is twice a product u·g₀, with u∈Ext_F^{2,181}, g₀∈Ext_S^{2,20}; u times the possible d₂(g₀) target is zero.
2. **d₂: E₂^{7,205}(F)→E₂^{9,206}(F)** remains **unknown**. Let v be its source, z its target: d₂(v)=λz, **λ∈F₃**. A nonzero λ would kill one candidate and yield conditional **r≤3**, **c≤10**. Only the zero/nonzero distinction matters for ranks, though computing 0,1,2 with a chosen basis is desirable.

The unknown differential is **secondary topological data**, not visible in the ordinary Steenrod resolution. A specific source syzygy in archived generator notation is

`d(e_(7,42)) = P^6 e_(6,33) − P^11 P^2 e_(6,22) − (P^9 P^3 + P^12)e_(6,26)`.

In a Baues–Jibladze secondary free resolution, λ is related to the correction `δ(e_(9,25))`, specifically its coefficient on `e_(7,42)`. Need the **secondary Steenrod pair algebra, the realized cohomology module, and nullhomotopies**; ordinary Ext scans do not decide it. Filtration was extended through degree 226, and no missing higher E₂ dots were found in stems 196–198. A project audit also claims π₁₁₄(F)_(3)=(ℤ/3)³ and π₂₀₉(F)_(3)=(ℤ/3)², both **auxiliary/conditional**; neither supplies a new sphere generator.

An additional conditional dichotomy: if λ=0, at least one of the filtration-8 or filtration-9 classes in π₁₉₇F must survive, because the potential incoming d₄ and d₅ share one source. Even that does not prove c≥3: the incoming Goodwillie map π₁₉₅ M→π₁₉₇F could be surjective. For c=2, precisely two kernel classes and zero cokernel are required.

### C4. Why c≥2 was claimed; exact candidate classes

The Moore cofiber sequence gives an honest short exact sequence of abelian groups

`0 → π₁₉₄^S/3 → π₁₉₄ M → π₁₉₃^S[3] → 0`.

Here π_k^S are *stable sphere* groups, used as inputs, not confused with target π₂₀₀(S³).

Two independent proposed kernel elements of ∂_G are:

**First:** `x = i_*(β₁₀ β₁⁴) ∈ π₁₉₄ M`, a reduction of a reported nonzero *non-3-divisible* stable class of degree 154 + 4·10 = 194. A proof of its nondivisibility was proposed using the Shimomura–Wang L₂ decomposition. Precomposition and an ordinary Adams filtration cutoff give ∂_G(x)=0: the target π₁₉₆F has no Adams filtration ≥10, while β₁⁴ has filtration ≥8 and the previous input has filtration ≥7.

**Second:** let `η=α₁ β₁₁ β₁² ∈ π₁₉₃^S` (degrees 3+170+20=193), nonzero by the cited Davies theorem. Choose a Moore lift `u∈π₁₇₄ M` of `α₁β₁₁ ∈π₁₇₃^S`, and put `w=u β₁² ∈π₁₉₄ M`. Then Moore boundary δ_M(w)=η≠0, while δ_M(x)=0, so x and w are independent. Project-checked primary Ext multiplication claims `(π₁₇₆ F)·β₁²=0`, and hence ∂_G(w)=0 by **valid unstable precomposition** (β₁² degree 20 acting on a sufficiently high-dimensional sphere). Thus the kernel has at least two independent classes, and c≥2 **conditional** on the archived resolution, published nonvanishing/nondivisibility inputs, comparison, and convergence.

This is substantially more than just finding two stable E₂ dots, but it is still conditional. The companion `pi200_c_lower_bound_2.md` has the full proof and archived matrix verifier.

### C5. Attempts to prove c≥3

Published/report-cited nonzero stable candidates:

- `X=β₁₀ β₁⁴ ∈ π₁₉₄^S`.
- `Y=(β_{6/3})² β₁³ ∈ π₁₉₄^S` (degree 2·82+3·10=194).
- `E=α₁ β₁₁ β₁² ∈ π₁₉₃^S`.
- `γ=α₁β₂(β_{6/3})² ∈ π₁₉₃^S` (3+26+2·82=193).

The later `pi200_cge3_independence_report.md` says the **Goodwillie boundaries of the Moore reductions of X and Y vanish**, conditional on the exact chain resolutions and appropriate filtrations. **If X and Y give two linearly independent, nondivisible classes modulo 3** in π₁₉₄^S/3, then together with the E Moore lift one obtains **c≥3**. This independence was **NOT** proved. Nonzero ≠ independent; separate names and E₂ positions are not enough. A proposed decisive test is to identify X and Y in the two-dimensional ANSS filtration-10 Moore group and check a genuine rank-two coordinate matrix, with survival and divisibility addressed. Chromatic L₂/K(2) detectors may help only if they separate the classes.

A different route uses γ: prove its Moore lift has zero Goodwillie boundary and that γ is independent from E. The first obstacle reduced to a β_{6/3}-action on π₁₁₄F, where (conditional) |π₁₁₄F|=27 and the target filtration argument gives a product image of order at most 9. Thus the **kernel is nonzero**, but no calculation proves that **the particular boundary of the chosen Moore lift** lies in that kernel. Do not make that inference.

**Crucial corrected mistake:** Earlier primary Ext matrices multiplied by a filtration-2 class `b₂` at stable stem 82 and were incorrectly called multiplication by topological β_{6/3}. The later correction shows β_{6/3} has **ordinary mod-3 Adams filtration at least 4**, using the known π₈₂^S_(3)=ℤ/3 and the 3-Bockstein pattern; an Adams–Novikov filtration-2 representative is **not** an ordinary Adams filtration-2 representative. The old products cannot be used as evidence for a topological β_{6/3} action. See `pi200_c_beta63_filtration_addendum.md`.

Another invalid shortcut tried commuting a degree-164 stable map `(β_{6/3})²` across the Goodwillie connecting map starting from a low-dimensional sphere (S³³). This is not guaranteed to desuspend and is **withdrawn**. The corrected c≥2 proof uses β₁² on a sphere where stable precomposition is justified.

### C6. Gray/attaching-map approach

Nervo's Gray fiber sequence was written

`F=W¹(2) → Σ^(−3)S⁷(1) → Σ^(−1)S⁵(1)`.

The project rewrites the outer layers using truncated BΣ₃ Thom/cell spectra `X₁₂`, `X₈`. It found a conditional cohomological vanishing of the connecting layer map φ:X₁₂→X₈, meaning φ* = 0 mod 3. This only raises its Adams filtration; it does **not** compute the homotopy map φ_* or the relevant connecting-map rank. A separate k₇ calculation reduces a candidate image for γ to `k₇(β_{6/3})∈π₈₂X₁₂`. Finite primary Ext products in stems 82 and 111 were audited; they did **not** determine the actual topological k₇-class or its products, and no improved c bound followed. See the Gray and k7 reports and ZIP verifiers.


## E. Other primes

**p=5.** The notebook claims **π₂₀₀(S³)_(5)=(ℤ/5)²**, two permanent unstable Adams generators in stem 197 at filtrations **6 and 11**. It reports four initial E₂ spots (filtrations 6,11,20,22); three Adams d₂ comparisons with the Moore spectrum remove the 20 and 22 spots and eliminate adjacent differentials, leaving the two. The transferred d₂ sources and targets in unstable `(stem,filtration)` coordinates are **(197,20)→(196,22), (198,20)→(197,22), (196,17)→(195,19)**. The proof invokes Harper–Miller metastability, a Thompson/Minami realized comparison of spectral sequences, and Miller's v₁-localized E₃ differential, with finite bidegree checks for when localization computes ordinary E₂/E₃. Higher incoming/outgoing differential positions are reported empty. Exponent 5 then precludes a ℤ/25 extension. Explicit lambda cycles `z'` and `λ₁B⁵` appear in notebook cell 34. **These are project-reported calculations, not independently reexecuted here.**

**p=7.** The notebook reports a complete lambda-algebra target line at degree 197, total index I=17 and λ-count L=7, and matrix ranks giving zero homology for every length 7..17. It concludes p=7 vanishes, subject to correctness of the lambda conventions, exhaustive computation, and convergence.

**p≥11.** The notebook cites Toda's low-range computations and congruence restrictions for stem 197, finding zero at these primes. This is a theorem-application claim to double-check, rather than a new 200-stem matrix computation.

## F. Historical methods and abandoned shortcuts

- **Kenzo/effective homology:** verified some low π_n(S³), but a degree-200 attempt bogged down already near the π₇ stage; no full value obtained. An older artifact was `pi200-computation-attempt.zip`.
- **Brown/Postnikov algorithm:** conceptually expresses π_n via homology of mapping cones/Postnikov stages, but required explicit differentials of P₁₉₉ and was not computationally finished.
- **Whitehead tower:** an early H₂₀₀(W₄)=ℤ/100 calculation was an intermediate *homology* group, explicitly **not** π₂₀₀(S³); it failed even a π₆ cross-check.
- **Direct unstable λ/Adams:** promising at p=5, but full 200-diagonal and neighboring higher differentials at p=2,3 are large/missing. At p=3 a historical direct calculation left low filtrations 8..14 as a difficult region.
- **Goodwillie layers and Arone–Mahowald:** provided tractable numerical rank upper bounds but require actual attaching maps to turn layer classes into sphere classes.
- **Bousfield–Kuhn, v₂/periodic and synthetic spectra:** can detect or constrain periodic classes, but periodic E₂ or L₂ nonvanishing by itself does not prove an ordinary unstable class in π₂₀₀(S³). Synthetic constructions do not automatically eliminate attaching maps or exactness issues.
- **Samelson products, EHP, alpha-family compositions, Toda brackets:** explored possible degree-200 classes and relationships. Degree alignment and nonzero factors do **not** prove a nonzero independent target; no unambiguous new a,b,c bound came from them.
- **Goodwillie layer homology:** rough dimensions once quoted as 0,0,24,16,8 for powers 1,3,9,27,81 at degree 200 are **homology** not homotopy ranks, and cannot simply be added to compute c.
- **Wrong Miller shortcut:** former c≤24676 computation was withdrawn after it erased a known Moore β₁ class; later bounds should not rely on it.
- **Stale guesses:** c=0, c≤2, c=3, “the second differential was nonzero,” and claims of exact a,b are not supported.


## I. November 20, 2026 research update: verified grading, revised source, and a new one-product lower-bound criterion

**Status:** The current *conditional* numerical interval remains **2 ≤ c ≤ 11**. This addendum does **not** prove a strict new numerical bound, and does **not** claim that π₂₀₀(S³) has been computed. The gain is a direct, testable nonvanishing criterion that would imply **c ≥ 3**, and a fresh check of the archived finite bidegree inputs and published sources. The conditional qualifier applies throughout.

### I1. Exact published BHS constants and archived E₂ checks

Burklund–Hahn–Senger, *On the boundaries of highly connected, almost closed manifolds*, *Acta Math.* 231 (2023), **Theorem 12.2**, establishes for the BP-synthetic sphere at odd p a **strong finite-page vanishing line** of slope `1/(p³−p−1)`, intercept `2p²−4p+9−(2p²+2p−10)/(p³−p−1)`, and torsion level `2p²−4p+2`. At p=3 this specializes exactly to `(slope,intercept,torsion)=(1/23,331/23,8)`. Definition 11.2 and Proposition 11.6 explain the finite-page interpretation: for the connective mod-3 Moore-spectrum input, the project uses `E10^(s,n+s)(M)=0` above `23s>n+331`. This independently checks the *numerical* formula of the earlier argument; it does not independently validate the archived topological comparison or the realization of the E₂ dataset. Primary source: https://people.math.rochester.edu/faculty/doug/otherpapers/BHS19.pdf (pp. 45–49, esp. Thm 12.2).

A fresh parser of `moore_BP_256_table.txt` reproduces stem-194 E₂ dimensions `{6:2,10:2,14:4,18:1,26:3,34:1,38:1}`, total 14. It reproduces the neighboring counts used in the forced-death argument, and confirms five stem-194 dots above the stated E₁₀ line. The independent LP relaxation in the November-18 audit again attains **exactly two** required *additional low-filtration* stem-194 deaths, with an explicit matching; the BHS sparseness/vanishing constraints and those E₂ ranks alone therefore **cannot** force `m≤6` or `c≤10`. Archived audit: `PI200_S3_2026-11-20_Audit.py`. None of these calculations evaluates an actual unknown higher differential.

### I2. Davies paper updated to v2 (16 November 2026)

The handoff cited version 1 of J. M. Davies, *Revisiting the β₁-action on the 3-primary stable homotopy groups of spheres*. **Version 2 was posted on November 16, 2026** and must be the default citation: https://arxiv.org/html/2511.02324v2 . In v2, **Theorem A(1)** still asserts that a product of six members of the family `β_(1+9s)` vanishes. **Theorem C** still proves nonvanishing of every *five*-fold mixed product of members of `{β_(1+9s), β_(6+9s/3)}` (appropriately indexed). Theorem A(3) still yields the needed `η=α₁β₁₁β₁² ≠ 0` in stable stem 193. Theorem C establishes both `X` and `Y` below are nonzero. No independent 3-divisibility or linear-independence statement is supplied by either theorem.

### I3. New reduction: ONE explicit 204-stem product test would force c ≥ 3

In the 3-local stable stems define

```
X = β₁₀ β₁⁴               ∈ π₁₉₄^S       (154+40=194)
Y = (β_{6/3})² β₁³        ∈ π₁₉₄^S       (2·82+30=194)
Z = β₁ Y = (β_{6/3})² β₁⁴ ∈ π₂₀₄^S       (2·82+40=204)
```

**Proposition (new elementary reduction).** If `Z ≠ 0` in the ordinary 3-primary *stable* homotopy group `π₂₀₄^S`, then `X` and `Y` are linearly independent in `π₁₉₄^S / 3π₁₉₄^S`, provided `X` is nonzero mod 3. Consequently, assuming the already archived Goodwillie comparison and the checked kernel assertions for `qX`, `qY`, and the Moore boundary lift `w`, **`Z ≠ 0` implies `c ≥ 3`**.

*Proof.* Davies Theorem A(1), with one index `s=1` and five indices `s=0`, gives

```
β₁ X = β₁₀ β₁⁵ = 0        in π₂₀₄^S.
```

Because `3β₁=0`, multiplication by `β₁` vanishes on `3π₁₉₄^S` and induces a well-defined homomorphism `π₁₉₄^S/3 → π₂₀₄^S`. It kills `[X]`. If `Z=β₁Y` were nonzero, it would not kill `[Y]`; thus `[Y]` is nonzero and lies outside the F₃-span of `[X]`. If the earlier nondivisibility claim for `X` holds, `[X],[Y]` are independent. By the Moore cofiber exact sequence the bottom-cell images `qX,qY ∈ π₁₉₄M` are independent. The archived project asserts both lie in `ker(∂_G)`, and also asserts that a third Moore class `w` lies in the kernel with nonzero Moore boundary `η`. This third class cannot lie in the span of `qX,qY`, whose Moore boundaries are zero. Therefore `dim_F₃ ker(∂_G) ≥3`, hence `c ≥3` under the same Goodwillie and exponent hypotheses as the earlier lower-bound report. ∎

**What is NOT proved:** Neither Davies v2 nor the archived homotopy computations establishes `Z≠0`. It is a **six-factor mixed product**, while the published Theorem C covers five-factor mixed products, not six. Its vanishing is also not proved here. Consequently this proposition is a rigorous *conditional implication*, **not** an improved lower bound. The alternative existing rank-2 coordinate test for `qX,qY` in the Moore BP-ANSS filtration-10 slot remains valid; the newly isolated `Z` nonvanishing test is another potentially simpler route that avoids computing the entire 2×2 matrix if successful. Do **not** infer `Z≠0` from `Y≠0`.

A complementary observation from Davies Corollary B is that `α₁ X = α₁ Y =0`; multiplication by α₁ therefore cannot distinguish the pair. This explains why the `β₁`-annihilator comparison is a more targeted test.

### I4. Precise status after this audit

- **No honest strict numerical advance:** `2≤c≤11` remains **conditional**; neither `c≤10` nor `c≥3` is established.
- **Reproduced:** Moore stem-194 E₂ bidegree counts; the arithmetic of the BHS vanishing line; the associated seven-death *conditional* upper-bound mechanism; β-family degrees and exact theorem applicability from Davies v2.
- **One new decision problem:** calculate `Z=(β_{6/3})²β₁⁴ ∈ π₂₀₄^S` *as a topological stable product*. If nonzero, it gives a direct independent-detection proof of `[X],[Y]` mod 3 and, using the existing kernel certificates, a conditional strict improvement `c≥3`.
- **Still open:** the layer Adams secondary `d₂` coefficient `λ`, the Moore BP-ANSS additional `d₅`, the Goodwillie connecting-map image ranks `u,v`, and the 2-primary Bockstein maps. Any one nonzero new applicable differential/map may force `c≤10`, but no such new coefficient is known.

**Research integrity:** Stable homotopy products of a degree-200 problem are auxiliary; do not replace an unstable target computation by the stable one. Computer-verifying a published dimension chart does not prove the chart represents the intended spectrum. The January 2027 full-resolution goal is *aspirational* and cannot be certified from the current data.






