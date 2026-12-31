# A stable incoming test for the extra rank at 32

Use the hypotheses of the [stable comparison](v.md) and the
[relative image groups](../66-hidden19/#retaining-three-layers).
Write $B_s=S(194,s)$, $T_s=S(195,s)$, $U_s=S(196,s)$,
$V_s=S(197,s)$ for the Lin second page. Write $L[i,j]$ for the
stable tower on these inclusive layers.

If $A_{32}=1$ in the [global count](../74-global/), then
$$
                B_{31}[12]=c_0 S(186,28)[1]
$$
is an absolute incoming symbol. The bit 4 of $B_{31}$
vanishes on **all stable incoming symbols from grades 24 and later**.
Thus under this assumption the stable direction must be hit on page eight or later.
This detects a necessary condition only.

There is a further bound on the stable source. Given any partial
class $t$ in stem 195 through 30 with obstruction having bit 4 at
31, the restriction through 28 cannot be represented absolutely
by a class on $[21,28]$ with both of the following bits zero.

* The bit 1 of its initial symbol at 21.
* The bit 1 at 23 in the signed projection below.

The second bit is necessarily zero if the representative is killed
by two on $[21,26]$. These are relative conditions on the
representative, not consequences of absolute annihilation by two.

## The target

For the global rank one can take a partial class in degree 200
whose connecting class has symbol $Y_{32}[6]$, by the
[known second and third images](../52-high/#a-boundary-at-32-forces-one-at-34).
Its stabilized Hopf image has symbol 12 modulo 2 at $B_{31}$
by the [primary computation](a32early.py). Indeed take the
connecting class as an element of $Q(31;32,34;35)$ and apply
$\sigma H$ into $Q(30;31,33;34)$. Its absolute image there is
zero by naturality. On restricting through 31, exactness therefore
gives the claimed incoming symbol up to the summand 2.
The second images at $B_{31}$ of $T_{29}[8]$ and $T_{29}[64]$
are 2 and 8. In particular one can remove 2. The product
identification uses $c_0$, the only unit in $S(8,3)$.

Suppose $t$ is any stable partial class as above and $y$ its
connecting class on $[31,33]$. Its right product $\eta y$ is
nonzero on $[29,33]$. To verify this, form the cone test with
the given bottom, permitting all top inputs from $U_{29}$ onward.
The direct tests at bits 2 and 4 of $T_{33}$ give respectively
$$
                    u,\qquad u+[4]y_{31},
$$
where $u$ is the bit 1 of the auxiliary input at 29.
A null would require both to vanish. This is the
[stable fifth arrival](../74-theory/stable34.md) with the bottom
included in the projection. Naturality of the connecting map
identifies this product with the obstruction to extending
$\eta(t|_{28})$ through 33. In particular $\eta(t|_{28})\ne0$
in the absolute tower.

## The product from 24

For all source tests use the same basis changes as in
[the stable lift](moore.md#producing-the-class-through-29).
Only in stem 195 replace unit 1 at 23 by 17, unit 2 at 24 by 6
and unit 4 at 25 by 12. The bits in the rest of the proof refer
to these coordinates. The change at 23 preserves bit 1.
The [signed check](a32early.hpp) uses the
[joint projection rule](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
at each step. In particular the contributing inputs and the
reached tests form separate antichains and the intervals between
them are direct or empty.

Suppose a class in stem 195 starts at 24 and lifts through 28.
The test $B_{26}[1]$ excludes bit 1 at 24. The tests $B_{27}[16]$,
$B_{27}[4]$ and $B_{28}[1]$ now exclude bit 4 at 24 and bits 2
and 1 at 25. For its product with $\eta$, take top inputs
$V_{24}[4],V_{25}[1],V_{26}[2]$ with coefficients $a,b,c$.
Among all remaining bottom inputs and these three top choices
the entire top obstruction through 28 reads as follows. Here
$t_{s,i}$ denotes a bottom bit and $p,q$ are undetermined scalars.

| Test | Value |
|---|---|
| $U_{27}[4]$ | $t_{26,2}+a$ |
| $U_{28}[2]$ | $t_{27,1}+pa+b$ |
| $U_{28}[8]$ | $qt_{24,2}+a+c$ |

The auxiliary cells have no predecessor among the prescribed inputs.
Choose $a,b,c$ in order to cancel these values. Thus the product
vanishes already on $[24,28]$. This proves the page bound.

## Reducing to the product from 24

Now start the representative at 21. The bit 1 of $T_{23}$ is a
projection in the signed calculation with no input-stem predecessor
from 18 onward. It also has no predecessor in stem 196 from 17
onward, so the connecting changes below do not affect it. In fact
all changes are made first on the relative intervals where the
connecting classes begin and become zero on passing to the absolute
tower.

Suppose the two bits in the statement vanish. At 21 bit 8 is
excluded by $B_{23}[2]$ and bit 16 is a second image from
$U_{19}[32]$. After removing it, make the following tests in order.

| Tests | Excluded bits |
|---|---|
| $B_{24}[8],B_{25}[2],B_{25}[8]$ | $T_{22}[4],T_{22}[2],T_{23}[4]$ |
| $B_{25}[32]$ | $T_{23}[16]$ |
| $B_{27}[16],B_{28}[8]$ | $T_{24}[4]$, then the sum of bits 2 and 4 at 21 |

For the last row the second value is that sum plus the first
value. Thus the only remaining symbol at 21 is a multiple of 6.
On $U_{17}[1]$ and $U_{17}[4]$ both second columns vanish and
both third columns are 36. At $T_{21}$ their direct columns
modulo 16 are 0 and 6 respectively. The joint test in the
upward closure gives a lift of their sum through 20 with this
obstruction modulo 16. Remove it and the second image as needed.

At 22 units 2 and 4 are again excluded by the first row.
Remove 1 and 8 using $U_{19}[1]$ and $U_{20}[8]$, respectively.
Through 22 these are their only nonzero columns. At 23 the unit
1 is still absent. The tests $B_{25}[8],B_{25}[32],B_{26}[1]$
and $B_{26}[4]$ exclude bits 4 and 16 at 23, bit 1 at 24, and
bit 8 at 23. Indeed the third test reads the sum of the bits 4
at 23 and 1 at 24. The two tests $B_{28}[1],B_{28}[4]$ now read
$t_{25,1}$ and $t_{25,1}+t_{23,2}$. This clears the last bit at 23,
giving the required reduction.

Finally if twice the original representative vanishes on $[21,26]$,
the Moore test with arbitrary auxiliary inputs in stem 196 gives
the following necessary equations on $T_{22}[8],T_{24}[2],T_{26}[2]$,
where $w$ is the auxiliary bit 1 at 21 and $r$ is undetermined.
$$
          t_{21,16}=0,\qquad
          r t_{21,16}+t_{23,1}+w=0,\qquad w=0.
$$
This proves the assertion about the second projection.

## Replay

Run from the repository root with assertions enabled.

    python3 -B math/75-h/a32early.py
