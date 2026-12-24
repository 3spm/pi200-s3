# The two-primary part of π₂₀₀(S³)

**787 candidate pairs remain out of 948 in the supplied list.** These are necessary conditions under the inherited hypotheses. The isomorphism type remains open in this calculation. A surviving pair has passed the tests applied so far. Existence of a spectrum or a tower with the prescribed pair has not been proved.

Write X = π₂₀₀(S³) at 2 as (ℤ/2)ᵃ ⊕ (ℤ/4)ᵇ. Write G = a + b for the dimension of X/2X and L = a + 2b for log₂|X|. Then b = L − G and a = 2G − L. The complete outer region in [the table](../data/baseline_787/allowed.csv) is

    3 ≤ a ≤ 57       0 ≤ b ≤ 22
    a + b ≤ 57       a + 2b ≤ 59
    a + 3b ≤ 78      3b − a ≤ 57.

At b = 22 the remaining values of a are 9 through 12. For a = 3 the largest b is 20. The 161 excluded pairs are listed in [the exclusions](../data/baseline_787/excluded.csv). The adjacent rank result below gives additional information without assuming unknown positive ranks.

## How the bounds changed

| Calculation | New restriction at this step | Before | After |
|---|---|---:|---:|
| Cutoff through 18, with the signed tests | 3b − a ≤ 66 | 948 | 944 |
| Relative comparison through 20 | a + 3b ≤ 86 | 944 | 941 |
| Both degree-201 columns protected | 3b − a ≤ 65 | 941 | 938 |
| No double begins at filtration 16 | 3b − a ≤ 64 | 938 | 935 |
| A single direction at 17 and a joint obstruction at 20 | a + 3b ≤ 85 and b ≤ 24 | 935 | 931 |
| Moore transfers in stems 15 and 33 | a + 2b ≤ 62, a + b ≤ 60, b ≤ 23, a + 3b ≤ 82 and 3b − a ≤ 61 | 931 | 872 |
| Second independent third differential at 33 | a + 2b ≤ 61, a + b ≤ 59, a + 3b ≤ 81 and 3b − a ≤ 60 | 872 | 846 |
| Nine-cell detector and three independent incoming ranks at 26 | a + 2b ≤ 60, a + b ≤ 58 and a + 3b ≤ 80 | 846 | 822 |
| Independent late sources at 23 and 26 | b ≤ 22, a + 3b ≤ 79 and 3b − a ≤ 58 | 822 | 812 |
| Four-cell restriction at filtration 21 | a + b ≤ 57, a + 2b ≤ 59, a + 3b ≤ 78 and 3b − a ≤ 57 | 812 | 787 |

[The new four-cell proof](prime2-dec20/twentyone.md) gives p2152 = 1. A shared coefficient in two secondary calculations vanishes on restriction to a Moore space. Consequently the third differential has rank at least two from filtration 21. This accounts for the [25 new exclusions](../data/baseline_787/newly-excluded.csv) from [the previous list](../data/baseline_787/previous812.csv).

Start with the [incoming region](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/batch_20261215/transfer/plane16.md) and the supplied chart conventions. The ordinary second-page group U(n,s) has absolute degree n and filtration s. All masks are decimal encodings of binary vectors.

* [Through 18](prime2-dec20/proof18.md) extends the comparison to the second Moore bottom and controls all of filtration 15. The [signed test](prime2-dec20/delta.md) removes the free correction in filtration 13. The [protected column](prime2-dec20/protect.md) controls one source of extra incoming rank.
* [Through 20](prime2-dec20/lock20.md) bounds the number of doubles visible by that filtration. Charging a missing dimension to the same ranks in degrees 199 and 200 gives G ≥ 42 − 2(64 − L). Thus a + 3b = 2L − G ≤ 86.
* [The second lift](prime2-dec20/lift201.md) controls the remaining early column. Let p be the extra outgoing rank at filtration 12 in degree 201, k its sum over 13 through 17, and O = 64 − L − p − k. Then a ≥ 11 − k and G ≥ 41 − min(1,p) − 2O. Substitution gives 3b − a = 2L − G − 2a ≤ 65 + min(1,p) − 2p ≤ 65.
* [Vanishing in grade 16](prime2-dec20/no16.md) combines the earlier Moore test with the image of right η followed by R. The only common symbol is a boundary. The same exclusion follows from a comparison with the cofiber of σ. This uses [the fourth-differential comparison](prime2-dec20/sigma16.md).
* [The exact test at 15](prime2-dec20/jump15.md) expresses this rank using just two coefficients on the surviving subspace. Their values are still open.
* [The single-direction theorem at 17](prime2-dec20/transport17.md) uses the [comparison at grade 17](prime2-dec20/sigma17.md), [the five sources](prime2-dec20/five13.md) and [the last source](prime2-dec20/last13.md). It leaves at most one independent double in that grade.
* [The joint exclusion](prime2-dec20/eta20.md) uses a [common test at 24](prime2-dec20/late24.md) for three earlier classes. A maximal rank in grade 17 would prevent the maximum in grades 18 and 20 from being attained together when all the relevant losses vanish. The new integer certificates give a + 3b ≤ 85 and b ≤ 24. This step excludes (20,22), (17,23), (14,24) and (11,25).

* [Two linked differentials](prime2-dec20/transfer29.md) remove 59 pairs. The first product determines a common coefficient in degrees 163 and 168. The second forces a third differential from degree 201, filtration 26, into degree 200 at 29. The obstruction to lifting its right η preimage also forces an outgoing fourth differential at 24. The [independent product calculation](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/proofs/right29.py) and [rank checks](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/proofs/transfer29.py) use the supplied stable tables and an extracted window of the original resolution.

* [Two independent outgoing ranks at 33](prime2-dec20/grade33.md) remove 26 more pairs. The [product formula](prime2-dec20/pairing.md) allows a nonzero differential on the right. The [checker](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/proofs/grade33.py) verifies the two ranks modulo the full earlier boundary space.

* [The nine-cell test](prime2-dec20/grade26.md) forces a third differential in degree 171. Two Moore products carry the sign to degree 200, and a separate σ-cofiber product separates the new rank from both previously paid ranks. Those 24 exclusions remove the largest remaining a for each b. The proof uses the finite-source comparison for the nine-cell spectrum and its quotient.

* [Two independent late sources](prime2-dec20/latecharges.md) tighten the early-source count. This step removes ten pairs, including every pair at b = 23.

* [The joint third-differential identity](prime2-dec20/joint24.md) gives p2099 = p2315. The value is still open. This result does not enter the 787-pair count.

## A new lower bound from adjacent degrees

Put Aₙ = πₙ(S³) at 2 and bₙ = dim 2Aₙ. The [power identity](prime2-dec20/identities/power.md) and [commutation laws](prime2-dec20/identities/commute.md) yield an [exact rank formula](prime2-dec20/identities/adjacent-identity.md) in every degree n ≥ 10. In degree 200 the [adjacent-degree calculation](prime2-dec20/identities/adjacent.md), followed by [the corrected order-two lift](prime2-dec20/low/README.md), gives

    a ≥ 3 + b₁₉₉ + b₂₀₁.

The extra step constructs an involution with symbol 1 in U(201,12). It shows that the early class omitted in the adjacent-degree test contributes no new double. This result alone leaves the pair count unchanged because neither neighboring rank is known to be positive. The [filtered classification](prime2-dec20/identities/structure.md) gives a second way to recover b from the ranks of multiplication by two on filtration intervals.

## New auxiliary results

* The [degree-76 and degree-170 constructions](prime2-dec20/degrees/README.md) now give x of order two with xη = 0 in degree 76. The [two-cell construction](prime2-dec20/degrees/moore170.md) then gives an order-two element in degree 170 and the required adjacent coefficient in degree 171. The [first extension test](prime2-dec20/degrees/four.md) supplies those coefficients on the suspended real projective 15-skeleton through level 13. A full extension on the 31-skeleton would give b ≥ 1 and exclude 57 pairs. Such an extension is still unproved.
* The [degree-198 survival test](prime2-dec20/powerlift/carry.md) requires p₂₁₇₇ = 1 for the indicated class to survive. Its existence is unresolved. The companion [geometric calibration](prime2-dec20/powerlift/calibration.md) is a draft and is not used in these bounds.
* The [two-cell comparison](prime2-dec20/powerlift/mixed.md) excludes every jump from 20 to 23 and determines the third differential on mask 9 at U(199,26) to be 2. The six overall bounds remain unchanged.
* For the [degree-198 candidate](prime2-dec20/projective/README.md) the [filtered Moore comparison](prime2-dec20/powerlift/README.md) fixes the primary R columns to 0, 0, 2. The third differential on symbol 2 is now zero or mask 64. A separate comparison proves that any survivor with the required bit must have order four in degree 198. The proposed shortcut using an order-two input is therefore unavailable. These results add no exclusions to the table yet.
* The [leading-transfer calculation](prime2-dec20/late/beta/beta.md) gives five independent involutions in a two-stage fiber. For the argument see the [stage comparison](prime2-dec20/audit/stages.md), [binary calculation](prime2-dec20/audit/binary.md), [fourth stage](prime2-dec20/audit/fourth.md), [first transfer](prime2-dec20/late/rel/transfer.md) and [Moore lifting test](prime2-dec20/late/moore_layers.md). If w is the elementary rank lost to incoming classes from earlier stages, this implies a + b ≥ 6 − w including the periodic class. The full replay checks the recorded transfer data and the dual certificates. Regenerating the large underlying transfer resolution is a separate calculation in proofs/late/rel/replay.sh. No value of w is assumed for the pair count. The [sigma calculation](prime2-dec20/late/beta/gray199.md) resolves a separate extension in the fourth stable layer, with H₁₉₉ ≅ (ℤ/2)².

## Which calculations would matter most

These are one-at-a-time sensitivity calculations using all 787 rows, without any hypothesis about which outcome is likely. None of the bounds in this table is asserted here.

| Hypothetical lower bound | Pairs removed | Remaining |
|---|---:|---:|
| b ≥ 1 | 55 | 732 |
| b ≥ 2 | 109 | 678 |
| a ≥ 7 | 85 | 702 |
| a ≥ 13 | 221 | 566 |
| G ≥ 17 | 105 | 682 |
| G ≥ 25 | 252 | 535 |
| L ≥ 22 | 100 | 687 |
| L ≥ 33 | 240 | 547 |

See [all thresholds](../data/sensitivity.csv) in the rows tagged latest. Possible reductions generally overlap and must be recomputed after a change to the region.

## Reproduction and assumptions

From this directory run the following with Python 3.11 or newer and assertions enabled. For the complete run use a C++20 compiler available as c++ or set CXX.

    python3 -B bounds.py
    python3 -B verify_all.py --full
    python3 -B sensitivity.py

The first command checks the exact integer combinations in [the certificate file](../data/baseline_787/certificates.json) against the constraints, then compares the pairs, exclusions and filtration jumps to the saved tables. The second also reruns the original endpoint checks, independent signed equations, selected cone and product calculations, low-degree suspension comparisons and finite group tests. The optional flag --generate on bounds.py regenerates certificates using the supplied optimizer. Work on a copy when regenerating.

The collection includes relevant data from Pi200-New-Chat.zip and supporting calculations from the earlier project, including the stable chart data of [Lin, Wang and Xu](https://zenodo.org/records/14875701). References to the larger earlier project identify the origin of inputs. Only the subset needed here is included.

The calculations inherit the [tower and chart hypotheses](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/batch_20261215/transfer/PROOF.md), the [older lower-bound inputs](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/lower_20261215/LOWER.md), the order-four exponent bound, convergence and filtration support, and compatibility of the principal Adams tower with the ordinary, signed mixed, finite-source, suspension and stable comparisons in the cited notes. The replays check finite algebra and counts. The identifications with actual maps and the geometric arguments require the stated hypotheses and mathematical proofs. There is no machine-checked derivation of those hypotheses here. See the [separate conditional proof at three](05-prime3-c5-proof.md).
