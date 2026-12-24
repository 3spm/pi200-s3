# Both RP31 outcomes survive the nested finite screen

**754 candidate pairs remain.** The recorded relations allow two exact
assignments: one where the pure RP31 source passes the second differential,
and one where the target (192,16,24) detects every source having the
required sum of leading coordinates. These are assignments of *necessary
finite equations*, not realizations of either topological outcome.

The screen joins the [full RP31 and CP15 comparisons](README-projective-rp31-one-coefficient.md),
the nested complex restrictions through CP8, CP9, CP10 and CP12, the
[established stunted correction checks](README-projective-rp31-corrections.md),
and the primary restriction from RP31 to RP25 together with the
RP25/RP16 comparison. For that last stunted secondary system, only
the available equations through operation degree 20 are used; higher
weights are not inferred from the partial run. The joins respect the
actual computed primary maps rather than identifying normal-form
variables from different resolutions by name.

This gives 1,671 written affine relations. Adding the local CP12
second-square check gives affine rank 820 in the joint expanded
system. After those relations, the represented CP12 second squares
vanish identically; in particular they do not decide the last
coefficient. The included literal assignments are checked against
the initial relations and by computing the composed CP12 differential
in each case. No optimization solver is needed for replay.

Run `python3 -B data/replay-rp31-middle-screen.py`.
A further geometric or higher-weight constraint is needed to
distinguish the two outcomes.
