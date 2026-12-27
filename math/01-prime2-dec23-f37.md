# A filtration-37 split factor: 787 → 754 pairs

> **Superseded.** [The unstable fourth differential](41-incoming37/) hits the proposed class. The [stable calculation](41-incoming37/stable.md) shows that 15443 and 15442 agree modulo the third boundary. The conditional argument is retained to explain the historical tables.

Conditional on the project's convergent principal Adams tower, exponent-four
premise, Baer comparison, stable chart and filtered lower-bound inputs.
The inherited tail bound is length(F^37 X) ≤ 2 and there is a split
involution w in F^93 X. See the [raw outgoing cycle](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/work/exponent/lower37.md), the [tail bound](03-structural-adams/evidence/cut37.md) through the gap-two argument, and the [protected early involutions](prime2-dec20/identities/adjacent.md).

## The incoming-boundary test

The existing raw-cycle calculation for U(200,37) mask 32 shows that it
passes all outgoing tests, irrespective of whether it is hit. It uses a
stable Moore coextension of η and injectivity on the indicated outgoing
targets. It does not use the extra d3 in pre33.md.

The Baer comparison sends mask 32 on E2 to Moore mask 128 at (196,36).
The Moore pinch sends that to Lin mask 16 in S(195,36). Multiplication by
η from S₂(194,35) has columns (16,0) in Lin coordinates, so its only
nonzero image is mask 16. In the Lin–Wang–Xu chart basis this same
product takes 15044 to 15443 (level 9000). We assume explicitly that
15443 is a permanent cycle and receives no differential. The replay
checks the recorded chart entry. A cycle can still be hit, so the
no-incoming condition is part of the stable chart input. These two
product calculations identify mask 16 without matching the
individual source basis vectors. By naturality no differential can hit
the unstable class. The archived outgoing argument gives the other
half of survival. Convergence now gives a lift x in F^37 X whose
composite pν has exact stable sphere filtration 36.

The Moore cofiber sequence implies that all values of pν are killed
by two. Thus pν kills 2X. Since it sends F^38 X into stable filtration
at least 37, x is not in 2X+F^38 X. The inherited tail bound gives
F^38 X=⟨w⟩: it has length at least one from w and at most one because
the quotient in grade 37 is nonzero. Doubling raises filtration at
least one, so 2x lies in F^38 X, where the only nonzero element is
the inherited split involution and is not a double. Thus 2x=0.

Therefore the induced filtration on X[2]/2X has a nonzero grade-37
class, giving precisely a₃₇≥1 in the ledger. The two known actual
involutions in grades 12 and 13 are independent from x,w modulo
doubles: the former symbol survives modulo doubles, and the latter
has bit 1, absent from all doubles in that grade. Finally pν
distinguishes x from w modulo doubles because w has higher
filtration, and w is independently nonzero modulo doubles. So a≥4.

## Correction to the chart interpretation

The earlier version counted 15442 and 15443 independently on page
four. The signed calculation gives $d_3 S(196,33)[5]=[17]$ modulo
the second boundary 4. The two representatives are 1 and 16, whose
sum is precisely 17. Hence on page four the fourth image kills
both representatives of the same class. The absence of an explicit
incoming arrow with label 15443 in the chart did not settle the
question.

## Exact arithmetic and replay

Add only a₃₇≥1 to the original ledger. The exact nonnegative duals
give b≤21, a+3b≤77 and 3b−a≤54, removing 13 pairs. The independent
bound a≥4 removes 20 more. See the [754 remaining pairs](../data/baseline_754/allowed.csv) and [33 new exclusions](../data/baseline_754/excluded.csv).
From the repository root, run:

    python3 -B data/replay_dec23/replay.py

No optimizer is used on replay. It verifies the archived stable chart,
the comparison column, the η product in two resolution slices, seven
integer duals, and both CSVs. The author's chart also passed the same
checks; optionally append --author /path/to/S0.js with a copy from
https://waynelin92.github.io/ss/kervaire/S0.js. Chart conventions:
https://arxiv.org/html/2412.10876v2#S3 (Notation 3.5).
The original 161 certificates replay via `data/baseline_787/bounds.py`.
