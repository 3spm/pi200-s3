# The degree-90 Moore shortcut is obstructed

**754 pairs remain.** This is a negative result for one shortcut to the
order-four detector. It does not decide the third differential on the
full complex-projective source.

Let (P_{90}=S^{90}cup_2e^{91}). The primary (Sq^{64}) column on
(U(90,10)) is ((0,6)) in (U(153,11)). The (	heta_5)
coextension used in the archived degree-170 construction has this
bottom operation. The operation out of the top would be (Sq^{63}),
which cannot contribute in its two-stage cone. Therefore a
filtration-10 map (P_{90}	o S^3) with bottom mask 2 would realize
the ordinary degree-153 mask 6 on composition. This alone would not
extend the bottom map over the complex-projective source.

The ordinary degree-90 mask 2 is a (d_2)-cycle. In the Moore complex
the filtration-10, total-degree-91 term has just two columns, with
bottom masks 1 and 2. The widened secondary calculation gives
[
d_2(x_1)=0,qquad d_2(x_2)=y,
]
where the compact target (y) has total degree 90 and filtration 12,
and label ((90,2,91)) (ordinary degree, ordinary mask, source cell).
The other three target coordinates are zero. Operation widths 24 and
28 independently force the same coefficient to one. In the earlier,
narrower stem and filtration bands the coefficient was free.

There is no top filtration-10 coordinate that can change this
differential. This rules out an actual map represented in filtration 10
with the specified bottom symbol. It does not rule out lower-filtration
constructions, other sources, or an order-four class by another route.

Replay from the pinned inputs checkout with the data scripts:

1. Run `python data/orderfour-153-Moore-hop-chains.py` for the primary
   (Sq^{64}) column.
2. Run `python data/orderfour-90-Moore-secondary-expanded.py 24` or
   repeat with width `28` (requires a C++17 compiler). The
   compact JSON records the coefficient one as `[null]`.
3. For the ordinary comparison run
   `python data/orderfour-90-ordinary-d2.py` followed by
   `python data/orderfour-90-ordinary-column.py`.

The Moore projection script
`projective-secondary-projection.py` is the same implementation used
by the published projective computations and is included for replay.
