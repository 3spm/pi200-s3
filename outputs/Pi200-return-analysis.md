# What the returned comparison maps change

**787 pairs remain. No additional exclusion is certified.** The current bounds on the two-primary group are unchanged. In particular, b ≤ 22, a + b ≤ 57, and a + 2b ≤ 59. When b = 22, a can still be 9 through 12 in the outer region. See the [current list](Pi200-allowed.csv).

## Coverage

All 11 new layers from 10 through 20 are stored for both J and N. The index covers every row of the 22 operation files. It checks the generator and word degrees of all 145,682,718 terms in 8,351 rows, including operations of degree as high as 200. The original archive is needed to retrieve the terms by index.

The full index is distinct from the part used in the bound calculation. The primary check used 663,545 returned terms in operation degrees through 21, together with the earlier layers. The mixed secondary calculation used comparison degree through 19. Higher-degree terms remain available. The calculation does not claim to exhaust all consequences of those terms.

* The unit coefficients agreed with the lists in the archive. In the primary window, commutation with the differential passed on 4,306 J generators and 4,683 N generators. The reconstructed S⁵ dimensions matched all 1,176 entries of the independent overlap, in absolute degrees 42–125 and filtrations 0–13.
* In the second-page comparison, the same ordinary calculation with zero comparison maps gave 102 independent restrictions. Including J and N gave 107. The five extra conditions set the second-page coordinates 19, 23, 37, 45 and 61 to zero. Parameter numbers are local to this chart.
* For example, the Moore-space differential from degree 201, filtration 12 on input 4 previously had the form 68 + 8u + 32v in binary masks. The comparison eliminates u. Input 8 maps to 68 and the other two basis inputs map to zero. In that affine comparison considered alone the rank can be one or two. **Correction after incorporating the known lift.** The extension of bottom mask 3 is a second cycle (release/proofs/lift201.md). In the top-first basis it is 4 + 8 plus an element of the span of 1 and 2. Both top inputs have zero second image here. Its image is therefore 32v, forcing v = 0 and rank one. This lift already enters the current bound. The two ranks in the archived control check refer only to the relaxed affine calculation.

## Direct test of the bound

Applying the pre-existing constraints to the old chart first is important. A fourth-page relation linking degrees 200 and 201 also appears in that control. The ordinary entries agree exactly for all 785 exported columns in degrees 200 and 201 on pages 2–4. For the 719 columns with target information sufficient for the projection test, the joint affine image has dimension 39 in both runs and the images coincide. This comparison retains shared coefficients between columns. It makes no assertion about missing boundary data.

After including the known incoming rank at filtration 26, the final comparison tested 240,470 scalar naturality conditions. In the resulting reduced system, setting variable 455 to one and the other free variables to zero satisfies all 542 projected square-zero equations and 51 selected tests for no additional rank loss. Index zero represents the constant one. This is a witness for these finite tests only. It does not construct a tower or show that every surviving pair is realizable.

## Next computations, in order

1. **Screen wider comparisons for the joint filtration 14–16 test.** Start with operation widths 22–25 in the absolute-degree window ending at 204. Use the archived words to build the missing comparison rows, sharing variables across the ordinary sphere, Moore space and Hopf cofibers. Test whether the row span detects either p2099, p2330, or their sum. For a detected direction, recover a small source, verify that it is realizable and compute the secondary obstruction. The current pooled screen at widths 16 and 20 has rank 377 and misses all three directions. A negative screen is a reason to change source families before running a large elimination.
2. **Evaluate the filtration 12 detector.** The same screen does detect p2294. Detection identifies a functional that can be measured. Its value still needs to be proved. For the source at degree 188 and width 16, use the full lifted comparison and the common signed secondary correction from degree 203, filtration 15 to degree 203 and 201, filtration 13. In the current secondary calculation the three-term sum remains free. Check whether a larger common system or a second source fixes it, then verify the transfer to the ordinary differential.
3. **If the wider screen misses, change direction.** Look for a lower bound on adjacent doubles using the existing inequality a ≥ 3 + b₁₉₉ + b₂₀₁. A proof that b₁₉₉ + b₂₀₁ ≥ 4 would exclude 85 current pairs. No such lower bound is asserted here.

### Conditional payoff

The following counts apply only after proving the corresponding independent rank changes in the original chart. The LP calculation checks the dual inequalities with exact arithmetic and counts their effect on the current 787 pairs. These are scenario counts, not predictions. A zero value on any of these tests gives no positive rank charge from that test alone.

| Hypothesis | Additional ranks required | Excluded | Left |
|---|---|---:|---:|
| p2099 = 1, using p2315 = p2099 | z14, z15 and i19 each ≥ 1 | 62 | 725 |
| p2330 = 1 | z16 and i19 each ≥ 1 | 41 | 746 |
| Both equal 1 | z14, z15, z16 each ≥ 1 and i19 ≥ 2 | 108 | 679 |
| p2294 = 1 alone | z12 ≥ 1 | 21 | 766 |
| All three equal 1 | Both rows above together with z12 ≥ 1 | 132 | 655 |

Here z denotes an additional outgoing rank in degree 200 and i an additional incoming rank. At filtration 19 the two projected incoming masks are 4 and 2. Their independence matters. Merely excluding the simultaneous zero case in the first two bits would already remove 41 pairs by taking the intersection of the two exclusion lists. All three positive charges would lower the maximum b to 21.

## Rechecking the finite comparisons

Extract [the checks](Pi200-return-checks.zip) and run `python3 -m returned.verify` from the extracted directory with Python 3.11 or later. This checks the supplied chart comparison, the five additional linear constraints, the Moore ranks, the finite nonlinear witness, index totals, conditional counts and current pair table. It uses saved projections. Rebuilding those projections and the exact dual calculations requires the original research workspace. The historical proof suite was not rerun.
