# Retaining mask 68 in the test at 21

Under the hypotheses of [§55](../55-joint21/), write $r$ for the
incoming rank at $Y_{21}$ from grades 13 through 19 in stem 200.
Keep the same $X,Y,Z$ notation for the layers in stems 200, 199,
201, respectively. We prove
$$
              r+c_{21}\le 3+i_{18}+(i_{19}-2).
$$
This removes the $z_{12}$ term. That term costs one after the
[fifth differential from grade 12](../57-moore/first.md).
The new bound gives **$a\ge17$** and removes $(16,5)$ and $(16,6)$.

## The remaining case

As $r\le3$, $c_{21}+i_{21}\le1$ and $i_{19}\ge2$, it suffices
to exclude
$$
       r=3,\qquad c_{21}=1,\qquad
       i_{18}=i_{21}=0,\qquad i_{19}=2.                 \tag{1}
$$
Apply [the Moore transfer](../55-joint21/power.md) to the four
symbols in [the normalization at 21](../55-joint21/#classes-for-the-normalization).
Their lifts through 21 use just the incoming ranks in (1).
Together with the actual involution at $X_{13}[1]$ this gives
three independent symbols $1,4,16$ at 13 and two symbols $67,56$
at 14, each lifting through 21 with double zero there.

The two ordinary tests on grade 14 still leave
$\langle67,56,68,8,32\rangle$. Subtracting the two lifts at 14
reduces the input to
$$
                   \langle 68,8,32\rangle .
$$
We retain the two units 4 and 64 with equal coefficients throughout.
In particular we need no lift of the literal mask 68 past grade 14.

## The two additional columns

Use the [joint signed calculation](../55-joint21/check_joint21.hpp)
and [the additional checks](check.hpp) on the same window. For
ordinary tests the source is the sphere. The Moore test uses bottom
degree 200 and top degree 201. A bracket on an output is a dot product.
Denote the new inputs by $l=X_{14}[4]$ and $r'=X_{14}[64]$.

Neither new input precedes $Y_{17}[8]$ or $Y_{18}[64]$. Their only
successors at 15 in the two input stems are among $X_{15}[256]$
and $Z_{15}[16]$. These do not enter the four tests below.
Consequently the same grade-15 coordinates $u_j$ can be used
in the early and late tests. In particular $u_1=u_{64}$ and
$u_{128}=0$ on a bottom lift through 20.

On the Moore source, from either new unit the entries to $X$ through
17 are direct or empty. The nonzero $Sq^1$ entries are precisely
256 at 15 and 2 and 32 at 17. They cancel in the pair. Thus, for a
prescribed bottom lift, the Moore extension through 17 can still use
zero top at 14 and $u_4 Z_{15}[1]$ at 15. Indeed the $Sq^1$ entries
at 15 cancel, so we can choose the top there. The two exceptional
successors just listed have no effect on the tested corrections.
The original entries at 17 are $64(u_1+u_{64})+10u_4$ on the
bottom and $10u_4$ from the top.

Write $A=X_{21}[16]$, $B=X_{21}[32]$, $C=X_{19}[8]$,
$D=Y_{21}[8]$. The four lists of outputs are
$$
 \{Y_{21}[2]\},\qquad \{Y_{21}[1],Y_{20}[1]\},\qquad
 \{D,Y_{20}[1]\},\qquad \{A,B,Y_{21}[16],C\}.            \tag{2}
$$
The first three are ordinary, the last is Moore. On $l+r'$ the
sum of the unshifted entries is zero for each list. This includes
the residual pair entries on intervals of height two.

### The middle cells

Here are the track checks needed to evaluate those sums. Use the
[common diagram](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
as in [§55](../55-joint21/#applying-the-same-normalization-to-a-half).
The only intervening cells for the two new columns are in
$$
 J=\{Y_{17}[2],Y_{18}[8]\},\qquad
 K=\{X_{17}[2],X_{17}[8],X_{17}[32]\}.
$$
Their union is an antichain. Both intervals to $C$ and both to $D$
have exactly $J$ as middle. Those to $A,B$ have $J\cup K$.
All other new intervals in (2) are direct or empty. In each projection
the inputs outside the middle form an antichain, as do the outputs.
We keep the same middle nulls for the outputs of a list.

For $A$ and $B$ the two last rows agree on the whole middle.
Each is $Sq^2$ on every unit of $J$ and $Sq^1$ on every unit of $K$.
Thus applying them to the middle null gives equal tracks. The
section tracks also agree since the first matrix is the same in
both composites. This accounts for the original pair
$X_{15}[4],Z_{15}[1]$ as well as the new columns.

For $C$ and $D$ consider each output separately. The first matrix
on $J$ from $l,r'$ is the all-ones matrix of scalar operations,
with no other retained input entering $J$. The last row is
$(a,a)$ with $a=Sq^2$ for $C$ and $a=Sq^1$ for $D$. To see the
cancellation, forget the grades on the two middle factors in the
compressed interval. Let $s$ be addition of two equal-degree factors
and $\Delta$ their diagonal. The first map can be taken to be
$\Delta s$ and the last $a s$. The equal inputs have a null after
$s$. Use its diagonal as the middle null. This choice is unambiguous
up to homotopy because both middle factors have degree 199 and
the source has no cohomology there.

Choose a null of $a s\Delta$ and precompose it by $s$ to null
the composite. Its difference from the section track has identical
components on the two input summands, since the two lifted
columns are identical. That difference evaluates to zero on the
equal inputs. The chosen null of $a s\Delta$ applied to the sum
of the inputs and the chosen null of the sum followed by
$a s\Delta$ agree up to homotopy by the square obtained by
composing the two homotopies. This leaves exactly the residual
pair entries, as asserted. The argument for $C$ can use this
middle null simultaneously with the cancellation on $A,B$,
which held for any common null.

## Sharing the rank

The three ordinary sums in (2) therefore vanish on a lift through 20.
As in §55, the test $[30]$ on raw final cycles in $Y_{21}$ then
leaves only the line of 20 for sources from 14 onward. To attain
$r=3$ the differential from 13 must have rank at least two. One
direction at 13 [has already failed by 18](../45-no15/). Thus at
most three of its six directions lift through 21, exactly the three
available for normalization.

Take a half whose actual double starts at 21. Remove the involution
at 12 and normalize through 14 as above. All subtractions preserve
its absolute double through 21. Extend over the Moore source through
17 as specified above. The obstruction at 18 is zero by (1).
At 19 and 20 remove the possible obstructions by the pinches
of $Z_{16}[1],Z_{16}[16]$ and $Z_{17}[2]$, exactly as in §55.

Now the last sum in (2) vanishes. Its terms $Y_{21}[16]$ and $C$
vanish by the bottom lift and the Moore extension through 20.
Thus bits 16 and 32 agree in the top obstruction at 21. This
represents the prescribed double and admits a lift over the tail,
by using the chosen null through 20 on that actual double.
The [absolute restriction](../50-grade21/) and the
[third kernel](../53-joint/#counting-the-loss) place the symbol
in $\langle18,8\rangle$. Equality of the two bits leaves only 8
for a nonzero symbol. That unit [fails by 27](../42-two-obstructions/).
This excludes (1).

## Projection and replay

Use the separate savings at [29](../52-middle/) and [32](../52-high/)
and deduct $3-r$ in the [target count](../51-tail/#consequences).
The new row in the integer model is
$$
         \sum_{s=13}^{35} z_s+c_{21}
          \le 20+i_{32}+i_{34}+i_{18}+i_{19}.
$$
The [eight integer certificates](../../data/duals_mask68.json) give 84
remaining pairs. The strongest new lower bound is $a\ge17$.

Run `python3 -B math/54-grade23/replay.py --window late` for all the
joint tests and `python3 -B data/bounds_current.py` for the projection.
