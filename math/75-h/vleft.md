# The second left product at grade 20

Use the ordinary three-sphere tower with $Y,X,Z$ in degrees
$199,200,201$. Use $Jx=\eta_3 Ex$ with the filtered comparison
of [§73](../73-doubles/) and the signed mixed hypotheses of
[§15](../15-prime2-comparison/). A mask in front of a vector
is a binary dot product.

Let $x$ start at $X_{20}[1]$ and be defined through 21.
Then $Jx$ through 22 admits a representative starting on $Z_{22}$
and satisfies
$$
                  \boxed{[10](Jx)_{22}=0.}
$$
The test is the sum of the bits 2 and 8, so it kills the three
connecting masks $10,4,16$. The same primary calculation gives
$$
                 [4]J y=[4]y,\qquad y\in Y_{25},
$$
where the left side is read on $X_{26}$. In particular it gives
$0,0,1$ on the three masks $1,2,12$.

## The two equations

Write $A$ for the primary ordinary arrows, $V$ for their signed
secondary entries, $F$ for the primary comparison for $J$ and
$G$ for its mixed secondary entries. In ordinary indexing an
arrow of $A$ or $V$ from degree $n$ to $m$ has operation degree
$m+1-n$. For $F$ or $G$ this degree is $m-1-n$.
Their grade increases are respectively $1,2,1,2$.

Take the mixed equations from $X_{20}[1]$ to units $4,16$
of degree 203 at grade 23. Retain the second Milnor coefficient
in operation degree three, dual to $\xi_2$. The
[primary calculation](vleft.py) gives these facts.

* On the source the only ordinary primary arrow through degree
  203 goes to degree 203 with operation degree four.
* Into the two outputs, the ordinary primary arrows from degrees
  at least 200 come respectively from $Z_{22}[2]$ and $Z_{22}[8]$,
  each with coefficient mask 2 in degree three. The second
  output also has an arrow of degree four from $X_{22}[2]$.
* Both the scalar and operation-degree-one columns of $F$ on
  $X_{20}[1]$ vanish. The scalar columns from every $X_{21}$
  have both bits 2 and 8 zero on $Z_{22}$.

In particular only the two asserted entries of $G$ contribute
on summing the two equations. No term with two ordinary primaries
and one primary comparison can contribute a secondary correction.
Such a path would require total operation degree four. If it
starts with an ordinary primary, that arrow already uses four
and the other ordinary arrow uses at least one. If it starts
with the comparison, the comparison uses at least two and the
last arrow at least three. Thus neither the signed correction
nor a carry from primary composites enters here.

For the terms with an ordinary secondary entry before $F$,
only degrees 199 through 202 can intervene. In the signed
coordinates of the [ordinary test](vleft.hpp) **all** these
entries from $X_{20}[1]$ vanish. For a secondary entry after
$F$, only intermediate degrees 203 and 204 need consideration.
At 203 the product is a multiple of $Sq^1 Sq^2=Sq^3$, whose
second Milnor coefficient is zero. At 204 the secondary entries
are scalars from the second differential. The columns of the
three units at grade 21 are $20,0,20$, each giving equal bits
on the two tested outputs. They cancel independently of the
operation-degree-three entries of $F$.

This proves the claimed equality for the mixed secondary entry.
For the interpretation on a lift, there is no intermediate
primary path in either order to the two tested scalar outputs.
The leading scalar comparison is zero, and a change on the next
input layer contributes neither bit by the third primary fact.
Thus the [two-layer reading of the signed comparison](../74-global/bridge.md#five-signed-equations)
applies to every choice of $x$.

## The two inputs at grade 21

For a lift through 22 starting on either $X_{21}[1]$ or
$X_{21}[32]$, the product $Jx$ has zero symbol at 22 and
$$
                       \boxed{[4](Jx)_{23}=0.}
$$
Indeed the primary comparison is zero on both units. Every
$X_{22}$ has primary comparison missing $Z_{23}[4]$, so a change
of lift does not affect the assertion.

Write $T,W$ for degrees 198 and 202. Use three mixed equations
ending on $W_{24}[16]$, taking the coefficient dual to
$\xi_1^d$ in each of the indicated degrees $d$. Since $d$ is a
power of two, any product of two operations of positive degree
has zero coefficient here. Write $g_1,g_{32}$ for the hidden
scalars to $Z_{23}[4]$ on the two inputs and $h$ for the mixed
secondary scalar from $Z_{22}[16]$ to $W_{24}[16]$.
The terms involving $G$ are given in the last column.

| Input | $d$ | Terms |
|---|---:|---|
| $X_{21}[1]$ | 2 | $g_1$ |
| $X_{21}[32]$ | 2 | $g_{32}+h$ |
| $T_{21}[1]$ | 4 | $h$ |

To check these terms, the only ordinary primary predecessors of
the output in degree at least 198 are $X_{23}[4]$ and $Z_{23}[4]$.
The latter has operation $Sq^2$. The primary arrows from the
inputs to $Z_{22}$ in the indicated coefficients are respectively
$0,16,16$.

There is no contribution from $V$ before the primary comparison.
The scalar second columns on the three inputs vanish, and the
primary comparison has zero scalar to $W_{24}[16]$ on all $Z_{23}$.
After the primary comparison the scalar second columns from degree
203 at grade 22 are $64,64,64,0,0$. The only remaining term comes
from $JT_{21}[1]=Y_{22}[16]$. The [signed check](vleft.hpp) gives
zero on its secondary $Sq^4$ coefficient to $W_{24}[16]$.

For completeness, no three-step primary path reaches this test.
The [driver](vleft.py) verifies the following intermediate cells.

* For two ordinary arrows first, the only possible intermediates
  just before the comparison are $X_{23}[16]$ and $Z_{23}[32]$.
  Both comparison entries to the tested output vanish.
* For the comparison in the middle, the ordinary first step can
  reach only $Y_{22}[16],X_{22}[8],Z_{22}[16]$ in degrees at most
  201. From these no comparison reaches either primary predecessor
  of the output.
* For the comparison first, the two primary predecessors of the
  output have only $Y_{22}[1]$ as earlier predecessor of degree
  at least 199. None of the three comparison columns reaches it.

Thus the three sums in the table vanish. The hidden scalars have
the claimed value, with no intermediate primary path to either
scalar test, giving the assertion for every lift.

## What changes for a five-sphere source at 22

Use the [finite EHP intervals](hopf.md#two-relative-observations).
There is a class $c$ on $C[22,27]$ in degree 201 whose fibre
boundary on $A[22,27]$ admits a representative starting at
$Y_{25}[12+\epsilon]$, for some bit $\epsilon$. In particular
the test $[4]J$ there is **one**. No change by the obstruction
of a class starting at $X_{21}$ and lifting through 24 can
alter this bit. The construction only gives a lift through 27.

First the same two degree-three equations used at $X_{20}[1]$
give the opposite result on $X_{20}[2]$. Its scalar comparison
is zero and
$$
                    [10](Jx)_{22}=1
              \qquad (x_{20}=X_{20}[2]).
$$
Here are the changes to those equations.

* The first ordinary primary can now have degree three, to
  $W_{21}[4]$, with coefficient $Sq^3$. Its product with a mixed
  scalar does not contribute to the coefficient dual to $\xi_2$.
  All ordinary first arrows otherwise have degree at least four.
  The only possible three-step correction would require two
  ordinary primaries of degrees three and one followed by a scalar
  comparison from $W_{22}$. All those scalar entries to the tested
  units vanish.
* Before the comparison, the ordinary secondary columns into
  degrees 199 and 200 vanish. In degree 201 a $Sq^2$ entry would
  be followed by $Sq^1$, contributing zero to the test. In degree
  202 the last comparison again vanishes.
* After the comparison the new contribution comes from its
  operation-degree-one column. This is $Sq^1$ on $W_{21}[4]$
  alone. The secondary $Sq^2$ entries from this unit to the two
  outputs are 1 and 0. The product $Sq^2 Sq^1$ has coefficient
  one on $\xi_2$.

The higher degree cases of the first calculation are unchanged.
As before the scalar test has no intermediate primary path.

In the [signed ordinary diagram](vleft.hpp) prescribe together
$$
           X_{20}[2],\quad X_{21}[2],\quad X_{21}[32],
                 \quad X_{22}[2].
$$
In the upward closure the inputs are incomparable and so are
the reached outputs in degree 199 through 25. All intervals
across are direct or empty. The obstruction through 24 is zero
and at 25 it is 12 modulo 1. This gives a class $x$ through 24.
For arbitrary degree-200 inputs from 21 through 24 the rows to
$Y_{24}[8]$ and $Y_{25}[4]$ agree, with the same direct projection
conditions. Therefore if a correction starting at 21 lifts through
24 its obstruction misses $Y_{25}[4]$.

Now take $z$ of the [Moore construction](v22.md) through 28.
The symbol of $Jx$ at 22 has bit 1 zero by the second test
since it extends through 25. By its computed parity it differs
from $Z_{22}[2]$ by a combination of $10,4,16$. Change $z$ by
the [connecting representatives](../60-incoming32/) for these
masks, obtaining agreement with $Jx$ through 22.

Use the [interval argument](hopf.md#two-relative-observations)
with the specified null of $H Jx$ through 21. It gives $c$ as
claimed, with boundary represented by the connecting class of
$x$. In passing to the accelerated intervals retain $x$ through
23 and $z$ through 27 as images of lifts through the next layer,
and take any such lifts. Changing the last layer of $x$ changes
its obstruction at 25 only by a first boundary. The low agreement
is on the retained images. On $B[23,25]$ the difference $z-Jx$
has obstruction with bit 4 at $X_{26}$ by the primary calculation
on $Y_{25}$. The only input from 23 onwards contributing to this
bit is $Z_{23}[4]$, with coefficient one. Equivalently this is
the third column, with zero second image on the tested bit.
Thus the possible initial $H Z_{23}$ term at 22 does involve
bit 4 for this representative. The example does not determine
whether this five-sphere class can continue through 33.

## Replay

Run the following from the repository root.

    python3 -B math/75-h/vleft.py

The [driver](vleft.py) uses the same primary $J$ equations and
high strip as [the test at 23](v23.md#replay), without gauge
conditions on $F$. For the signed secondary entries it uses
[§44](../44-doubling/) in the original basis on stems 183 to
209 and grades 18 to 28 with widths $17,16,14,12,10$.
