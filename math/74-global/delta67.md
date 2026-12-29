# Removing the unit 16 at Moore grade 12

Use the [finite comparison and notation of the eta calculation](../74-theory/b14.md)
and the stable sphere, signed and finite-source hypotheses there.
Let $P$ be the mod-two Moore spectrum with bottom cell in degree
zero, $i$ its inclusion and $p$ its pinch. Use $S(n,s)$ for the Lin
sphere group and $M(n,s)$ for the minimal Moore group. Write
$L_J[a,b]$ for the stable Adams layers from $a$ through $b$,
inclusive, of $J=S,P$.

There exists a class
$$
                 m\in\pi_{195}L_P[12,16]
$$
whose grade-12 symbol has bit 16 set and whose right $\eta$
product is **zero** in $\pi_{196}L_P[12,15]$. In particular one
may remove the coefficient of $M(195,12)[16]$ in the eta
calculation while preserving the entire obstruction at $M(194,16)$,
including its bit 1024. After the correction on $M(195,13)[4]$ there,
the two symbols of the eta term have the form
$$
                  (8t,\ 2v),\qquad t,v\in\mathbb F_2,
$$
modulo the indicated connecting changes. Indeed the only possible
contribution of mask 17 at 15 came from the removed coefficient.
This argument leaves the separate correction to $Bx$ unchanged.

## Finite products

Use the ordinary multiplicative sphere Adams tower smashed with
the indicated finite spectra. In particular on maps into $P$
one may dualize the target to obtain a Moore source, since
$DP\simeq\Sigma^{-1}P$. The comparison from the smashed resolution
to the minimal Moore resolution uses its second page, as in
[the two-cell calculation](../16-prime2-eleven-cells/swap.md).
We use equalities upon passage to the
[image groups of §66](../66-hidden19/#retaining-three-layers).
In the minimal sphere-source tower the first differential vanishes,
so a denominator from just the preceding layer is the ordinary
connecting ambiguity in these groups.

For clarity, a product of relative inputs on $[a,b]$ and $[c,d]$
is available on
$$
                 [a+c,\ \min(b+c,a+d)] .
$$
This is the filtered smash pairing. The product vanishes modulo
filtration $\min(b+c,a+d)+1$ on either discarded tail and these
factorizations agree on their overlap. In the Adams tower built
from powers of the fibre of the unit into mod-two cohomology
they are the associativity and inclusion maps of the powers.
The same rule applies with composition of the external finite
spectra. Ordinary composition by an actual stable sphere map
commutes with this pairing. Where a filtration-one shift is used,
forgetting the first null gives ordinary composition on the common
interval. A choice of that null is immaterial when the preceding
layer is retained. The following construction takes place in the
smashed tower before using the image comparison.

## A short lift of $h_7$

There is a class $\alpha\in\pi_{127}L_P[1,5]$ with initial
symbol $i h_7$. To see this, use the
[staircase convention](../41-incoming37/stable.md#relation-with-the-staircase).
In stem 126, label 2260 on $h_6^2$ has level 9993, so in particular
one may take a representative through 7 starting in layer 2.
Its double vanishes through 5 in $L_S[1,5]$. At 3 the only unit
is the second image $d_2 h_7=h_0 h_6^2$, labels 2259 and 2317.
After removing this connecting lift, the symbol at 4 still
extends through 7. Of the two units at 4, label 2385 is a second
image and 2386 has nonzero third differential to 2503. Thus only
a second image is possible. Remove that connecting lift as well.
The sole unit at 5, label 2442, is the second image from 2384,
so one more connecting lift proves the vanishing through 5.

Use the Moore cofibration smashed with the sphere interval to lift
the class through 5. Its symbol in layer 1 cannot vanish. Otherwise
the class on $h_6^2$ would already have zero double over $[2,3]$,
where $h_0 h_6^2$ is nonzero. Here the initial symbol at 2 of
the pinch is fixed since the sphere first differential is zero.
There is just one possible nonzero symbol in layer 1, the bottom
inclusion of $h_7$. This construction uses no assertion about the
order of an element of the full stable stem 126.

## The finite endomorphism of the Moore spectrum

Set $A=\Delta^2 c_1\in S(67,11)$. It is unit 1. Indeed it generates
the kernel of $h_0$ there by the chart and the same kernel is unit 1
by the sphere columns. We construct a map
$$
                   E:\Sigma^{68}P\longrightarrow L_P[11,15].
$$
Dually use the four cells of $\Sigma^{67}(P\wedge P)$ in degrees
$67,68,68,69$. Put $A$ on the first cell and use zero inputs on
the two middle cells. The top cell may use the sphere unit
$S(69,11)[2]$. The only possible obstruction from these inputs
through 15 is $S(68,15)[1]$ on the top cell. Indeed every other
interval to the required stems is empty. Both intervals to this
last unit are direct, and its scalar from the optional top input
is one. Choose that coefficient to cancel the entry from $A$.
This gives the map on the full four-cell source.

The product $\eta E$ is zero on the union of the two Moore
subcomplexes through 14, with a common null. On the cone of the
smashed Hopf map the only possible additional obstructions from
$A$ on this union are in stems 68 and 69. All those intervals are
empty through 14. There is no input on either middle cell. Hence
on $[11,14]$ the product factors through the single top cell of
the four-cell source. Dually, up to sign,
$$
                       \eta E=i h p,\qquad
                       h\in\pi_{70}L_S[11,14].
$$
The groups at 11 and 13 in this stem vanish. The group at 12 has
one generator, the primary $\nu$ product of $A$. Consequently
through 13 the class $h$ agrees with $\epsilon\,\nu A$ for some
$\epsilon\in\mathbb F_2$. Here $A$ on the right denotes its
ordinary sphere lift through 15, obtained by restriction to the
first cell.

## The product and its pinch

Take $m=E\alpha$, with suspensions understood. It is defined
through $\min(15+1,11+5)=16$ starting at 12. Its pinch has symbol
$$
                         (p E i)h_7=A h_7
                         \quad\text{in } S(194,12).
$$
This formula follows on the initial layers since $\alpha$ starts
on the bottom unit. In the sphere chart the product is the basis
monomial at label 10628. It is outside the $h_0$ image. Indeed
the four $h_0$ columns from 10481 through 10484 are
$10625$, $10626+10627$, $10626$, $10627$. Thus that image has
rank three. In the Lin basis it is supported on the three units
4, 8 and 16, so it is exactly their span.

The retained top labels of $M(195,12)$ are $8,16,32$, reading
bits $1,2,4$ of the pinch, respectively. Since $m$ extends through
15, [the tests at 15](../74-theory/b14.md#removing-the-first-two-grades)
exclude units 1 and 8 of $M(195,12)$. In particular bit 1 of the
pinch vanishes. The preceding rank calculation forces its bit 2
to be one. This proves the assertion on the grade-12 symbol.

Finally, through 15 in the interval starting at 12,
$$
             \eta m=(\eta E)\alpha=i h(p\alpha)
                   =\epsilon\,i\nu(A\cdot p\alpha).
$$
The first substitution is valid since $\alpha$ starts at 1.
The second uses the fact that $p\alpha$ starts at 2, so agreement
of $h$ through 13 suffices. The sphere product $A\cdot p\alpha$
starts at 13 and is defined through 15.

On an arbitrary such sphere input the $\nu$ product is zero
through 14 and at 15 has both bits 1 and 4 zero. Indeed every
primary column to $S(196,14)$ vanishes. For either of these two
tests at 15 the intervals from all $S(193,13)$ and $S(193,14)$
inputs are empty or direct and the $Sq^4$ entries vanish.
Use the cone of $\nu$ with zero auxiliary inputs on the first
two grades. The remaining units $2,8,16,32,64$ at 15 are all
in the primary $h_0$ image from $S(196,14)$. Each is therefore
zero after bottom inclusion in the interval containing 14 and 15,
by the Moore cofibration. This proves the vanishing of $\eta m$.

To transfer both assertions together, take the class of $m$ in
$Q(11;12,15;16)$ as in [§66](../66-hidden19/#retaining-three-layers).
The minimal tower thus has a representative from 12 through 16 with
the same initial symbol. Its right $\eta$ product in $Q(12;13,15;16)$
is zero, since it is obtained by restricting the shifted image in
$Q(12;13,16;17)$ and the calculation above vanishes through 15
in the interval starting at 12. This is precisely vanishing in
$\pi_{196}L_P[12,15]$ for that representative. Subtracting its
restriction through 15 changes no connecting value at 16.

## Replay

Run the [driver](delta67.py) from the repository root.

    python3 -B math/74-global/delta67.py

It checks the staircase arrows, monomials and labels in the
bundled data. The [signed checks](delta67.hpp) use a low sphere
window for the endomorphism and a second window for the final
columns. The two exclusions on $M(195,12)$ use the
[separate Moore replay](../74-theory/b14.py).
