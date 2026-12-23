# π₂₀₀(S³) research handoff

**23 December 2026.** Start with the [754-pair table](../bounds_20261223/allowed.csv) and the [filtration-37 proof and replay](../bounds_20261223/README.md). The [787-pair baseline](../bounds_20261220/README.md) is retained separately. The exact two-primary isomorphism type remains open.

Under the project's exponent, chart, comparison and convergence assumptions, write $X=\pi_{200}(S^3)_{(2)}\cong C_2^a\oplus C_4^b$. The current outer region is

$$
\begin{gathered}
3\le a\le57,\qquad 0\le b\le22,\qquad
a+b\le57,\qquad a+2b\le59,\\
a+3b\le78,\qquad 3b-a\le57.
\end{gathered}
$$

At $b=22$, the remaining values are $9\le a\le12$. No positive lower bound on $b$ has been proved. The [three-primary calculation](../outputs/Pi200-c5-proof.md) gives $c=5$ under its stated inputs.

## Where to resume

1. Read the [structural audit](../structural_20261221/) and [finite-stage correction](../structural_20261221/proofs/03-application.md). The first-column obstruction prevents inferring $b\ge3$ from the known rank-three differential.
2. Compute the invariant factors of the image $Q_{41}$ of degree-200 classes from the stage through filtration 40 in the stage through 37. Bound the remaining outgoing loss from sources through 37 to targets at or above 41 in degree 199. Under the split-class assumption, the surviving image $B$ gives $b=\dim 2B$ and $a=1+\log_2|B|-2b$.
3. Keep the [returned comparisons](../outputs/Pi200-return-analysis.md), [overnight data](../outputs/Pi200-overnight-audit.md) and [partial target audit](../outputs/Pi200-Targets-partial.md) distinct. The Moore first-Bockstein dimension 26 on page three does not determine the rank of doubling on $B$. The index 32 between projected groups is conditional on six chart rows and cannot be charged again.
4. Rank new calculations by their [effect on the current set](../structural_20261221/results/sensitivity.csv). Keep shared variables across filtrations. For example, the [joint identity](../bounds_20261220/proofs/joint24.md) proves $p_{2099}=p_{2315}$ and leaves the shared value open.

## Reproduction

The [offline checks](../README.md#verification-and-replay) include the numerical certificates, the finite group and crossing checks, and instructions for the larger replays. The [research log](../outputs/Pi200-work-log.md) preserves the earlier results. The [December 15 file map](Handoff-index/FILE-MAP.md) and [theory leads](THEORY-LEADS.md) describe that earlier snapshot. No paid service is needed for verification.
