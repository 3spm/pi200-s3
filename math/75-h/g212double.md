# A double removes all but one direction at 26 in stem 213

Retain the hypotheses and notation of the
[bar-kappa test](g212.md). Write $L$ for stem 211 and $P'$ for
stem 214, both stable. Let $d$ be the map to $K_{33}$ given by
connecting from $[26,32]$. The functional $\ell=[1]+[32]$
satisfies
$$
  \ell d(x)=0\quad\text{if }[1]x_{26}=0.
$$
Thus if the obstruction of $z\bar\kappa$ is nonzero and its source
can be moved to 26, the source must have bit 1 there. In fact
the condition on that single bit also suffices to kill all
obstructions tested by $\ell$ for arbitrary sources from 26.
This last assertion refers to the vanishing of the bit, not
to the existence of a source with the bit nonzero.

## A representative on 64

Construct a class $u$ on $[25,30]$ with initial $W_{25}[16]$.
Use its upward closure, enlarged by those of
$$
 W_{26}[16],\quad W_{27}[4,32],\quad W_{28}[8,32,64],
$$
where commas list separate units. The only possible scalar
outputs through 30 are
$$
 K_{28}[32],\quad K_{29}[8,16,32,64],\quad K_{30}[8,16,32].
$$
The projections to bits 8 and 32 at 29 and 8 at 30 are direct
from the initial input with value zero. No other indicated
unit reaches those outputs. The rest can be removed successively
by the indicated second columns, in the same upward closure.
Indeed at 28 the column is 32, at 29 the two columns are 16 and
64, and at 30 they are 16, 32 and 32. At each step one adds
a lift of the correcting unit up to the preceding layer. This
uses the [partial lift argument](../60-incoming32/#direct-columns-and-partial-lifts)
and never reads a high interval as a raw scalar.

Write $y$ for the obstruction of $u$ on $[31,35]$.
We may take bit 1 at 31 to be zero. To change it, add the
lift from $W_{28}[32+64]$ through 30. The two second columns
cancel and the direct bit 1 at 31 is one with the auxiliary
inputs zero. Also $K_{32}[2]$ is outside the chosen upward
closure. Use representatives of $y$ supported in the closure,
so this bit is zero.

The raw class $y$ extends to 35, even if $u$ does not extend to 31.
Two common direct equations for it at $L_{34}[4]$ and $L_{35}[2]$
are
$$
 y_{31,1}+y_{31,8}+y_{32,2}=0,\qquad
 y_{31,4}+y_{31,8}+y_{32,1}=0 .
$$
Here the subscripts specify a grade and a bit. For these tests
the relevant coordinates of $K_{32}$ are incomparable with the
earlier inputs. Thus
$$
 y_{31,8}=0,\qquad y_{32,1}=y_{31,4}=t .
$$

Compute $2y$ on $[29,33]$, using the image of $y$ from 31.
In the Moore extension test the bottom coordinates at 31 and
32 give $tK_{32}[16]$ through 32 and the terminal test $\ell$
gives $t$. Use the two auxiliary inputs $W_{29}[8],W_{30}[1]$,
each with coefficient $t$. The full direct projection needed here is

| input | symbol through 32 | test at 33 |
|---|---|---|
| $K_{31}[1]$ | $K_{32}[8]$ | 0 |
| $K_{31}[4]$ | $K_{32}[16]$ | 0 |
| $K_{32}[1]$ | 0 | 1 |
| $W_{29}[8]$ | $K_{32}[8]$ | 1 |
| $W_{30}[1]$ | $K_{32}[8+16]$ | 0 |

Use $Sq^1$ on the three bottom rows and the scalar on the
two auxiliary rows. All other bottom inputs through 32 have zero
entries, and the contributing inputs and reached outputs form
two antichains. Hence through 32 the obstruction cancels, and
at 33 the two values $t$ cancel as well. Equivalently the image
of $2y$ on this interval is supported at 33 with test zero.
The auxiliary changes are supported from 29. They do not
change any initial coordinate through 28.

Now $2u$ has zero initial symbol at 25 and has symbol
$W_{26}[64]$ at 26 by the primary $Sq^1$. Choose its lift from
26, using the same null on 25. On connecting into $[31,33]$
one obtains $2y$. The preceding calculation after adjoining 29
means precisely that the restriction of this lift through 28
can be extended through 32 with test zero at 33. This follows by
exactness at the cut after 28, or by the auxiliary changes just
given. We have therefore constructed a representative from 26
on bit 64 with test zero. No assertion about its other bits
at 33 is necessary.

## The rest of the kernel

Suppose that bit 1 on the given input at 26 is zero. The second
test on $K_{28}[8]$ eliminates bit 4 at 26, then $K_{28}[32]$
eliminates bit 16. Subtract the second image 32 from $P'_{24}[16]$,
which extends over the tail. The third test at $K_{29}[1]$
eliminates bit 2. To see the coefficient, the second images
at 29 span exactly $16,32,64$. On the full second kernel at
26, including the possibility of bit 1 there, the only third
entry outside these images is the one from bit 2 to bit 1.
All projections outside the second images are direct on the
allowed inputs. The chart differential from 17172 to 17755
is nonzero on page three, forcing that coefficient to be one.
This uses the existence of the differential and does not identify
a chart basis vector with a particular Lin unit.

Subtract the representative on 64. Only bit 8 can now remain
at 26. It reaches no scalar output through 29 and no input at
27. Thus the [reduction at 27](g212.md#reduction-at-27) still
applies. The test at $K_{30}[4]$ also gets zero from bit 8,
so we need only consider bit 128 at 27 and all later inputs.
For these inputs the two tests $K_{31}[1]$ and $K_{31}[16]$
are direct with identical entries. Their sum on $W_{26}[8]$
is one. Both must vanish, so the residual source starts at 27.
The [sixth-differential calculation](g212.md) completes the proof.

Run `python3 -B math/75-h/g212double.py` at the repository root.
The [checker](g212double.hpp) uses the same stable diagram as
the [previous calculation](g212.py).
