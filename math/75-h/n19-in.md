## A degree-190 lift from 19 and its nu product

Use the [same notation and late removals](n21.md).
There is a lift $n$ on $N_{19}[1]$ through 33, whose product
with $\nu$ has a representative from 24 reading
$$
                 B_{24}[3],\qquad B_{25}[4],\qquad
                 b_{27,8}=\alpha .
$$
Here $\alpha=M_0(Z_{23}[4],X_{30}[1])$ in the common placement.
To identify it, take the lift of $Z_{22}[2]$ through 29 from
[§70](../70-grade21/). In this placement $X_{26}[4]$ reads
$Z_{22}[2]+Z_{23}[4]$ and $X_{26}[8]$ reads $Z_{23}[16]$.
Only the two latter corrections can reach $X_{30}[1]$ with
nonzero scalar. They are forced to be 1 and 0, so this is the
same test on the lifted class as in §70.

The product extends to 34 with both eta and sigma products zero
after adjoining layer 20. The [checks](n19-in.hpp) include
the initial scalar comparisons and the nu cone in the same diagram.

### Scalar lift through 33

The following are the only possible nonzero rows through 26
together with three later tests. All entries are direct or empty.
Letters denote scalar readings in this projection.

| Test | $N_{19}[1]$ | $N_{21}[2]$ | $N_{22}[1]$ | $N_{23}[1]$ | $N_{24}[2]$ |
|---|---|---|---|---|---|
| $M_{25}[4],M_{26}[2],M_{26}[4]$ separately | $a$ | 0 | 1 | 0 | 0 |
| $M_{26}[1]$ | $b$ | 0 | 1 | 1 | 0 |
| $M_{26}[16]$ | $f$ | 0 | 1 | 0 | 1 |
| $M_{27}[2],M_{28}[1]$ separately | 0 | 0 | 0 | 0 | 0 |
| $M_{29}[2]$ | $q$ | 1 | 0 | 0 | 0 |

The vector $(1,q,a,a+b,a+f)$ clears the table. For the remaining
rows work successively with the connecting class of the current
lift on the full tail.

* At 27 the $L_{30}[1]$ test forces the other unit $M_{27}[1]$
  to vanish.
* At 28 the tests $L_{30}[4],L_{30}[8],L_{31}[2]$ read masks
  $4,8,7$. With the tested bit 1 zero, only 16 can remain.
  Clear it by $N_{26}[4]$, which does not reach $M_{29}[2]$.
* At 29 the tests $L_{32}[2],L_{32}[16]$ exclude 1 and 8.
  Clear bit 4 by $N_{27}[1]$, preserving bit 2 zero. Now
  $L_{32}[8]$ reads $m_{30,4}+m_{30,8}$ and $L_{33}[8]$ reads
  $m_{29,16}+\mu(m_{30,4}+m_{30,8})$ for a common $\mu$.
  Thus bit 16 vanishes too.

The [degree-190 argument from 30 through 33](n21.md)
applies verbatim to this lift, since its tests allow arbitrary
later corrections. All additional changes start at 25 or later.

### The first product symbols

Project on the cone of $\nu$, with cell dimensions 190 and 194.
Include the five inputs of the scalar table, the top input
$A_{20}[8]$, all top tests through 25 except $B_{23}[1]$ and
$B_{25}[8]$, and the single reading $B_{27}[8]$. The inputs
and reached outputs form separate antichains. The only intervals
of height two are from $N_{19}[1]$ to the three outputs
$B_{23}[2],B_{24}[1],B_{25}[4]$. They share the unique middle
unit in degree 191 at layer 20, mask 32. The two arrows are
$Sq^2$ followed by $Sq^3$, with no other Milnor terms.
The [nu correction](hopf_pair.md) adds one on all three
intervals. The raw readings $0,1,1$ therefore become $1,0,0$.
No choice on the middle unit is possible since the cone has
zero cohomology in degree 191. The nonzero rows of the projection
after correction are

| Test | $N_{19}[1]$ | $N_{21}[2]$ | $N_{22}[1]$ | $A_{20}[8]$ |
|---|---|---|---|---|
| $B_{22}[1]$ | 1 | 0 | 0 | 1 |
| $B_{23}[2]$ | 1 | 0 | 0 | 1 |
| $B_{24}[1]$ | 0 | 0 | 0 | 1 |
| $B_{24}[2]$ | $1+q$ | 1 | 0 | 0 |
| $B_{24}[4]$ | $a$ | 0 | 1 | 0 |
| $B_{25}[4]$ | 0 | 0 | 0 | 1 |
| $B_{27}[8]$ | $\alpha$ | 0 | 0 | 0 |

The columns of $N_{23}[1],N_{24}[2]$ vanish on these tests.
Use the scalar lift's chosen coordinates and coefficient one
on $A_{20}[8]$. The omitted output at $B_{23}[1]$ can be
cleared by $A_{20}[1]$ and the one at $B_{25}[8]$ by $A_{23}[1]$,
using the [short lifts](n21.md). Neither omitted output
precedes a tested output. As in that calculation the earlier
$A$ and $B$ changes cannot affect $B_{27}[8]$. No later $N$
change reaches that test either. This yields exactly the
displayed product symbols.

Extend $\nu$ over $K_0$ with cells of dimensions $193,195,201$
as in the [previous construction](n21.md). Composition with
$n$ extends through 34 by zero layer action. It also lifts off
19 since the pullback of the initial degree-190 layer is zero.
Thus its bottom has both product nulls on $[20,34]$. Lifting
that bottom further off 23 gives the representative just
computed. The two nulls are asserted after adjoining 20.

### Simultaneous constraints after the change

Let the bottom be a class with the above $B_{24}[3],B_{25}[4]$
symbols. Allow every later correction and leave $b_{27,8}$ free,
so that one can also add a class supported from 26.
The tests $C_{28}[32], C_{28}[64], C_{29}[2]$ give
$b_{26,16}=b_{26,4}=b_{26,1}=1$. Use
$$
 F=(B_{24}[3],B_{25}[4],B_{26}[21])
$$
and let $w$ denote the sum of the columns of these six units
at $C_{30}[2]$. At $C_{30}[4],C_{30}[16]$ their sums are
$0,\alpha$ respectively. The three tests thus force
$$
 b_{27,1}=w,\qquad b_{28,1}=b_{27,8},\qquad
 b_{27,16}=\alpha+b_{26,8}.
$$
In particular one may clear $b_{26,8}$ by the boundary from
$A_{24}[4]$, preserving the class on adjoining 24.

### A separate short change

There is also a lift from $N_{21}[2]$ through 28 with obstruction
exactly $M_{29}[2]$. Indeed the same direct projection on
$N_{21}[2],N_{26}[4],N_{27}[1]$ as for the
[other unit at 21](n21.md) gives a zero sum on
$M_{28}[16],M_{29}[4],M_{29}[16]$ and a one at $M_{29}[2]$
from the initial unit. The changes clear the first three rows
and preserve that one. The bit $M_{29}[8]$ again vanishes by
$L_{32}[16]$. Adding this short lift changes the nu reading on
$B_{24}[2]$ by one, leaving the other displayed readings fixed.
It also changes the obstruction at 29 and therefore requires a
further argument to use beyond 28.

Run `python3 -B math/75-h/sigcross.py` from the repository root.
