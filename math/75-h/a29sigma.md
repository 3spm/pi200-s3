# Two filtration-14 directions that contribute nothing at 29

Use the hypotheses and notation of the
[source test at 29](a29source.md), with $U(n,s)$ for an
ordinary group in the original basis and $M(n,s)$ for the
stable Moore target. In this calculation $\sigma$ is the stable
Hopf element acting on the right. There are lifts of
$X_{14}[8]$ and $X_{14}[32]$ through **18** whose images under
$B$ vanish absolutely through **15**.

## A criterion for subtracting short lifts

For any initial segment of a degree-200 class through 18, take
its Moore image through 15 using an ordinary representative through
16 with a lift through 17. Work modulo absolute agreement through
15 with a Moore class starting at 15 whose initial symbol has
zero pinch. Those images form a subgroup. A sum of representatives
with these properties still has the properties, and all changes
by earlier connecting classes are allowed.

If an input through 28 with obstruction $Y_{29}[4]$ had zero
image in this quotient, we could apply the
[sufficient condition](a29source.md#sufficient-condition-on-the-moore-image).
In detail, compare its Moore representative through 26 to the
indicated class on the single layer 15. The restriction through 14
is zero absolutely, so choose a lift of the representative to
the tail from 15. The difference of its initial symbol and the
indicated one is incoming from layers before 15. Subtract the
corresponding connecting class on the whole tail, preserving the
lift through 26. The new initial symbol has zero pinch, as required.

All ordinary classes from 15 defined through 18 have zero image
in this quotient by [the intersection at 15](a29source.md#applying-the-condition-at-15).
That calculation through 15 only uses the third kernel, the primary
comparison and the mixed third obstruction, so it only needs the
ordinary lift through 18. Consequently one may subtract the two
short lifts below to clear their leading bits. There is no
assumption that either short lift extends through 28.

## Producing the two inputs

Use the [mixed fibre calculation](mixed_scalar.md) for the
[Moore comparison](../74-theory/b14.md). Its degree shift is four
in place of five. Thus in the fibre indexing the stable cells
$M(n,s)$ occur in degree $n+3$ at layer $s+3$. All the diagonal
and triangular comparison arguments apply with the Moore
resolution in the stable block.

For either initial unit 1 or 2 at $U(186,12)$ use zero stable
input. Consider also the ordinary correction $U(186,13)[4]$.
The [joint test](a29sigma.hpp) on both blocks through 15 gives
incomparable inputs and incomparable reached obstruction cells,
with direct or empty intervals across. Only $U(185,15)[16]$
can have a nonzero entry, and the correction has entry one
there. This gives a lift through 15 for either input in the
fibre. In particular the ordinary projection $u$ lifts through
15, and $Bu$ vanishes absolutely through 12. Equivalently the
mixed third obstruction vanishes, since the ordinary correction
has zero primary Moore image.

## The ordinary and Moore products

Start with $u$ in $Q(11;12,14;15)$ in the
[positive-gap convention](../66-hidden19/#retaining-three-layers).
Two right products by $\sigma$ give a representative through 16
lifting through 17, starting at 14. The
[primary columns](a29sigma.py) from 186 at 12 to 193 at 13
are $1,2,0,0$, and the next columns to 200 at 14 are $8,32$.
Thus the two symbols are as claimed.

The obstruction of $u$ at 16 has a connecting lift on the tail.
Apply the two right products to it. At 17 the first product is
in $U(192,17)$ and the primary $\sigma$ column on that whole
group is zero. Thus the product lifts through 18. For the upper
endpoint, at each step the obstruction of the product is the
product of the connecting class by naturality. The leading term
one layer later reads the primary $Sq^8$ column. The choice in
the preceding layer can only add a first differential, zero on
the minimal sphere-source tower. In particular this extension
keeps the product through 16.

On applying $B$ first, the input is retained through 13 with
a lift through 14. Its absolute vanishing through 12 allows
a representative from $M(182,13)$. The primary $\sigma$ columns
are $16,0,0,0$ into $M(189,14)$ and all zero from there to
$M(196,15)$. Therefore the composite is zero through 15.
The comparison commutes with the two products on the retained
images by naturality in the suspended source. This proves
the two asserted vanishings at the same cutoffs.

## Replay

    python3 -B math/75-h/a29sigma.py

The [driver](mixed_low.py) uses the ordinary primary strip and
second columns of [§69](../69-incoming/), the Moore resolution
and the [primary comparison](../../data/resolutions/cmp44w14.txt).
The signed fibre window is 174 through 193 and layers 9 through
20, with widths 13, 12, 10, 8, 6. The primary product check uses
the same files in the larger stem interval 174 through 201.
