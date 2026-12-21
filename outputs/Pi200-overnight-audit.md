# Second overnight update for π₂₀₀(S³)

**787 pairs remain.** The newer return archive sharpens the finite calculations but supplies no verified additional exclusion of a pair. Under the inherited hypotheses the two-primary group has the form (ℤ/2)ᵃ ⊕ (ℤ/4)ᵇ. The previously established c = 5 concerns the three-primary group. It contributes nothing to the two-primary rank calculations.

| Quantity | Current necessary bound |
|---|---|
| a | 3–57 |
| b | 0–22 |
| a + b | ≤ 57 |
| a + 2b | ≤ 59 |
| a + 3b | ≤ 78 |
| 3b − a | ≤ 57 |

At b = 22 the list still contains a = 9, 10, 11, 12. All 787 pairs have explicit integer witnesses for the 371 current inequalities. An integer witness alone cannot establish that a particular group occurs.

## What the additional data determines

The signed and kernel outputs at widths 36 and 34 both give zero for the seven queried positions in the Moore column with top degree 202, filtration 12, input mask 8. The nontrivial controls are 48–52 in the second-differential chart. Their coefficients vanish directly in the returned equations. The earlier column was allowed to vary. The aggregate rank of the linear conditions in the shared control coordinates rises from 191 in the earlier download to 212, including the 107 historical rows. These ranks count equations. They do not count excluded pairs.

The following table uses the first Moore Bockstein on Adams page three at top degree 201, summed over filtrations 12–37. The two earlier possibilities are correlated across grades.

| Quantity | Before imposing the new equations | After |
|---|---:|---:|
| Dimension | 160 or 161 | 161 |
| Incoming Bockstein rank | 61 or 63 | 63 |
| Outgoing Bockstein rank | 72 | 72 |
| Bockstein homology dimension | 26 or 27 | **26** |

The surviving case gives 161 − 63 − 72 = 26. The only changed local tuples (dimension, incoming, outgoing, homology) are filtration 12, now (3, 2, 1, 0), and filtration 14, now (11, 5, 5, 1). This homology is on an intermediate Adams page. Later differentials, survival and extension information are still needed to obtain the actual homotopy rank b.

## Transfer to the ordinary chart

I applied the combined control equations to the earlier chart, reduced third-differential expressions modulo the affine relations before lifting their coefficients, then propagated the naturality and composition tests. The dimension of the affine variation of the jointly projected ordinary columns drops from 39 to 36. This comparison uses common source columns and quotients by the sum of the two possible boundary spaces. The local changes occur on the fourth differential from degree 200, filtration 17 (2 to 0), and degree 201, filtration 14 (4 to 3). A fixed projection need not fix the actual differential.

The shared linear conditions still permit both values of control 500. In the refreshed chart all 16 assignments of 2099, 2330, 7441 and 2294 pass a simultaneous finite test of 570 Boolean equations and 545 composition conditions. Explicit witnesses take the unit and coordinates 298, 455, 6790, 30941, together with the chosen nonzero bits. The all-zero branch also satisfies the 44 residual zero-cost tests. These are witnesses for the stated finite tests only.

The detector span has rank 1,443 and reaches 2099, 2294 and their sum. A reachable test still needs a value. The direct and adjacent searches report no surviving candidate on their uniform ordinary screens. Failure to detect a surviving factor does not prove its absence.

## Integer searches and coverage

All 20 nested archives matched the expected inputs and internal file digests. Fourteen workers completed their plans. The signed and kernel workers each returned seven completed widths, three of the four wide workers stopped early, and branch 000 contains 106 of 197 tasks. The audit uses only the supplied file. No missing or unresolved calculation is counted as a contradiction.

The five ledger runs gave 3,935 checked pair certificates. Of these, 787 are unconditional within the project. The other four runs and the 20,275 extra branch checks use additional hypotheses. Twenty-nine of the 31 conditional scenarios have full integer coverage. Two cover only 300 pairs each. The [scenario table](Pi200-overnight-scenarios.csv) records the hypotheses. Each exclusion is specific to its scenario. The counts overlap.

For the branch searches, 1,530 finite models and 2,225 exclusion trees passed replay. The trees contain 14,366,098 nodes and rule out trial thresholds or assignments within their specified finite objectives. They are separate from exclusions of (a,b). Another 106 searches reported unknown.

The [compact check bundle](Pi200-overnight-checks.zip) verifies the main finite claims using saved projections and the full current ledger witnesses. It does not rerun the remote signed eliminations or prove the underlying topological hypotheses. Extract it and run `python3 -B check.py` in the extracted folder.

The [current pair list](Pi200-allowed.csv) remains unchanged. Source archive SHA-256 `99ac8ae06e8d9958f7661b8b5e926ab0a6c256f25c8f0c568c643a8909338e6a`.
