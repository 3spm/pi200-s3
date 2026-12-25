# Two independent page-three lifts on the larger complex-projective source

**754 candidate pairs remain.** Both lifts have the same apex target,
and neither is an actual order-four class yet.

Let (X=Sigma^{105}(mathbb CP^{47}/mathbb CP^{19})). Collapsing
its four lowest cells gives
(Q=Sigma^{105}(mathbb CP^{47}/mathbb CP^{23})).
The known full (d_2)-cycle on (Q) pulls back along this actual
quotient to compact mask 256 on (X).
The calculation checks the primary map on scalar cycles and boundaries
and verifies that the apex mask remains 2.

Impose (d_2(256)=0) as an independent equation on the width-16
secondary presentation for (X). It gives one nontrivial linear
relation. The new uniform kernel has basis masks **2, 256, 1024**.
The first two both have apex mask 2; the last has zero apex.
The first is the compact degree-171 bottom coordinate, and the
second is the pulled-back degree-153 candidate. There is no
degree-200 filtration-9 source on (X), so neither lift is an
incoming second boundary. In particular they are independent on
page three. The two lift classes may still have higher
differentials.

Replay the degree-145 secondary script with `PI200_STENCIL=2`
and arguments `16 199`, then run
`orderfour-cp145-quotient-anchor.py 2 40 16` from the pinned
inputs checkout. It uses the previously published full CP24
page-three result as its only new secondary anchor.
