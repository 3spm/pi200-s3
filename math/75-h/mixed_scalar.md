# The scalar one step after the primary comparison

Use the assumptions and conventions of the
[stabilized Hopf comparison](../74-theory/j34.md) and the
[finite stable replacement](../23-prime2-compression/compression.md#stable-layers).
Write $U_s$ for a three-sphere stage and $L_s$ for the stable
sphere stage suspended by five, so the cell in degree $n$ in
the latter is $S(n-5,s)$. In the accelerated towers the map
$F=\sigma H$ has shift $-1$. Define
$$
        K_j=\operatorname{fib}(U_j\longrightarrow U_{j-2}
                                   \xrightarrow{F}L_{j-3}).
$$
Use a fixed sufficiently large number of suspensions for the
stable target and the corresponding loop shifts. The two extra
cutoffs separate the comparison from the first arrows.

## The diagonal primary matrix

The layer at $s$ splits as $U(s)\oplus\Omega L(s-3)$, and the
two-layer interval splits the same way, because the map to
the stable tower factors through the stage two steps earlier.
For any interval $[a,b]$ the fibre in the definition is that
of $U[a,b]\to L[a-3,b-3]$, by commuting homotopy fibres.
Thus the minimal primary matrix is the direct sum of the two
matrices, in which $S(k,t)$ occupies degree $k+4$ and layer $t+3$.
The second scalar matrix on page two has diagonal entries the
ordinary second differentials and off-diagonal entries
$$
  U(n,s)\longrightarrow S(n-5,s-1),\qquad x\longmapsto F_0 x .
$$
Indeed on three layers the only map across the two blocks is
from the initial layer to the terminal stable layer before
looping. Reading its obstruction gives the induced primary map,
with the same first boundaries on the two pure blocks. There is
no entry in the reverse direction.

One may keep the stable summands as a filtered subobject
throughout the signed calculation. Here are details for that
point. Work on the finite strip enlarged on both sides of the
tested degrees and grades as in the finite stable replacement.
Use the same graded cutoffs on the three filtered objects
$\Omega L,K,U$, with the indicated shifts for the first. The
attaching-map factorization into the decreasing truncations is
natural, and the layers are split on this diagram. Consequently
the fibre comparison survives the replacement, as can also be
checked by induction on the number of layers. For the primary
basis changes use the pure matrices on the two blocks. The
[scalar pair cancellations](../23-prime2-compression/compression.md#stable-layers)
between consecutive layers are pure as well. Projecting away
the starting summand within the stable block makes the same
projection there and on $K$, leaving the quotient fixed.
For a pair in the quotient use the split layer in $K$ and in
the quotient with the same projection, leaving the stable
block fixed. Taking the successive fibres recovers the same
split remaining layers by the scalar isomorphisms. Equivalently,
all interval comparisons can be made in the category of filtered
objects with a marked subobject, with the split pairs in either
pure block. The resulting maps induce the page-two identifications.

Use the [signed sparse calculation](../42-two-obstructions/)
in this triangular order. Reorderings by interchanging adjacent
incomparable cells need only be used on the underlying diagram.
No reverse stable-to-ordinary entry is required. In the original
order those comparisons factor through the zero map from the
subobject to the quotient. The homotopies splitting any omitted
reverse entries can be taken to be the given zero comparisons
throughout. For gauge changes allow only diagonal and
ordinary-to-stable components. The coboundary of a change in
the mixed block remains mixed, since the primary matrix is
diagonal. Diagonal changes preserve the indicated subobject too.
Thus the signed equations and the gauge normalizations apply
with the reverse entries and their changes omitted.

## The scalar test

Suppose $x$ in degree $n$ starts in layer $s$ and lifts through
$s+3$, with initial symbol $x_0$ satisfying $F_0x_0=0$. Then
$(x_0,0)$ has zero second differential in $K$. Project its
third obstruction to the stable summand and take the value in
$$
 \frac{S(n-5,s)}
 {F_0 U(n,s+1)+d_2 S(n-4,s-2)}.                                \tag{1}
$$
This is the next symbol of $Fx$ after removal of its initial
first boundary, in the same quotient.

In fact work first with an accelerated representative on
$[s,s+3]$. Its image through $s-1$ is a first boundary. Null it
after adjoining $s-2$, using the class on that layer which
realizes the boundary. This gives a lift on $K[s,s+2]$ with
symbol $(x_0,0)$, since the null did not use $s-3$. Its
obstruction in the next layer is exactly the obstruction to
continuing that null of $Fx$, as the ordinary representative
already extends. On passing to page two this gives the asserted
symbol. The ambiguity in the third obstruction is a second image
from $s+1$, whose stable projection lies in the denominator of
(1). This also accounts for any change of the null or ordinary
correction. The same argument with the
[positive-gap images](../66-hidden19/#retaining-three-layers)
retains the input through $s+2$ and the output through $s+1$.
Connecting changes from $s-2$ are invisible on adjoining that
layer. In particular a bound on (1) gives an absolute bound after
the indicated ordinary and stable changes. It gives no vanishing
of an earlier stable coordinate without those changes.

To evaluate the scalar using a sum of initial units, use the
[third differential rule](../23-prime2-compression/compression.md#spherical-evaluation),
including any carries on the last $Sq^1$. When every individual
mixed second column vanishes, no mixed carry is possible, as the
last primary matrix is diagonal. In this case only the unshifted
gap-three scalar entries into the stable summand need be added.
