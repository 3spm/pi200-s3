# Common kernel of eleven primary product tests

Use the [paired obstruction ranks](flags.md). In their output space
$V=\mathbb F_2^{11}$ define a subspace $W_0$ using the following
ordinary primary operations, projecting each result by the appropriate
test from that table. Each column lives in its own output layer.
The two tests at $Y_{21}$ are always applied together.

* Use all right products with stable second-page classes in stems
  0 through 20 and positive filtration, allowing every input symbol.
* Use all left products $J$ with $\eta_3$.
* Use all primary $R$ columns, except that for the outputs
  $Y_{21},X_{30}$ restrict the input symbols to the planes
  $\langle18,8\rangle\subset X_{21}$ and
  $\langle4,16\rangle\subset Z_{30}$ respectively.

The restrictions contain all possible raw final cycles, by the
[Moore comparison](../55-joint21/power.md) and the
[two lifts](../44-doubling/through28.md#the-two-lifts-from-30).
Here $W_0$ is an algebraic test space. A primary column need not
give any element of $Q$. In particular the definition allows right
factors that fail to survive.

## Rank and quotient

The image of the right products has rank four. Here are **all**
nonzero tests, listing each input as (absolute stem, filtration, mask).
In every listed bidegree the right factor has dimension one.

| Test | Inputs |
|---|---|
| $X_{18}[8]$ | $(185,17,1),(186,16,1),(193,17,1)$ |
| $Y_{28}[6]$ | $(179,24,2),(179,24,4)$ |
| $Y_{29}[4]$ | $(198,28,1)$ |
| $X_{32}[5]$ | $(180,28,2),(183,28,1)$ |

The additional test $Y_{30}[1]$ takes value one on
$RX_{30}[3]$. The remaining six vanish on all the operations
above. Consequently $\dim W_0=5$ and the quotient map
$V\to V/W_0$ reads precisely
$$
 X_{21}[2],\quad X_{30}[1],\quad X_{34}[2],\quad
 Y_{21}[2],\quad Y_{21}[8],\quad Y_{32}[2].
$$
This conclusion is specific to the operations used in the definition.
In particular it places no annihilation requirement on products
with a Moore input.

Write $P_*,Q_*$ for the projections of $P,Q$ and $p_*,q_*$ for
their dimensions. The [state description](../74-global/) gives
$$
 \begin{aligned}
 p_*&=i_{21}+(i_{30}-1)+i_{34}+r-1+A_{32},\\
 q_*&=3-S_{21}-S_{30}-S_{34}+r-1+A_{32}.
 \end{aligned}
$$
By the [rank calculation](../74-global/rank-one.md), $r=1$ so
$q_*\le4$ and
$$
 2\le q_*+h=3+A_{32}+S_{32}-S_{21}\le5 .
$$
In particular $a+b=25$ requires $q_*=4$. In the other direction
$q_*=0$ implies $h\ge2$. These are simultaneous conditional
tests. The primary calculations alone do not evaluate the ranks
of connecting maps.

Here are the projected counts using $r=1$ and
[the late incoming bound](../74-theory/a29.md) on the
[refinements](../74-global/late_signatures.csv). A pair occurs in a
column when some refinement meets the indicated condition.

| $k$ | $q_*=k$ | $q_*\le k$ | $q_*\ge k$ |
|---:|---:|---:|---:|
| 0 | 11 | 11 | 40 |
| 1 | 17 | 19 | 38 |
| 2 | 23 | 27 | 36 |
| 3 | 27 | 35 | 32 |
| 4 | 21 | 40 | 21 |

## Verification

Run from the repository root with assertions enabled.

    python3 -B math/74-rank/primary.py
    python3 -B math/74-rank/hopf.py

The [right calculation](primary.py) performs 3,437 coordinate tests
by chain lifts as in [§60](../60-products15/verify.py).
To pair a fixed initial generator with every stable right factor,
lift its coefficient along a minimal free Steenrod resolution of
the ground field. Recursively extend along the primary differential.
At each degree the right hand side must lie in the image of that
free differential. Its new scalar coordinates give the values on
a basis of right factors. The checker rebuilds the free resolution
through internal degree 30 and verifies the dimensions against the
Lin resolution. Every input has absolute stem at least 179,
so the right resolution is in the stable range here.

Along a path from an input to an output the absolute stem never
decreases. Each operation has degree one plus the change in stem.
Hence a strip of operation degrees through 21 contains all needed
paths. The calculation joins the primary columns from [§71](../71-unit2/)
and [§62](../62-lambda/) and compares all the retained entries of
degree at most 12 against the [compact resolution](../60-targets15/upper.py),
including the input and output indexing.

The [Hopf calculation](hopf.py) tests the six missing coordinates on
the $R$ equations of [§60](../60-targets15/upper.py) and the $J$
equations of [§73](../73-doubles/left.cc). The latter program uses
the same equations in operation degrees through 12, changing only
the final list of scalar projections.
