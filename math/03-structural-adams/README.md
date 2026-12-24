# Structural theorem and π₂₀₀(S³) checkpoint

**21 December 2026 • Structural audit.** No new pair was excluded. Under the inherited hypotheses, 787 candidates remain out of the original 948. The exact values of $a,b$ are open. No remote jobs or new research searches are required to inspect this checkpoint.

| Quantity | Retained bound |
|---|---|
| $a$ | $3\le a\le57$ |
| $b$ | $0\le b\le22$ |
| $a+b,\ a+2b$ | at most 57 and 59 respectively |
| $a+3b,\ 3b-a$ | at most 78 and 57 respectively |

Only $a=9,10,11,12$ remain at $b=22$. These are necessary conditions. The [candidate list](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/outputs/Pi200-allowed.csv) matches both the copy in the [December 20 verification tree](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify/bounds_20261220/) and the copy in the [partial-return archive](../../data/certificates/Pi200-Targets-partial-checks.zip).

[Two-page proof summary](Adams-comparison.pdf)

## What was established

1. [The stable theorem and its proof](01-theorem.md) compare the lengths of mod-$p$ Adams differentials with elementary divisors. Equations (2) to (4) couple the columns. Equation (11) is an exact target-filtration identity. The uniform constants use classical vanishing lines.
2. [Examples and audit](02-audit.md) give an infinite family with length equal to the sum of the delay and the exponent, a sharp missing-column example, and a review of proof dependencies. Priority is unverified.
3. [The unstable application](03-application.md) proves why the rank-three differential cannot be used to infer $b\ge3$. Theorem 3, equations (13) to (15), gives an exact correction for provisional images in a principal tower. Section 6 gives a conditional index 32 from six saved chart rows. No further reduction of the inherited length ceiling follows.
4. [Numerical replay](../../data/structural/targeted-replay.log) verifies the 161 inherited integer certificates, the checks at 29, 26 and 21 and the filtered-group test. [Moore replay](../../data/structural/moore.log) checks the two low Moore rows. [Finite checks](../../data/structural/audit.log) cover 25 groups, 1,430 elementary steps, 3,155 three-step chains and a formal tower for each pair. [Image checks](../../data/structural/image-checks.log) cover 445 subgroup cases and 7,220 single-interval comparisons. The formal examples deliberately isolate the comparison. They do not realize the whole unstable chart.
5. [Two chart columns](../../data/structural/crossings.log) give losses 3 and 2 subject to the explicit row premises in §6. The relevant saved data are in evidence/rows-before.json, evidence/rows-after.json and the chart inside the partial-return archive. They are related sources.

## Assumptions left open

* The stable results are proved for spectra. A compatible stable model of the unstable target has not been supplied. No such model is needed in Theorem 3.
* The previous number 787 assumes the actual principal tower, convergence, support, the exponent-four form, the supplied chart and the ordinary, signed, finite-source, Moore, suspension and stable comparisons specified in [the inherited summary](../02-prime2-dec20-summary.md). Only the stated checks were replayed, not the entire historical proof chain. The archived $c=5$ concerns the prime three only.
* Specializing Theorem 3 uses the [tail bound](evidence/cut37.md), the last paragraph of [the filtration-38 proof](evidence/tail-d4.md) and the split-class premises in [the seed](evidence/seed.md), [the self-map lift](evidence/filtration.md) and [the filtration argument](evidence/independence.md). The affine fourth-page rows in §6 require independent geometric justification before promotion. The losses there are not used in the pair ledger.
* The projected group $Q_n$, remaining losses after 40, and the doubling deficit are unmeasured. The Moore $E_3$ Bockstein homology dimension 26 does not decide them. The earlier relation $p_{2099}=p_{2315}$ leaves their common value open. The eight retained trial modules failed the stated necessary tests. See [the partial-data audit](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/outputs/Pi200-Targets-partial.md) and [overnight audit](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/outputs/Pi200-overnight-audit.md).

## Priorities on resumption

1. **Measure the image in stage 37.** Obtain the invariant factors of $Q_{41}=\mathrm{im}(\pi_{200}P_{<41}\to\pi_{200}P_{<38})$ from actual lifts, retaining the action of doubling. This choice avoids the two conditional corrections at 39 and 40. A proof of $q_2=0$ there would imply $b=0$ even without a tail bound. In general $b\le q_2$.
2. **Bound the remaining correction.** For that same image, certify a bound $C$ on the sum of all remaining ranks from source filtration at most 37 in degree 200 to target filtration at least 41 in degree 199. Then $b\ge q_2+z_{41}-C$. If $C=z_{41}$, the two multiplicities are determined. Certify the two crossing columns separately only if using the earlier stage.
3. **If those ranks remain inaccessible, target the actual Moore obstruction maps.** The identity in [the Moore comparison, §2](../prime2-dec20/identities/structure.md) uses both mod-two and mod-four sources on the same actual lifts. The older $w$-test alone removes at most six rows from the present set even at $w=0$. Do not spend another run on the rejected fixed modules without changing the failed condition.

[One-at-a-time sensitivity](../../data/structural/sensitivity.csv) gives 55, 109 and 162 removals for hypothetical $b\ge1,2,3$, 85 for $a\ge7$, 105 for $a+b\ge17$ and 100 for $a+2b\ge22$. These are conditional counts, not predictions. No further search was started.

## Offline verification

Use Python 3.11 or newer with assertions enabled. Run these commands from the `structural_20261221/` directory. They read the frozen data without changing the ledger.

~~~bash
python3 -B certificates/verify.py
python3 -B certificates/verify_images.py
python3 -B certificates/crossings.py
python3 -B evidence/verify_moore.py
python3 -B certificates/image_bounds.py --help
~~~

The last command documents a conditional evaluator. Supply a projected group's actual cyclic exponents and bounds on the tail loss only when available. The numerical stage group is not included because it has not been computed.

For the larger targeted replay, use a C++17 compiler and a Python build with SQLite deserialization. From this directory run

~~~bash
(cd ../bounds_20261220 && bash ../structural_20261221/certificates/recheck.sh)
~~~

The [outputs directory](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify/outputs/) contains the odd-primary proof and verification packages, including the return, overnight and partial-target checks. The [verification tree](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify/bounds_20261220/) contains the two-primary proofs and their dependencies. Some original notes refer to files in the historical project. Large raw job archives are excluded. The partial input is nested in its verification ZIP. The [checksum list](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/SHA256SUMS-20261221) is relative to the repository root.
