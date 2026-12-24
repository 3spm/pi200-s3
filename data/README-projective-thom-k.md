# A stable obstruction in the projective comparison

**754 candidate pairs remain.** This checks a geometric shortcut for
the [order-four projective test](README-projective-complexification.md);
it does not determine either projective Adams differential.

Let L be the tautological complex line over CP15. The unit sphere
bundle of L squared is RP31: send a real unit line represented by v
to the unit vector v tensor v in the squared complex line. The cofiber
of RP31 → CP15 is the Thom space T of L squared (with the usual
basepoints). Assume 2-local stable maps below.

## There is no stable bottom retraction

Take x = L − 1 and write U for the complex K-theory Thom class.
The zero section sends U to 1 − L⁻². The Thom formula gives

    ψ³(U) = U · (1 + L⁻² + L⁻⁴).

It also follows by applying the zero section over CP∞, where
multiplication by 1 − L⁻² is injective in the completed K-ring, then
restricting. Use [Adams's K-theory lectures](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/Adams-SHGH-latex2.pdf#page=315)
for the projective K-ring and the operation on a line. Naturality on
stable maps follows by even suspension and cancellation of the
extra Bott eigenvalue, a power of the 2-local unit 3.

A stable map T → S² of bottom degree d must pull the Bott class
back to U·g(x), with g(0)=d and ψ³(U·g)=3U·g. The unique rational
solution modulo x¹⁶ is

    g(x) = d · 2 log(1+x) / (1 − (1+x)⁻²).

The replay checks the eigenvalue identity and the denominators
over the rationals. The coefficient at x¹⁴ is 151d/72072.
Thus **8 divides d** for the full CP15 Thom space. This is a
necessary condition, not a proof that a degree-eight map exists.

## The first three cells already carry a nontrivial twist

On CP² the coefficient at x² is −d/6, so even the three-cell
Thom skeleton admits no stable bottom retraction of degree one.
Its four-skeleton splits as S² ∨ S⁴: Sq² of the Thom class is
zero because c₁(L²) is even. On the six-cell attachment the
S⁴ component is η, detected by Sq² of the degree-four class.
The S² component is an even multiple of ν, since Sq⁴ on the
bottom is zero; see [Milnor–Stasheff's Thom identity](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/milnor-stasheff2.pdf#page=140).
Changing the splitting can change that component by
η³ = 4ν (the classical realization of the relation in
[Isaksen's Stable Stems](https://arxiv.org/pdf/1407.8418#page=64)).
The absence of a degree-one retraction excludes the zero coset.
Thus a choice of splitting gives the stable attachment (2ν, η).
After the project suspension, the cells are in degrees 171,
173 and 175. An extension across that top cell must satisfy
the relation 2zν + wη = 0 for its bottom and middle restrictions
in that splitting.

The Thom cofiber therefore cannot be replaced by an untwisted
suspension just because their mod-two modules agree. The test
does not yet resolve an actual order-four summand in π₂₀₀(S³).

Replay: **python3 -B data/replay-projective-thom-k.py**.

Within the project's finite-source comparisons, the primary and
first hidden doubles of the degree-174 symbol produced by zν
vanish. The primary and first hidden η products of both possible
degree-173 leading symbols also vanish. Thus the new attaching
formula does not give an obstruction through filtration 14:
the unresolved test is higher in the tower.

The primary connecting map of the RP–CP cochain sequence has a
three-dimensional image in the CP filtration-13 target. In the
project's decimal basis it spans the coordinates (188,4,20),
(184,16,16), and the sum of (190,16,22), (190,32,22), and
(186,2,18), with labels (absolute degree, mask, cell index).
These are precisely the kernel of the prior primary pullback.
The shared detector (184,4,16) in that audit is **not** killed
by this connecting map.
