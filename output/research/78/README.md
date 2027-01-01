# Earlier tests for the 22 pairs

These research notes and replay packets use the hypotheses of [the project](../../../README.md) at [b2c61dc](https://github.com/3spm/pi200-s3/tree/b2c61dcc28d97ffba56cc5770a38c1502d3af753). The proposed exclusions in these notes are conditional. The [degree-198 result](../../../math/78-degree198/) gives a stronger bound on one of the necessary sources.

The [comparison at 30](../../../math/75-h/b30.md) has since excluded $(25,4)$ and $(25,3)$. The joint test below replays the earlier model and checks the exclusion against the current list.

| Question | Argument | Verification |
|---|---|---|
| How could the pair count fall? | [Initial plan](pi200-s3-plan.md) | [Current candidates](../../../data/allowed.csv) |
| Could an extra incoming class force a positive rank? | [Degree 202](K-proof-attempt.md), [terminal test](K-terminal-vanishing.md) | [Checks](K-proof-packet.zip) |
| What would prove all three extra ranks vanish? | [Vanishing roadmap](K-zero-roadmap.md), [checklist](K-zero-checklist.csv) | [Checks](K-zero-checks.zip) |
| What does the unique witness for $(25,4)$ require? | [Joint product bound](target-25-4.md) | [Replay](check-25-4.py) |
| Can grade 18 exclude six pairs? | [Two earlier differentials](grade-18-progress.md) | [Checks](grade-18-checks.zip) |

Run the joint test from the root with `python3 -B output/research/78/check-25-4.py .`. Each zip archive includes its own replay directions.
