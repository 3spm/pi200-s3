# π₂₀₀(S³) compact research log

## December 21, 2026

**787 pairs remain under the project's hypotheses.** For the two-primary group $C_2^a\oplus C_4^b$, the [current table](Pi200-allowed.csv) consists of all integer pairs satisfying

$$
3\le a\le57,\quad 0\le b\le22,\quad a+b\le57,\quad a+2b\le59,\quad a+3b\le78,\quad 3b-a\le57.
$$

The [December 20 proofs](../bounds_20261220/) remove [161 rows](Pi200-excluded.csv) from the December 15 starting set. The final [four-cell restriction](../bounds_20261220/proofs/twentyone.md) removes 25 of the previous 812. The [conditional proof at three](Pi200-c5-proof.md) gives $c=5$ separately.

The [returned J and N maps](Pi200-return-analysis.md), [overnight audit](Pi200-overnight-audit.md) and [partial target results](Pi200-Targets-partial.md) do not eliminate further pairs. The [structural comparison](../structural_20261221/) gives an exact formula for losses on projection to stage 37. The index 32 calculated from the indicated six rows is conditional, and those losses were already included in the ledger. See [the handoff](../handoff/START-HERE.md) for the missing measurements.

---

## December 15, 2026 snapshot

All entries below record earlier bounds and use the terminology of their respective dates.

## 1. December 15 numerical bounds

For \(X=\pi_{200}(S^3)_{(2)}=C_2^a\oplus C_4^b\), let \(L=a+2b\) and \(G=a+b\). Under the project's stated comparison, convergence, exponent and chart hypotheses,
\[
 \boxed{3\le a\le61,\quad 0\le b\le25,\quad 3\le G\le61,\quad 3\le L\le64,\quad 3\le a+3b\le87.}
\]

Also \(\boxed{3b-a\le68}\). The December 15 outer region contained **948** integer pairs. At \(b=25\) the interval is \(7\le a\le12\). At \(a=3\) one has \(b\le23\), and at \(4\le a\le6\) one has \(b\le24\). Attainability remains open.

### Second test at filtration 16, 15 December 2026

The [new argument](../batch_20261215/transfer/plane16.md) lowers \(3b-a\) from 70 to **68**, removing \((3,24),(5,25),(6,25)\). Projecting the \(R\) equation on the third image in degrees 185 and 184 forces \(p_{1156}=0\). Subtract the actual order-two class at 13 before lifting. Then the relative doubles at 16 have at most one direction after ordinary boundaries. Keeping the kernel of the map to the absolute tower accounts for symbols that move to a later grade. This gives the new bound without assumptions on the size of the later Moore ranks. The individual ceilings on \(a,b\) are unchanged.

For jumps of length at least \(d=6,7,9,13,15,16\), the bounds on \(b+D_d\) fall by one each to **\(45,43,38,34,32,32\)**. With the rank sum \(\mathcal E\) defined below,
\[
 b\le15+\mathcal E,\quad 3b\le64+\mathcal E,\quad a+3b\le76+\mathcal E,\quad 3b-a\le58+\mathcal E,\quad b\le24+\sum_{t=16}^{37}e_{5,t}.
\]
The seven terms at \(19,20,25,29,30,34,37\) give \(3b\le68+\sum e_{d,t}\). Thus \(b=25\) requires \(\mathcal E\ge11\), a sum of at least seven on that smaller set, and at least one direction requiring a Moore boundary past \(d_4\). These are necessary conditions. No later rank is set to zero.

[Current region](Pi200-plane16-allowed.csv) · [Excluded pairs](Pi200-plane16-excluded.csv) · [Global ranks](Pi200-plane16-global.csv) · [Conditional ranks](Pi200-plane16-conditional.csv) · [Matrix check](../batch_20261215/transfer/plane16check.py) · [Integer certificates](../batch_20261215/transfer/plane16.json) · [Replay archive](Pi200-plane16.zip).

### Joint partial lifts and longer jumps, 15 December 2026

The [combined argument](../batch_20261215/transfer/rankcuts.md) gives **\(J_3\le18,\ J_3+J_4\le24,\ b+D_5\le47,\ b+2D_5\le70\)**, down from 20, 25, 48 and 71 under the project hypotheses. \(J_d\) counts independent actual doubles with a jump of exactly \(d\) and \(D_d\) counts jumps of at least \(d\). A correction at filtration 18 shares a single Moore column between targets 19 and 20. A hidden comparison from 28 gives \(c_{32}+c_{33}\le1+e_{5,33}\).

Let \(e_{d,t}\) count actual double symbols in filtration \(t\) whose pinches remain independent modulo ordinary boundaries and Moore boundaries through \(d_{d-1}\). Set
\[
 {\cal E}=\sum_{t\in\{16,17,19,20,21,25,29,32,33,34,37\}}e_{4,t}
 +\sum_{t\in\{18,22,26,30\}}e_{5,t}.
\]
Then **\(b\le16+{\cal E}\le16+E_4\)**, improving \(22+E_4\). Also \(D_5\le10+{\cal E},\ D_8\le4+{\cal E},\ a+3b\le77+{\cal E},\ 3b-a\le61+{\cal E}\). Using just the seven terms at \(19,20,25,29,30,34,37\) gives \(3b\le70+\sum e_{d,t}\). The later ranks remain unknown. The global ceiling \(b\le25\) and the 951-pair region are unchanged.

[Global rank table](Pi200-rankcuts-global.csv) · [Conditional table](Pi200-rankcuts.csv) · [Integer certificates](../batch_20261215/transfer/rankcuts.json) · [Rank calculation and matrix supplement](Pi200-rankcuts.zip).

### Partial lifts lower the ceiling on \(b\), 15 December 2026

The [finite-interval argument](../batch_20261215/transfer/longer.md) gives **\(15b\le389\)** and hence **\(b\le25\)**, down from 26. This removes \((8,26),(9,26)\) from the previous 953 pairs. The other marginal bounds are unchanged. A partial lift through 17 controls doubling through 17 even if it fails later. At 18 either an incoming loss pays for the missing dimension or the partial lift gives a double in a known plane. The argument keeps the preceding-layer boundary when passing between towers.

For \(D_d\) counting independent doubles that jump at least \(d\) filtrations, the bounds at \(d=5,6,7\) fall from \(24,23,22\) to **\(23,22,21\)**. Also \(b+D_5\le48,\ b+2D_5\le71,\ b+D_7\le44\). The exact ranks for jumps of four and five are each at most 22. The certificates for those cumulative ranks are independent of the final partial-lift normalization used for the \(b\) ceiling.

[Current pairs](Pi200-longer-allowed.csv) · [Rank table](Pi200-longer-bounds.csv) · [Small matrices](../batch_20261215/transfer/longer-input.json) · [Integer certificates](../batch_20261215/transfer/longer.json) · [Program](../batch_20261215/transfer/longer.py). The older archives below predate this calculation.

### Previous filtration jumps and the order-four rank, 15 December 2026

The [global calculation](../batch_20261215/transfer/jumps.md) gives \(b+D_8\le41\), where \(D_d\) counts independent actual doubling jumps of length at least \(d\). It also gives \(D_3\le25,\ D_5\le24,\ D_8\le19,\ D_{14}\le8,\ D_{18}\le4\) and \(\sum_{d\ge3} D_d\le207\). A partial half that later fails to lift is charged to an ordinary outgoing rank, at most once across overlapping intervals.

The [early Moore calculation](../batch_20261215/hsigma/early.md) and three [secondary zero coefficients](../batch_20261215/transfer/jumpeta.raw) protect the pinched mask 2 at filtration 12 from contributing to any of the three losses in filtrations 15–17. Their combined loss is at most one. This improves \(3b-a\le71\) to 70 and excludes \((4,25),(7,26)\).

Let \(E_4\) be the rank of actual double symbols whose pinches require boundaries beyond the Moore third differential, modulo ordinary boundaries, summed in filtrations 16–37. The [new matrices](../batch_20261215/transfer/jumpcones.json) and simultaneous inequalities give
\[
 b\le22+E_4,\quad 4b\le97+E_4,\quad a+3b\le80+E_4,\quad 3b-a\le67+E_4.
\]
More precisely, if \(Q\) counts just the contributions at 18, 20, 25, 30, 32, 34 and 37, then \(3b\le72+Q\). Thus \(Q\le2\) suffices for \(b\le24\). The late ranks are unknown. The ceiling at that step was 26.

[Remaining pairs](Pi200-jump-allowed.csv) · [Seven exclusions since the transfer calculation](Pi200-jump-excluded.csv) · [Jump ranks](Pi200-jump-bounds.csv) · [Conditional bounds](Pi200-jump-projection.csv) · [Replay supplement](Pi200-b-replay.zip) · [Checksum](Pi200-b-replay.sha256). Extract over [the transfer replay](Pi200-transfer-replay.zip). The supplement includes the seven-test calculation and the current log.

### First cut on short doubles, 15 December 2026

The [truncated tower starting at 13](../batch_20261215/transfer/bshort.md) improved the joint bound to \(3b-a\le71\), leaving 955 pairs. Across 309 local assignments, the part of the actual double subgroup accounted for through Moore second differentials has rank at most six. There are no one-step doubles and at most seven two-step doubles. The [third matrices](../batch_20261215/transfer/bthird.json) exclude any contribution through page three at 22, 32, 34 and 37.


### Earlier seven tests on doubles, 15 December 2026

At this stage the 960-pair region was unchanged. Let \(r\) count the independent new projected boundary dimensions from pages four and later in the six rows of the [proof](../batch_20261215/transfer/seven.md). The new necessary conditions are
\[
 a+3b\le\min(87,81+r),\qquad 3b\le\min(79,75+r).
\]
Thus \(b=26\) requires at least three such dimensions and \(a+3b=87\) requires at least six. If \(r\le2\), then \(b\le25\) and the count drops to **935**. A uniform cap that low remains open. Seven tests using right \(\eta,\nu\) give the estimate. A Moore-source \(h_4\) transfer bounds the total through page three by one. The [check](../batch_20261215/transfer/seven.py) uses 6,825 distinct original rows and leaves later differentials free.

[Integer projection](../batch_20261215/transfer/seven.json) · [Replay supplement](Pi200-seven-replay.zip) · [Checksum](Pi200-seven-replay.sha256). Extract the supplement over the transfer replay below.

### Two finite-source products, 15 December 2026

**92 more integer pairs excluded**. The outer region shrinks from 1,052 to **960**.
The ceilings for \(a,b,G,L,a+3b\) drop from \(64,27,64,67,91\) to
\(61,26,61,64,87\). The lower bounds stay at three split factors and \(b\ge0\).
At \(L=64\), necessarily \(a\ge18\).

The [partial right lift argument](../batch_20261215/transfer/PROOF.md) uses the
finite-source Adams comparisons for the Moore and \(\sigma\) cofibers. It
needs the right factors only through the third differential. The products
force \(p_{2257}=p_{2251}=1\), and the James–Hopf squares give
\(p_{2470}=p_{2354}=1\). This increases the outgoing ranks at 22 and 23
and the incoming rank at 26 by one each. Only two generator tests are lost.
With \(O=64-L-I\) the resulting inequalities give \(3b\le79-J\) and
\(a+3b\le87-2J\). No hidden extension is inferred from an intermediate cycle.

[Reproducible matrices](../batch_20261215/transfer/result.json) ·
[Remaining pairs](Pi200-transfer-allowed.csv) · [New exclusions](Pi200-transfer-excluded.csv) ·
[Offline replay](Pi200-transfer-replay.zip) · [Checksum](Pi200-transfer-replay.sha256).
Extract the archive and run `python3 -B batch_20261215/transfer/replay.py --quick`
for the new calculation. Omit `--quick` to include the previous certificates.

## Earlier checkpoints

### Joint lift and coextension calculation, 15 December 2026

The new ceiling for \(b\) is **27** (previously 29). The bound on \(a+3b\) falls from **94 to 91**. No new global lower bound is used beyond the three split classes. [Proof](../batch_20261215/PROOF.md) · [Secondary calculation](../batch_20261215/c17/proof.md) · [Matrix certificate](../batch_20261215/driver/split_joint.json).

1. The actual class at filtration 12 always has a Moore extension, even if the earlier possible James–Hopf preimage dies. All 20 lift and subspace choices give the same capacity bound. The class at 13 is independent of the two James–Hopf images there. Together these changes give \(b\le28\).
2. A hidden \(\sigma\) product and two cone tests force the entire weight-128 row of \(d_3:U(202,15)\to U(201,18)\) to vanish. The new calculation checks 111 XOR witnesses using 3,664 distinct secondary equations. It frees the coextension test at filtration 17 from the earlier assumption on \(p_{2506}\).
3. Use \(I,O\) as in the earlier joint ledger and \(J\le O\) for outgoing rank at \(U(201,17)\). Then \(a\ge10-I-J\), \(G\ge41-I-2O+2J\) and \(L=67-I-O\). Hence \(3b\le83-J\) and \(a+3b\le93-I-2J\). In particular \(L=67\) forces \(a\ge15\). The signed mixed comparison supplies three of the generator tests.

4. Starting at filtration 14 gives a [further generator test at 18](../batch_20261215/fiber/v14.md). A secondary \(\eta\) calculation checks 27 identities from 3,133 ordinary equations. Counting doubling from earlier filtrations separately gives \(G\ge42-I-I_{13}-2O+2J\) and hence \(a+3b\le92\). At \(L=67\) this forces \(a\ge17\).

5. A [joint test at 17](../batch_20261215/fiber/v17.md) cancels a shared choice of lift between the Moore comparison and right \(\eta\). This step uses the signed Moore-source comparison in the same coordinates as the right action, and the stable symmetry stated in that proof. It gives \(G\ge43-I-I_{13}-I_{14}-2O+2J\), hence **\(a+3b\le91\)**. If \(L=67\), then \(a\ge19\). Without the additional joint test, retain the result of step 4.

The [pair count](../batch_20261215/driver/split_joint.json) drops from 1,071 to 1,055 after steps 1–4 and to **1,052** after step 5. These are integer pairs allowed by the bounds. No existence is implied. From this point \(b\ge1\) would exclude 62 pairs, \(a\ge4\) would exclude 28, and \(L\le66\) would exclude 22. The six-cell construction gave equal contributions of 56, which cancel. The wider Kervaire operation scan supplied no new rank.

Use [the combined replay](Pi200-batch-replay.zip) for the new results. Extract and run `python3 -B batch_20261215/replay.py` from the extracted root.

### Third split factor, 15 December 2026

Lift selection raises the lower bounds for \(a,G,L,a+3b\) from 2 to **3**. The bound \(b\ge0\) and all ceilings are unchanged. [Proof and rank criterion](../lower_20261215/LIFTS.md) · [Rank certificate](../lower_20261215/root/scale/selection.json) · [Standalone replay for all three factors](Pi200-lift-replay.zip).

1. In the shifted fiber of the Moore comparison, the \(Sq^1\) column of a lift of \(U(60,12)\) is forced by the degree-three comparison equation. The doubled obstruction has no earlier incoming source. This leaves only row 367, removable by \(d_4(334)\). The remaining obstruction rank is zero. The selected lift excludes the last possible \(d_6\) on \(U(61,8)\). All later targets are controlled by explicit arrows and high comparison.
2. Correct the degree-61 class in filtration 20 before testing its order. Its double lies in \(X_{55}\nu^2+X_{41}\bar\kappa=0\). A degree-62 representative removes a possible filtration-7 top term. The compatible two-cell attachments and the right lift give a third order-two class in degree 200. Its symbol in filtration 13 has mask 1, independent of all doubles, whose symbols lie in the span of mask 32.

Run `python3 -B lower_20261215/verify.py` after extracting the new archive. The replay verifies the finite calculations. The written proof supplies the tower, convergence and geometric arguments under the project assumptions.

### Second split factor, 14 December 2026

The earlier construction raised the same lower bounds from 1 to 2. [Proof](../lower_20261215/LOWER.md) · [Earlier replay](Pi200-lower-bound-replay.zip).

1. A degree-61 class of order two yields an actual \(A:S^{131}\to S^3\) killing both \(\nu,\eta\). A joint cone extension and a corrected degree-65 lift give a map \(BL:S^{200}\to S^3\) of exact Adams filtration 12, mask 3. All potential incoming sources vanish. The primary double from the sole filtration-11 line is zero, hence \(2X\subset F^{13}\). This separates \(BL\) modulo doubles from the old high-filtration split generator, proving \(G,L\ge2\).
2. For a compatible choice the double is \(d\,vN\theta_5y\). Three sums of 1, 123 and 3 secondary equations give \(vN\in F^{16}\pi_{73}S^3\). This entire subgroup is in the image of \(\eta\), and the corrected \(y\) can be chosen with \(\eta y=0\). Commutation in the specified stable ranges now kills the double. The two independent residues in the image of \(X[2]\to X/2X\) prove \(a\ge2\).

### Previously established ceilings

The joint bound \(a+3b\le94\) excludes \((a,b)=(8,29),(9,29),(11,28)\) after imposing the other ceilings. Thus \(b=29\) forces \(a\le7\), and \(L=67\) forces \(b\le27\). No exact pair is established.

The proof uses the assumed resolution comparison, stable tracks, filtered actions, chart data, convergence, support and exponent four. The filtered James–Hopf and signed secondary comparisons are explained in [R_comparison.md](../bockstein_20261214/R_comparison.md) and [R_secondary.md](../bockstein_20261214/R_secondary.md). The numerical replay tests their consequences. It does not prove the geometric hypotheses. The earlier prime-three result \(c\in\{5,6\}\) is unchanged.

### Reproduction

The supplement [Pi200-bounds-replay.zip](Pi200-bounds-replay.zip) contains the calculation, raw matrix slices and certificates. After extraction, run `python3 -B bounds.py` in the bockstein_20261214 folder. See [joint_bound.md](../bockstein_20261214/joint_bound.md) and [joint_bound.json](../bockstein_20261214/certificates/joint_bound.json). The earlier master archive remains the source for the historical sections below.

### Independent changes to the length and generator counts

|Calculation|Change in \(L\) ceiling|Change in \(G\) ceiling|
|---|---:|---:|
|Shifted cone at filtration 37|−1|−1|
|Outgoing 31, incoming 17, second incoming 23|−3|−3|
|Incoming 24, outgoing 23, incoming 26|−3|−3|
|Outgoing 24|−1|−1|
|Outgoing 21 and second incoming 27 via \(R\)|−2|−2|
|Total since the supplied log|−10|−10|

The four filtration bands 12–19, 20–26, 27–36, and 37 onward contribute at most 39/37, 19/18, 7/7 and 2/2 to \(L/G\), respectively. The cone removes its last possible kernel line. The two new ordinary comparison squares force chart bits 2343 and 2472. The second incoming line at 27 is independent of the earlier \(Q_2\) line.

Let \(I\) be the extra outgoing rank in stem 201 at filtrations 12–16 beyond the three previously counted, \(O=67-L-I\), and \(r=1\) for \(I=0\), zero otherwise. Rank transport gives \(a\ge6-I\) and \(G\ge39-I-2O+r\). The extra \(r\) follows from the width-32 identity \(R_{201,12}=(3,0)\). If \(I=0\), this gives an order-two lift with nonzero initial symbol and saves a generator in the prefix. In every case \(I+r\ge1\). Thus \(3b=2L-G-a\le89\) and \(a+3b=2L-G\le95-I-r\le94\). This last step changes the joint region without further changing either individual ceiling.

### Bockstein matrices

The independent checkpoint replay checked 40 hashes and 846 columns, recovering \(95-39-44=12\). For the shared containing family of secondary assignments the extension through filtration 105 projects 444,805 equations with rank 120,671. The ranges enclose every allowed assignment. Their endpoints need not all be geometrically realizable.

|Filtrations|Coefficient \(E_3\) dimension|Rank in|Rank out|First Bockstein homology|Rank out on \(E_4\) at most|Rank out on \(E_5\) at most|
|---|---:|---:|---:|---:|---:|---:|
|14–24|93–95|38–39|40–44|12–14|37|37|
|12–32|144–148|56–58|64–69|21–24|53|51|
|12–105|248–252|89–91|91–96|65–68|80|77|

At one assignment in the restricted system, the tuple (dimension, incoming rank, outgoing rank, homology) in 12–40 goes from \((141,56,58,27)\) on \(E_4\) to \((136,56,56,24)\) on \(E_5\). The raw columns are in [page5.json](../bockstein_20261214/certificates/page5.json). The actual derived homotopy Bockstein has rank \(b\) by [the exact couple](../bockstein_20261214/beta2.md). The pagewise drops do not yield another reduction to \(b\).

The six parallel workers checked the same higher-differential system. Their further constraints did not establish an additional global loss. All research workers stopped at the joint improvement. The unfinished width-36 secondary run and stem-210 extension contribute no credit. No paid API work was started in this continuation.

## 2. Earlier Bockstein calculations and conventions

### Exact target identities

For M^n=Cofib(2:S^n→S^n), the high-dimensional abelian exact couple is X_(n+1) --2→ X_(n+1) --j→ [M^n,S³] --k→ X_n --2→ X_n. β₁=jk lowers n by one; its image is X_n[2]/(X_n[2]∩2X_n), hence rank a at n=200. Derived exact couple replaces X by 2X; the image of β₂ is 2X₂₀₀ under exponent four, hence rank b. Actual coefficient groups need not be F₂-vector spaces. Do not substitute the stable Moore target or ordinary Adams d₂ for the actual second homotopy Bockstein. Source: `ab_rank_workspace/computation/ledger_rank_note.md`.

For ordinary U second-page spaces V_s(n), write A_s(n):V_s(n)→V_(s+1)(n) (primary h₀), D_s(n):V_s(n)→V_(s+2)(n−1) (ordinary d₂), T_s(n):V_s(n)→V_(s+2)(n) (first hidden doubling). In the archived source-Moore calculation (`work/differentials/hidden.md`, eq.3),

    E2^M(s,n)=ker A_s(n) ⊕ coker A_(s−1)(n+1)
    d2^M(x,[y])=(D_s(n)x,[T_s(n)x+D_s(n+1)y])
    β(x,[y])=(0,[x]) ∈ E2^M(s,n−1).

β²=0 and β commutes with d2^M. On E₃, compute rank from these raw quotient matrices or use the independently verified formula in V_s(n):

    P=ker A_s(n) ∩ ker D_s(n) ∩ T_s(n)^−1(im D_s(n+1)+im A_(s+1)(n))
    R=im A_(s−1)(n)+im D_(s−2)(n+1)
      +T_(s−2)(n)(ker A_(s−2)(n)∩ker D_(s−2)(n))
    rank(β|E3)=dim(P+R)−dim R.

P is the set of bottom vectors extending to d₂^M cycles; R is the pure-top incoming Moore boundary space plus primary ambiguity.

### Completed first Bockstein calculations, n=200, s=14–24

|s|E₂ rank|E₃ rank at common zero-free-variable assignment|E₃ enclosing range (all relevant local affine parameters)|
|--:|--:|--:|--:|
|14|6|5|3–5|
|15|8|7|6–7|
|16|4|3|3|
|17|7|5|4–5|
|18|4|4|4|
|19|4|3|3|
|20|4|4|4|
|21|6|5|5|
|22|2|2|2|
|23|3|3|3|
|24|6|3|3|
|sum|54|44|40–44|

340,688 affine equations, pivot rank68,047, one shared secondary free-variable-zero assignment. 50 Moore spaces,35 d₂ maps,35 β maps. Independent low-pivot replay checks2,135 vector columns, quotient descent, squares, naturality and all ranks; independent P/R formula agrees. 21,040 exhaustive local evaluations (repeated parameters shared within each local problem) prove eight invariant rows and enclosing sum40–44, conditional on the geometric identification. This is not a global parameter enumeration; the local extrema need not jointly occur. The containing family may include nongeometric assignments. No rank bound on actual a or b follows yet.

**Archived checkpoint, independently verified in §1.** at the same selected secondary assignment, compute β homology of the Adams E₃ Moore-source complex in stem200 using incoming β from stem201 and outgoing β to199. Exact saved results:

|s|dim E₃ᴹ(200,s)|incoming β rank|outgoing β rank|β homology dim|
|--:|--:|--:|--:|--:|
|14|11|5|5|1|
|15|11|3|7|1|
|16|8|4|3|1|
|17|7|1|5|1|
|18|10|6|4|0|
|19|10|5|3|2|
|20|10|4|4|2|
|21|6|1|5|0|
|22|4|2|2|0|
|23|11|4|3|4|
|24|7|4|3|0|
|sum|95|39|44|12|

Producer checks incoming/outgoing d₂ squares, β descent and β²=0; no failures. Dimension formula 95−39−44=12. This is β-homology **on a selected Adams page**, not the second homotopy Bockstein page and not b=12. Exact kernel/image bases, E₂ lifts, incoming/outgoing matrices, raw input hashes retained. No new independent audit was run after stop. Other concurrent extensions were interrupted before usable outputs were saved: no tightened 40–44 interval, no f12–32 rank table, and no E₄ Moore-source d₃ computation claimed.

Files and commands from extracted master root:

    python3 -B bockstein_workspace/primary/replay_moore_bockstein.py
    python3 -B bockstein_workspace/primary/enumerate_beta3.py
    python3 -B bockstein_workspace/primary/compute_moore_bockstein_pages.py --archive .
    python3 -B bockstein_workspace/next/beta_homology/compute_beta_homology.py --archive .

The first two fast replays require only included snapshots. The third/fourth re-extract from the original full primary/secondary files; ~40 seconds previously. Current rank ranges and explicit matrices are in `bockstein_workspace/primary/{beta3_exhaustive_ranges,moore_bockstein_pages,moore_bockstein_raw}.json`. Latest checkpoint `bockstein_workspace/next/beta_homology/{beta_homology_result,beta_homology_raw}.json`; log `compute.log`. Complete report `outputs/Pi200-Bockstein-calculations-2026-12-14.md`.


### Updated ordinary/hidden doubling checkpoint

Promoted431 point extends to retained δ=0 guarded U/M family: 6,386 equations rank6,218; both embeddings,13,049 U observations,1,872 Moore rows,813+1,632 available squares checked. Only selected low-band change U20120 columns (0,0,0,16,16,0). New f23 boundary is line16, kills 22→23 primary doubling in this point. Low f12–26 selected quotient dim65, H rank0, T rank3, kernel62, kernel/image59; links (12,2)→(14,68), (17,2)→(19,4), (24,4)→(26,4). All HH/HT/TH/TT composites zero. The formal C₂^59⊕C₄^3 is just one compatibility witness; no assertion b≥3. Exact 120-column replay shows deeper doubles can give every formal low rank3..32 (gaps≥5); with remaining *scalar* high/tail slots global rank38 still fits (gaps≥7). This rules out deducing b≤37 from those leading matrices plus scalar capacities alone, not from all possible constraints. Do not repeat saturation exercise.

    python3 -B bockstein_workspace/moore/replay_updated_doubling.py --archive .
    python3 -B bockstein_workspace/rank/filtered_rank_saturation.py --archive .

## 3. Prior upper-bound computation (77)

`higher_comparison_workspace/README.md`; `outputs/Pi200-higher-comparison-2026-12-14.md`. Exact degree3 mixed row gives [9]H0(U20120[8])=1 uniformly in unfixed primary/secondary parameters. Retains both cV products and signed mod4 carries; two Nassau corrections vanish after reduction. Independent polynomial reconstruction:260,318 equations, rank230,559,140 raw XOR proofs. N0(U20120[8])=N0(U20121)=0 uniformly; Moore D₂ columns[2,0,0,2], target leading[0,0,2,2,2]. Therefore [28]d₃_U(U20120[8])=1 in U20023, exact B₂=0, source certified second-cycle with zero lift carry. New incoming f23 rank costs one independent length unit. Can overlap paid target16 so G unchanged. Band20–26 length26→25, low12–19 stays40/38. These allowances predate the improvements in §1.

Historical differential and coupled relation ranks were 431/518. Only new promoted bit relation 1+p2449+p2450+p2451=0. `higher_comparison_workspace/computation/promoted431/{point,relations,necessary_point_replay}.json` are current, superseding 430/517. Repaired bits2451,2456, one common orientation; 2,445 rank criteria,7,857 chart-map ranks,14,321 ordinary comparison equations,2,133 Boolean polynomials,91 exact image preimages pass. Only the old two zero-loss coordinates for f23 withdrawn; all other U and M d₃ maps unchanged at this point. No geometric realization. Other nine fixed-primary equations not promoted. Exceptional f17 primitive still needs off-cycle tertiary data.

    python3 -B higher_comparison_workspace/bootstrap_inputs.py
    python3 -B higher_comparison_workspace/computation/independent_candidate_polynomial.py
    python3 -B higher_comparison_workspace/audit_incoming_candidate.py

## 4. Ledger and completed earlier searches (avoid rerunning)

The main ledger is `work/sub60/audit/current_budget.json` (historical 78/74; subtract latest independent f23 length unit using `higher_comparison_workspace/computation/length_credit.json`). In filtration f use N_f=codim final-cycle reps Z_f, B_f boundary reps, C_f preimage in Z_f of associated graded of doubles; loss N_f+dim B_f for L, N_f+dim C_f for G. Source elimination or target boundary can replace a detected double rank; account exactly once. m19/m30/m33/p31/Pd0, U20033[128], exhausted f35/36 already paid. Earlier f28 E₄=0 uses Z₂=<1,2,8>, B₂=<2>, independent g²V third boundary[1] and I28 bit8; N26+C28≥3. f25 outgoing d₃(U20025[2])=U19928[1]≠0 via g²x and sphere chart6144→6339; no extra unknown stable chart isomorphism. See `work/bound_improvement/filtration28/proof.md`, `work/sub60/operations/out25.md`, `work/sub60/audit/filtration25.md`.

- **Low f12–19** (`low_band_workspace/`, report `outputs/Pi200-filtrations-12-19-2026-12-14.md`):45 raw dims,3 outgoing/2 incoming losses→40; 2 doubling credits→38. Both δ guards with D₂U20012=D₂U20112=0 give ≥34/40 leading comparison kernel; row dims2,6,6,8,3,6,4,5, guaranteed kernel0,6,6,7,3,5,3,4. q71=q8=0 new pure comparison conditions; q65·β=0 residual;86 free comparison params still same kernel.75 stable factors→1727/1312 equations redundant. Shared boundary d₄ model ranks2,2,4,3,5; explicit σ² d₅ route nine zero columns; integral η compatibility and full Cν coefficient comparison add no loss. Historical400/487 point repaired at430/517; current ordinary point remains finite.
- **f20–26** (`filtration20_26_workspace/`, report `outputs/Pi200-filtrations20-26-2026-12-14.md`):340,688 equations fix14 ordinary d₂ maps. E₂ dims4,6,4,5,6,3,4; E₃ dims4,5,3,5,4,3,4. Old common E₄ dims4,5,2,5,4,2,4; now f23 loses1 at current point. B₃M19526 contains16 via raw zero-source product, condition v≠0,v≠u.96 pairs→89 image conditions,91 explicit preimages,30 new independent equations to430/517; one 23-var row no affine restriction. d₄ scan1007 rows/1653 vectors/258 detectors, d₅1215 factors, bounded d₆ all no new endpoint loss. T25=[0,0,40] absorbed B₂20027; T26=[0,8,0,0] absorbed B₃20028. Branch coefficients ε=p930,θ=p2358 yield historical L≤78−ε−2θ,G≤74−ε; neither proved nonzero, avoid overlapping f23 charge. Replay `python3 -B filtration20_26_workspace/verify_package.py`.
- **Numerical upper pass** (`numerical_upper_workspace/`, report of same name):276/363→400/487, U20135[128]→U20038 nonzero d₃ but same old Moore boundary8 modulo<4,25>, tail2+1=3 unchanged. Actual Cη/Cν/Cσ, width24 Cν,14,024 squares; both δ branches feasible. d₄/₅/₆ no new endpoint. Replay `python3 -B numerical_upper_workspace/verify_final.py`.
- **Global operation/rank theorems** (`work/global_rank_20261213/`, `work/global_rank_20261214/`): partial A-module square-zero chain completion iff pushout Ext¹ classes vanish after adjoining incoming image. For T²=S²=0, invariant U, fT=Sf, J=U∩TV,F=fU, extension iff f(J)⊆SW; minimum rank dimF+dim f(J)−dim S(F). 4,892 small cases,152 repairs; comparison squares215,296 tests. Nilpotent longer-Jordan gap exists abstractly, not in current h₀ pattern. Weighted tensor shared-loss rank lower bound ceil(rank K/d) after correct paid quotient restrictions; no gain for homogeneous disjoint h₀. q74=0 implies a28=a30=a81=a84=0, rank272→276, no direct endpoint. Earlier ν coherence97 params, 41 relations from q22=q25=0, rank231→272. Full group extension rank identities below. Read reports for scope; no more credit from old low-band formal models.
- **Unstable/Moore common systems** (`work/upper_restart/`, `work/newlemma/`, `work/sub60/`):163→166→231→272→276→400→430→431 projected. Two OR conditions x3128∨x3129 and x3362∨x3363 retained. h₄² whole-factor Leibniz forces d₃(U19324[16])=0 mod<2>; d₄(U20035[32])≠0 already paid. Old witnesses before later constraints invalid in current family. Do not promote pointwise failures to uniform obstructions.

## 5. Lower bound and δ (separate open routes)

`work/lower_bound_20261213/`, `outputs/Pi200-lower-bound-route-2026-12-13.md`. Candidate U(200,34) compares to Moore mask32 in (196,33), pinches to Ph₁x186,28. **Survival through E₁₀**, outgoing tests pass, d₉ sources 8 and10 excluded; χ(96)=0 proved using relative Q′=Σ⁻²C(ηp₆), cells0,2,4,6, crossed η and corrected F lift W′=517. Known split C₂ represented at filtration≥93; final survival at34 would imply G,L≥2. It is not yet proved. U2017,U2018,U2019,U20110,U20111=0, also U2029=0; f≤6 absent. Remaining incoming pages d₁₀–d₂₂. f9 actual primary rank sums8,480,383 and8,483,017 verified in `work/global_rank_20261214/filtration9/source_vanishing_supplement.json` (closes former d₂₅ concern).

**Continue d₁₀** in `work/lower_bound_20261213/theory/incoming_d10_sphere_correction.md`. Strict source7, recovered sphere chart-to-Lin (24,18,17,16,4,32), residual M[27,31), S[27,33) compatible pinch. Need λ(RY)=ρ(RY)=0 at B19726; nonstrict source2 separate. Direct residual K=<1,2,4,8,128>, sphere corrections <2,4,9>, quotient reps1,128 with independent tests(0,1),(1,1). All sphere preimages of Moore1 have nonzero d₂=16; χ96 corrections don't change tests. Four-cell F⁺ primary lift qα=0. Need F-origin witness, not more short product enumeration. Correct older page-nine asserted cycle space: only <2,4,8,16> certified at S19725, raw4 repairs old raw1. Historical d₉/χ unresolved notes superseded. Do not use chart15027→15674 (rank conflict), failed cropped taf19; rebuilt core28=t28w19 passed.

δ exact ordinary coefficient: D_U19914[1]=α32+δ1024; D_U20015[128]=δ8. rank d₂^{C₂}(200,15)=2+δ; branchwise G≤74−δ, δ unresolved. Both explicit low-zero guards and enlarged cycle128/129 common δ branches verified. Cone and short-product probes not sufficient: Cν width18 joined 32,211 equations zero new projected relations, Sq¹ naturality4,243 zero additional, η/ν strict tests lose target, all short factors≤27 exhausted except known η relation. `work/delta/theory/invariance.md`, `work/delta/nonlinear/shared_delta_branches.md`, `work/delta/products/result.md`. Actual δ=1 would earn generator improvement only; do not select branch by convenience.

## 6. Aggregate exact-group alternative

Use W=hofib(S¹→Ω²S³), X=π197W_(2). Stages T_k=P_(2^k)W and layers D_k; support/convergence premise removes sixth layer in relevant degrees. L=Σ_{k=1}^5ℓD_(k,197)−Σ_{k=2}^5(u_k+v_k) with incoming/outgoing actual image *lengths* in full preceding stages. The first-stage full-fiber exact sequence π197M₂→π197Φ→X→π196M₂→π196Φ; Φ entire remaining fiber, not second layer. Write B=π197Φ,C=π196M₂,I=im f,J=coker f,K=ker g. L=ℓB+ℓC−ℓI−ℓim g. With 4X=0, E:K[2]/2K→J[2]/2J via doubled lifts, e=rank E; a=a_J+a_K−2e, b=b_J+b_K+e. G=gB+gC−ρ−σ−e where ρ=rank(I→B/2B), σ=rank g(C[2]). Endpoint imbalance a≥|a_J−a_K|; ≥2 would force b≤37; one actual b≥1 implies a≤73. No values determined. Earlier stage two extra directions killed later; last-three-layer relation G,L≥4−ν permits1; tmf/height-one tests no new factor. See `outputs/Prime2-lower.md`, `work/higher/lower/aggregate.md`, `ab_rank_workspace/theory/Rank_Formulas_for_a_b.md`.

## 7. Archive instructions and integrity

Master ZIP includes the pre-existing 4,753-entry archive (with index/checksum/current log updated), all listed Bockstein source matrices, portable replays and the interrupted checkpoint. `outputs/Pi200-work-log-history-through-bockstein.md` preserves the complete previous 652-line chronology; `outputs/Pi200-work-log.md` is this compact index. The earlier original START-HERE is preserved as `outputs/START-HERE-historical.txt`. `SHA256SUMS` lists payload hashes. Old large external audit/input archives are not necessarily present; some historical replays need additional originals. Do not rerun 323MB-worth of input construction just to verify a small rank snapshot. Prioritize exact proof plus independent replay for any new credit. The updated ledger is in §1. Keep all geometric premises explicit and record any further update in this one master log.
