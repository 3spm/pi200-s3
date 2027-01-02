# `math/` — Active Proofs & Reading Map

## Start here

The [current list](../data/allowed.csv) has **16 pairs**. The new calculations start at 406 pairs.

[Decision roadmap for $b$](../B.md) · [First eight missing entries](../B.md#1-decide-whether-the-line-at-18-is-hit) · [Finite calculation and checker](77-decision/)

| Section | Proof | Result | Candidates |
|---:|---|---|---|
| 42 | [Two obstructions through grade 27](42-two-obstructions/) | $z_{20}\ge3$ and $z_{21}\ge2$ | 406 → 369 → 365 |
| 44 | [Split tests and a seventh differential](44-doubling/) | $d_7 Z_{19}[2]$ hits the final line at $X_{26}$ | 365 → 361 → 338 |
| 44 | [Sixth differential](44-doubling/through28.md) | $z_{22}\ge 1$ | 338 → 321 |
| 45 | [Two restrictions on doubles](45-no15/) | $c_{15}=c_{17}=0$ | 321 → 311 → 306 |
| 44 | [Fourth incoming image at 30](44-doubling/through28.md) | $i_{30}\ge 1$ | 306 → 284 |
| 44 | [Third test on the ν cone](44-doubling/nu20.md) | $c_{18}+i_{18}+c_{19}+i_{19}\le 6+I_{12}+I_{13}$ | 284 → 277 |
| 44 | [First Moore lift](44-doubling/sigma20.md) | $c_{18}+i_{18}+c_{19}+i_{19}\le 5+I_{12}+I_{13}$ | 277 → 275 |
| 46 | [The remaining symbols at 14](46-nu/) | $c_{18}+i_{18}+c_{19}+i_{19}\le 5+I_{12}$ | 275 → 260 |
| 44 | [Earlier Moore comparison](44-doubling/sigma12.md) | $c_{18}+i_{18}\le 2$ and $c_{19}+i_{19}\le 3$ | 260 → 251 |
| 47 | [Joint test in grades 13 and 21](47-nu22/) | $a+b\ge4$ and $a\ge b+2$ | 251 → 238 |
| 48 | [Projection at grade 18](48-grade18/) | $c_{18}+i_{18}\le1$ | 238 → 212 |
| 49 | [Counting targets in degree 199](49-targets/) | $\sum_{s=13}^{35}z_s\le25$, so $a+b\ge18$ | 212 → 158 |
| 50 | [Absolute test at 21](50-grade21/) | $c_{21}+i_{21}\le1$, so $a+b\ge19$ | 158 → 150 |
| 51 | [The last correction vanishes](51-tail/) | $Q_{41}=B$ and $a+b\ge20$ | 150 → 142 |
| 52 | [Grade 15](52-first/), [grades 29 and 30](52-middle/), [high grades](52-high/) | Two jumps or losses and sharper target bounds give $a+b\le35$, $a\ge b+5$, $b\le8$ | 142 → 128 |
| 53 | [Joint loss in grades 19 and 21](53-joint/) | $z_{19}+z_{21}\ge3$ gives $a+b\le34$ and $a+2b\le37$ | 128 → 119 |
| 54 | [The grade-23 coextension](54-grade23/) | $c_{23}+i_{23}=0$ gives $a+b\ge21$ and $b\le7$ | 119 → 101 |
| 55 | [A shared rank at 21](55-joint21/) | Three incoming directions and a double have a joint cost, giving $a\ge16$ | 101 → 99 |
| 56 | [Fifteen outgoing ranks before 29](56-reserve/) | The two later primary tests give $a+3b\le43$ | 99 → 98 |
| 57 | [Moore comparisons](57-moore/), [fifth differential from grade 12](57-moore/first.md) and [survival to page 13](57-moore/survival.md) | $p_{2409}=0$, $p_{2499}=1$ and $z_{12}=1$ give $a+2b\le36$, $a+3b\le41$ and $b\le6$ | 98 → 86 |
| 58a | [Audit of remaining open double grades](58-open-doubles/) | Decomposes $b\le6$ onto 7 grades; verifies $x_{20,4}=w_{17,1}=w_{17,2}=x_{19,8}$ and zero-ranges into `29,30,32,34` | Audit (86 unchanged) |
| 58b | [Doubling on the full third kernel at grade 15](58-grade15/) | All 64 masks with bit 1 in this kernel double to the same representative at grade 18 | 86 |
| 59 | [Retaining mask 68](59-mask68/) | The rank at 21 and a double compete even when $z_{12}=1$, giving $a\ge17$ | 86 → 84 |
| 60a | [The seventh differential from grade 29](60-stable29/) | $z_{29}=1$ and $E_8(200,29)=0$ | 84 → 69 |
| 60b | [Remaining targets beyond grade 27](60-targets15/) | At least six dimensions of the third kernel at 15 lift through 28 | 69 → 65 |
| 60c | [Common tests at 18 and 19](60-grade18/) | $2F^{16}G\subseteq F^{30}G$ and a joint restriction on $r,c_{19},c_{21}$ | 65 → 64 |
| 60d | [Products for the grade-15 double](60-products15/) and [incoming arrows at 32](60-incoming32/) | Conditional survival tests and a reduction of the ninth differential | 64 |
| 61 | [Unit 32 in grade 13](61-unit32/) | Two restrictions from a required double or loss | 64 → 62 |
| 62 | [The third differential from grade 33](62-lambda/) | $\lambda=1$ rules out additional rank at $Y_{31}$ | 62 → 59 |
| 63 | [The lift in stem 185](63-lift185/) | The mask 25 at grade 14 lifts through grade 20 | 59 |
| 64 | [The eta product at grade 21](64-eta21/) | No eighth differential from 21 to 29 | 59 |
| 65 | [Incoming arrows at 34](65-incoming34/) | $z_{21}+z_{23}\le4$ | 59 |
| 66 | [Moore comparison at 19](66-hidden19/) | Four normalizing classes extend through 21 | 59 |
| 67 | [The obstruction at 21](67-chi/) | The same test holds with both grade-14 top units | 59 |
| 68 | [The rank at 21 and two doubles](68-rank21/) | $r+c_{19}+c_{21}\le3+i_{18}$ and $a\ge21$ | 56 |
| 69 | [One more boundary at 18 or 19](69-incoming/) | $i_{18}+i_{19}\ge3$ gives $b\le5$, $a+2b\le34$ and $a+3b\le38$ | **49** |
| 70 | [Two vanishing ninth differentials](70-grade21/) | $z_{21}=3$ and any extra incoming boundary at 32 starts at grade 22 or earlier | 49 |
| 71 | [The remaining coefficient at 13](71-unit2/) | $p_{1158}=0$ gives the exact fifth obstruction row $[8]$ at 13 | 49 |
| 72 | [The third incoming direction at 19](72-incoming19/) | $i_{19}=3$, so $c_{19}=0$ | 49 |
| 73 | [Possible first symbols of a double](73-doubles/) | Five target lines, each of capacity one | 49 |
| 74 | [Global constraints on the 49 pairs](74-global/) | A [common annihilator](74-global/products.md) of the [two product images](74-outgoing/product-rank.md) gives $a+b\ge24$ | 46 |
| 74 | [High rank and generator count](74-rank/) · [Finite EHP and Moore tests](74-theory/) | [Three classes](74-theory/cuts.md) span a space of rank $h$. [Two relative groups](74-rank/relative.md) constrain equality | 46 |
| 74 | [One incoming line at 21](74-global/rank-one.md) · [Integer witnesses](74-global/count40.md) | $r=1$ gives $a+b\ge25$ and $a\ge22$ | **40** |
| 74 | [The full stage through 20](74-outgoing/finite20.md) · [The last incoming condition](74-theory/a29.md) | 32 generators through 20 and 27 for the image from the stage through 27. The [981 joint refinements](74-global/late_signatures.csv) retain every pair. | 40 |
| 75 | [No extra rank at 29](75-h/a29.md) · [Enumeration](75-h/a29.py) | The Moore comparison excludes both early starts, giving $A_{29}=0$ and $a+b\ge26$ | **36** |
| 76 | [Lower product](76-grade18/) · [Fourth-page source and target](76-grade18/lift.md) | A sphere comparison for the incoming row at 18. Its fourth differential remains open | 36 |
| 77 | [Finite decision procedure](77-decision/) · [Starting tables](77-decision/through17.json) | Exact lifting algorithm and at most 124 final double tests, conditional on the geometric columns | 36 |
| 75 | [No extra rank at 28](../A_28.md) · [Enumeration](75-h/a28.py) | $A_{28}=A_{29}=0$ gives $a+b\ge27$ and $a\ge23$ | **30** |
| 75 | [Finite doubles through 21](75-h/early21.md) · [Second normalization](75-h/x38.md) | $c_{21}\le i_{18}$ and $b+h\le4$ | **27** |
| 75 | [No incoming line at 21](75-h/in21.md) · [Signed checker](75-h/in21.hpp) | $i_{21}=0$ gives $a+2b\ge28+h$ | **26** |
| 75 | [The double at 21](75-h/erjoint.md) · [Joint check](75-h/erjoint.py) | $\theta=c_{21}=0$ gives $a+b\ge28+h$ and $a\ge25+2h$ | **22** |
| 78 | [The obstruction in degree 198](78-degree198/) | The rank tests at 33 factor through grade 19. A marked five-sphere source must start by 18 | 22 |
| 75 | [Comparison at 30](75-h/b30.md) · [Signed tests](75-h/rank38.py) | $c_{30}\le i_{18}$ gives $a\ge26$ and $b\le3$ | **20** |
| 75 | [The incoming line at 18](75-h/i18.md) · [Certificate](75-h/i18.txt) · [Enumeration](75-h/i18count.py) | $A_2+A_3=1$ gives $i_{18}=1$, $b+h\le3$ and $a\ge26+2h$ | **16** |

The [fourth differential into grade 37](41-incoming37/) takes the list from 430 to **406 pairs**. The [stable calculation](41-incoming37/stable.md) explains the earlier chart ambiguity. Grade 37 contributes no new split factor. That intermediate list and the old conditional list differ by 16 pairs in each direction.

### Historical calculation with an extra split in grade 37

The counts in sections 1 and 13 through 39 used the superseded split assumption. They give **406 pairs**. The [filtration-17 comparison](13-prime2-filtration17.md) reduces the December 23 list from 754 to 748. The [stable calculation](16-prime2-eleven-cells/detector.md) and [three rank losses](15-prime2-comparison/) remove another 74. [Filtration 20](17-prime2-filtration20.md) removes four. The [degree-177 calculation](20-prime2-degree177/) and the [line at 20](21-prime2-line20.md) remove another 42. [Compression](23-prime2-compression/) removes 17 more. The [jump test](24-prime2-jump15/) removes two. A [fourth differential](25-prime2-filtration24/) and a [doubling test](26-prime2-jump21/) remove 23 and three respectively. The [obstructions through five grades](27-prime2-fifth/) remove 32. The [second loss at 20](28-prime2-mask9/) and the [fifth differential into 25](29-prime2-filtration25/) remove 21 each. Separating [four incoming images](30-prime2-four-images.md) removes eight. The [degree-73 comparison](31-prime2-degree73/) removes 38. [Testing doubles at six grades](34-doubling/) removes another six, and the [test at 21](34-doubling/#adding-the-primary-test-in-filtration-21) removes four. [Reserving the loss at grade 13](38-prime2-counts.md) removes 18. The [second image at grade 25](35-comparisons/) removes 23. The [extension over the $\nu$ cone](39-nu/) removes six. The [integer checker](../data/bounds_current.py) covers all nineteen steps. Counts in the December 24 notes refer to the [754-pair snapshot](../data/baseline_754/).

| # | File | What it proves | Effect |
|---:|---|---|---|
| 1 | **[`01-prime2-dec23-f37.md`](01-prime2-dec23-f37.md)** | Assuming no incoming boundary at 15443, the filtration-37 class survives and splits ($a_{37} \ge 1$, $a \ge 4$) | **$787 \to 754$** (−33) |
| 2 | **[`02-prime2-dec20-summary.md`](02-prime2-dec20-summary.md)** | All Dec 20 prime-2 cuts + adjacent bound $a \ge 3 + b_{199} + b_{201}$ | **$948 \to 787$** (−161) |
| 3 | **[`03-structural-adams/`](03-structural-adams/)** | Stable Adams theorem, why rank-3 $d_3 \not\Rightarrow b \ge 3$, and **Theorem 3** ($Q_{41}$ & tail loss $c_{41}$) | Structural map |
| 4 | **[`04-general-lemmas.md`](04-general-lemmas.md)** | Unconditional $4A_n = 0$ (James), Theorem W, shadow audit, $p_{2330}/p_{2378}$ no-go, short-doubling audit | Audits & lemmas |
| 5 | **[`05-prime3-c5-proof.md`](05-prime3-c5-proof.md)** | Conditional finite Adams lift giving $\pi_{200}(S^3)_{(3)} \cong (\mathbb{Z}/3)^5$ | $c = 5$ |
| 6 | **[`06-prime5-and-odd-primary.md`](06-prime5-and-odd-primary.md)** | Summary of $\pi_{200}(S^3)_{(5)} \cong (\mathbb{Z}/5)^2$ and superseded $c = 6$ note | $d = 2$ |
| 7 | **[`07-prime2-dec24-checkpoint.md`](07-prime2-dec24-checkpoint.md)** | Dec 24 refinements on $X_{20}$, $Y_{20}[4]$, $X_{15}[256]$, and conditional exclusion table | Conditional |
| 8 | **[`08-prime2-z15-gates.md`](08-prime2-z15-gates.md)** | Dec 24 filtration-15 gates on $Z_{15} = U(201,15)$ ($I_{15} \ge 1$ vs $I_{15}=0$) | Conditional |
| 9 | **[`09-prime2-dec24-d3sq-and-f34.md`](09-prime2-dec24-d3sq-and-f34.md)** | All-$k$ $d_3 \circ d_3 = 0$ (432 new linear relations, `q7639..q7641=0`) and $s=34$ `pν` reduction | Conditional |
| 10 | **[`10-prime2-dec24-b1-campaign.md`](10-prime2-dec24-b1-campaign.md)** | $b \ge 1$ campaign: `HP23/HP11` $w=22$ & $E_3 \le 22$, `RP31` global $d_2^2=0$, `shift170` & `U(200,12)` | Conditional |
| 11 | **[`11-prime2-dec24-z15-and-detectors.md`](11-prime2-dec24-z15-and-detectors.md)** | Stem-199 `pν` hits, `Z15` $d_5$-gate forced by $h_3$, `p6`/`p2409` audit, aligned detector sweep | Audit / no-go |
| 12 | **[`12-prime2-dec25-p2487.md`](12-prime2-dec25-p2487.md)** | Six-cell spectrum $W$ + `w24`/`v18` proof (and `w18`/`k24` check) forcing $p_{2487} = p_{2488} = 0$ | **New exact $0$** (5 chart entries killed) |
| 13 | **[`13-prime2-filtration17.md`](13-prime2-filtration17.md)** | $c_{17}\le y_{17}$ and the joint bound at 18 and 20 give $3b-a\le 53$ and $a+3b\le 76$ | **$754 \to 748$** (−6) |
| 14 | **[Mixed third differential tests](14-prime2-mixed-tests/)** | $p_{2332}=q_{420}=0$ and $p_{2226}+p_{2229}=p_{1316}+p_{1322}$ | Exact relations |
| 15 | **[Three losses in the 200-stem](15-prime2-comparison/)** | $p_{2099}=p_{2315}=p_{2424}=1$, three rank losses and two preserved tests | **$748 \to 674$** (−74) |
| 16 | **[Eleven-cell calculation](16-prime2-eleven-cells/detector.md)** | $p_{5518}=1$ in the stable Moore chart and a [second proof of the comparison](16-prime2-eleven-cells/swap.md) | Stable input to 15 |
| 17 | **[Filtration 20](17-prime2-filtration20.md)** | A second missing direction gives $a+3b\le72$ | **$674 \to 670$** (−4) |
| 18 | **[Five-cell comparison](18-prime2-five-cells/)** | $p_{1322}=p_{11222}=p_{727}$, giving $p_{2226}+p_{2229}=p_{1316}+p_{727}$ | Exact relations |
| 19 | **[Degree 116](19-prime2-degree116/)** | $p_{727}=1$ via four quotient branches and the Moore class $i_M h_6$ | Exact value |
| 20 | **[Degree 177](20-prime2-degree177/)** | $p_{1316}=0$, forcing $z_{17}, i_{20}\ge1$ | **$670 \to 632$** (−38) |
| 21 | **[The line at 20](21-prime2-line20.md)** | $a+3b\le70$ and $b\le19$ | **$632 \to 628$** (−4) |
| 22 | **[Filtration 30](22-prime2-filtration30/)** | $p_{2378}=p_{7036}=0$, fixing the third rank at 30 | Exact value |
| 23 | **[Compression of sparse intervals](23-prime2-compression/)** | $p_{2337}=1$, forcing $z_{18}\ge1$ | **$628 \to 611$** (−17) |
| 24 | **[A jump or loss at 13](24-prime2-jump15/)** | $p_{1155}=1$, forcing $m_{13,15}+z_{13}\ge1$ | **$611 \to 609$** (−2) |
| 25 | **[A fourth differential into filtration 24](25-prime2-filtration24/)** | $[33]d_4 U(201,20)[2]=1$, forcing $i_{24}\ge1$ | **$609 \to 586$** (−23) |
| 26 | **[A double from 17 to 21](26-prime2-jump21/)** | $m_{17,21}+z_{17}+i_{19}+i_{20}+i_{21}\ge4$ | **$586 \to 583$** (−3) |
| 27 | **[Obstructions through five grades](27-prime2-fifth/)** | $z_{17}\ge2$ and $z_{20}\ge1$ | **$583 \to 551$** (−32) |
| 28 | **[Two independent losses from grade 20](28-prime2-mask9/)** | No nonzero vector in the plane spanned by masks 2 and 9 lifts through grade 25, forcing $z_{20}\ge2$ | **$551 \to 530$** (−21) |
| 29 | **[A fifth differential into filtration 25](29-prime2-filtration25/)** | $U(201,20)[5]$ lifts through 24 and fails at 25, forcing $i_{25}\ge1$ | **$530 \to 509$** (−21) |
| 30 | **[Four incoming images](30-prime2-four-images.md)** | Four incoming dimensions are separate from all losses at sources through 17, giving $3b-a\le44$ | **$509 \to 501$** (−8) |
| 31 | **[Two losses at filtration 16](31-prime2-degree73/)** | $p_{2330}=1$ gives $z_{16}\ge1$ and $i_{19}\ge2$ | **$501 \to 463$** (−38) |
| 32 | **[Cut-37 gap lemmas](32-prime2-dec26-cut37-lemmas/)** | Reconstructs `hidden34` ($I_{34,36}\le3$) and `missing37` (projected image $\le2$); records `stable-target` status | Upstream proof |
| 33 | **[The obstruction at 13](33-secondary/)** | $z_{13}\ge1$, two zero tests in grade 17 and $q_6=0$ | Used in 38 |
| 34 | **[Testing doubles at seven grades](34-doubling/)** | $a+3b\le61$, $3b-a\le41$ and $b\le17$ | **$463 \to 457 \to 453$** (−10) |
| 35 | **[The second fifth image in grade 25](35-comparisons/)** | $i_{25}\ge 2$ | Used in 38 |
| 36 | **[The first coordinate in grade 25](36-survivors/)** | The incoming fifth image has odd mask and maps to a stable boundary | Chart check |
| 37 | **[The page-four test at 12](37-orderfour/)** | $X_{12}[2]$ reaches page five | Partial survival |
| 38 | **[Combining the losses](38-prime2-counts.md)** | The grade-13 loss and five late images | **$453 \to 435 \to 412$** (−41) |
| 39 | **[Testing doubles over the $\nu$ cone](39-nu/)** | $a+3b\le56$ and $b\le15$ | **$412 \to 406$** (−6) |
| 40 | **[Checkpoint](40-checkpoint.md)** | Removes the extra split assumption | **486 → 430** (−56) |
| 41 | **[Incoming fourth differential](41-incoming37/)** | The grade-37 line is a boundary. A second calculation resolves the stable pinch. | **430 → 406** (−24) |

---

## Supporting Dec 20 proof notes (`prime2-dec20/`)

Click any group below to jump straight to individual proof notes behind `02-prime2-dec20-summary.md`.

<details>
<summary><b>Core grade cuts (filtrations 12–33, 948 → 787)</b></summary>

- **Filtration 21 (812 → 787):** [`twentyone.md`](prime2-dec20/twentyone.md)
- **Late sources at 23 & 26 (822 → 812):** [`latecharges.md`](prime2-dec20/latecharges.md)
- **Nine-cell test at 26 (846 → 822):** [`grade26.md`](prime2-dec20/grade26.md)
- **Two ranks at 33 (872 → 846):** [`grade33.md`](prime2-dec20/grade33.md), [`pairing.md`](prime2-dec20/pairing.md)
- **Transfer at 29 (931 → 872):** [`transfer29.md`](prime2-dec20/transfer29.md)
- **Through 18–20 & grade 15–17:** [`proof18.md`](prime2-dec20/proof18.md), [`delta.md`](prime2-dec20/delta.md), [`protect.md`](prime2-dec20/protect.md), [`lock20.md`](prime2-dec20/lock20.md), [`lift201.md`](prime2-dec20/lift201.md), [`no16.md`](prime2-dec20/no16.md), [`sigma16.md`](prime2-dec20/sigma16.md), [`jump15.md`](prime2-dec20/jump15.md), [`transport17.md`](prime2-dec20/transport17.md), [`sigma17.md`](prime2-dec20/sigma17.md), [`five13.md`](prime2-dec20/five13.md), [`last13.md`](prime2-dec20/last13.md), [`eta20.md`](prime2-dec20/eta20.md), [`late24.md`](prime2-dec20/late24.md)
- **Joint identity, evaluated in [15](15-prime2-comparison/)** · [`joint24.md`](prime2-dec20/joint24.md) ($p_{2099} = p_{2315}$) · [`hidden201.md`](prime2-dec20/hidden201.md)

</details>

<details>
<summary><b>Algebraic identities & adjacent degrees</b></summary>

- [`power.md`](prime2-dec20/identities/power.md), [`commute.md`](prime2-dec20/identities/commute.md), [`operations.md`](prime2-dec20/identities/operations.md)
- [`adjacent-identity.md`](prime2-dec20/identities/adjacent-identity.md), [`adjacent.md`](prime2-dec20/identities/adjacent.md), [`matching.md`](prime2-dec20/identities/matching.md), [`structure.md`](prime2-dec20/identities/structure.md)

</details>

<details>
<summary><b>Low-degree order-2 lift (<code>low/</code>)</b></summary>

- [`README.md`](prime2-dec20/low/README.md), [`corrected201.md`](prime2-dec20/low/corrected201.md), [`h4.md`](prime2-dec20/low/h4.md), [`incoming.md`](prime2-dec20/low/incoming.md), [`suspend5.md`](prime2-dec20/low/suspend5.md)

</details>

<details>
<summary><b>Auxiliary degree-76 / 170 constructions (<code>degrees/</code>)</b></summary>

- [`README.md`](prime2-dec20/degrees/README.md), [`s76.md`](prime2-dec20/degrees/s76.md), [`ord76.md`](prime2-dec20/degrees/ord76.md), [`reduce77.md`](prime2-dec20/degrees/reduce77.md), [`nubit.md`](prime2-dec20/degrees/nubit.md), [`moore170.md`](prime2-dec20/degrees/moore170.md), [`y170.md`](prime2-dec20/degrees/y170.md), [`four.md`](prime2-dec20/degrees/four.md), [`rp31.md`](prime2-dec20/degrees/rp31.md)
- Subfolders: [`corr15/README.md`](prime2-dec20/degrees/corr15/README.md), [`hopf/hopf.md`](prime2-dec20/degrees/hopf/hopf.md), [`hopf/h473.md`](prime2-dec20/degrees/hopf/h473.md)

</details>

<details>
<summary><b>Degree-198 powerlift & projective tests (<code>powerlift/</code>, <code>projective/</code>)</b></summary>

- `powerlift/`: [`README.md`](prime2-dec20/powerlift/README.md), [`carry.md`](prime2-dec20/powerlift/carry.md), [`mixed.md`](prime2-dec20/powerlift/mixed.md), [`calibration.md`](prime2-dec20/powerlift/calibration.md) *(draft)*
- `projective/`: [`README.md`](prime2-dec20/projective/README.md), [`Projective.md`](prime2-dec20/projective/Projective.md), [`Hopf198.md`](prime2-dec20/projective/Hopf198.md), [`coextension.md`](prime2-dec20/projective/coextension.md), [`half.md`](prime2-dec20/projective/half.md), [`p2178.md`](prime2-dec20/projective/p2178.md)

</details>

<details>
<summary><b>Late transfer & stage audits (<code>late/</code>, <code>audit/</code>)</b></summary>

- `audit/`: [`algebraic.md`](prime2-dec20/audit/algebraic.md), [`binary.md`](prime2-dec20/audit/binary.md), [`fourth.md`](prime2-dec20/audit/fourth.md), [`stages.md`](prime2-dec20/audit/stages.md)
- `late/`: [`beta/beta.md`](prime2-dec20/late/beta/beta.md), [`beta/gray199.md`](prime2-dec20/late/beta/gray199.md), [`moore_layers.md`](prime2-dec20/late/moore_layers.md), [`hopf_lift.md`](prime2-dec20/late/hopf_lift.md), [`hopf_split.md`](prime2-dec20/late/hopf_split.md), [`rel/transfer.md`](prime2-dec20/late/rel/transfer.md), [`rel/method.md`](prime2-dec20/late/rel/method.md), [`rel/minimal.md`](prime2-dec20/late/rel/minimal.md), [`dtest/README.md`](prime2-dec20/late/dtest/README.md), [`dtest/rows.md`](prime2-dec20/late/dtest/rows.md)

</details>

---

> Older snapshots, raw logs, notebooks, and the full 3,129-line historical odd-primary dossier are preserved in tag [`archive/pre-simplify`](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify).
