# Stabilizing the finite operation R

Use the [accelerated sequence](../74-theory/finite.md), the comparison
$c$ of the [finite power formula](../74-theory/power.md) and the
[weighted collection argument](../74-rank/correction.md). Write
$H_j$ for the second James–Hopf map on loops of the $(j+1)$-sphere.
We use $Q^m[a,b]$ for the relative accelerated group on the looped
$m$-sphere from $a$ through $b$ inclusive. Write $\sigma$ for
sufficiently many suspensions in any of the fixed finite ranges below.

For $y$ starting in layer $a$ of the three-sphere, the two operations
$$
                \sigma R y,\qquad e\sigma H_2 y
$$
agree **after enlarging the relative interval to start at $a-2$**
and dropping two layers at its upper end. This uses $R$ transported
back along $c$ on the [positive-gap images](../66-hidden19/#retaining-three-layers).
We give details with the two ends tracked separately.

## Insertion of the quaternionic Hopf map

Write $A:Q^7_s\to Q^4_{s+1}$ for the free extension of the adjoint
of $\nu_4:S^7\to S^4$, lifted to weight two. Its leading symbol
is $\lambda_3$ by Hopf invariant one. Thus $U=H_3 A$ is an
equivalence on layers and stages. We claim on homotopy groups
including relative intervals that
$$
                      U=1+B H_6,                              \tag{1}
$$
where $B:Q^{13}_{s-1}\to Q^7_s$ is the free extension of the adjoint
of a suspension $E f$ for some $f:S^{12}\to S^6$, lifted to weight
two. Orient $A$ so the identity term has positive sign.

Here is the verification of the change in dimensions from the
[three-colour proof](../74-rank/correction.md#the-three-colours-in-the-hopf-insertion).
With $L,R$ of degree three and $C=[L,R]$, the three inputs on
the generating six-sphere are $\nu_L,\nu_R,C$. This is the Hilton
formula for pinch after $\nu_4$, since the only mixed term is the
first bracket with Hopf invariant one. All identities on $S^{3k}$
lift in weight $k$ by the dimension estimate (3) there with $d=3$.

The projection lemma there applies to brackets of length $l\ge3$
with sphere coefficients $S^{3k}\to S^{3l}$. Indeed the parity of
the generators is the same. The exceptional square $[C,C]$ now
vanishes by the multiplication on $S^7$. Lifting a coefficient
to weight $\lceil k/l\rceil$ uses the same estimate with $d=3l$.
For the bracket of $\nu_L,\nu_R$ the adjoint decomposition in
$\pi_{13}(S^4\vee S^4)$ uses mixed lengths two through four.
The length-two coefficient in $\pi_{13}S^7$ is a suspension,
since its EHP obstruction is in $\pi_{13}S^{13}$ and the source
is finite. The length-three coefficients in $\pi_{13}S^{10}$
and length-four degrees are suspensions as well. Bracketing one
of $\nu_L,\nu_R$ with a word of length $l\ge2$ first uses the
universal bracket in $\pi_{3l+7}(S^4\vee S^{3l+1})$. The mixed
coefficients have targets $S^{3l+4},S^{3l+7}$ and are suspensions.
Thus this bracket only introduces lengths at least $l+1$.
Bracketing words with sphere coefficients smashes those coefficients.

Consequently all mixed inputs except the bracket of the two Hopf
maps project to zero on free extension by the same descending
induction as in that proof. Its length-two summand is $C f$,
giving exactly $B H_6$. The dimension estimate with $d=6$
makes the weight-two lift of the letter for $B$ unique up to
homotopy. In particular after forgetting its shift it is the
ordinary free map $F(f)$. This proves (1).

## The correction disappears on stabilization

For a relative interval $I=[i,j]$ let $I-k=[i-k,j-k]$. An equality
on a larger interval can always be read on a shifted interval by
enlarging at the lower end and projecting at the upper end.
In particular a free map of shift one becomes its unshifted
version this way. All such homotopies may be chosen before passing
to a finite cutoff.

Let $D:Q^5(I-1)\to Q^4(I)$ be the free extension on a weight-two
lift of $\eta_3:S^4\to S^3\subset F(S^3)$. For $z$ in $Q^5(I-1)$
put
$$
                  b=U^{-1} H_3 D z\quad\text{in }Q^7(I-1).
$$
We suppress homotopy degrees. On $I-2$ we have
$$
                U b=F(\eta_3\wedge\eta_3) H_4 z=:b'.
$$
Indeed $H_j$ on the unshifted free maps is natural for the
corresponding smash of the letter map. On $I-3$ this gives
$$
              H_6 b'=F(\eta_3^{\wedge4})H_8 H_4 z=0 .
$$
The smash $S^{16}\to S^{12}$ vanishes since it is in stable
stem four. Its based null extends freely with weight one.
Now (1) gives $U b'=b'$ on $I-2$, so already $b=b'$ there.
Dropping the shift of $A$ and stabilizing therefore gives
$$
                   \sigma A b=\nu\eta^2\sigma H_4 z=0
                        \quad\text{on }I-2,
$$
using stable stem five. Both low vanishings also follow from
the empty positive-stem columns in the ordinary stable second page.

For these uses of suspension, a free extension on a sphere letter
acts after stabilizing and forgetting positive shifts by the
stable homotopy class of the adjoint letter. Indeed the iterated
suspension is obtained by putting the suspension parameters on
each output letter. On the generating sphere this represents
the suspension of the adjoint. For sufficiently many parameters
one can represent the same map by the stable element acting on
parameters alone, leaving the input letter unchanged. A based
homotopy on the generator extends freely, respecting weight one.
This argument also proves the assertion for a stable zero.

## Returning along the comparison

Write $d:Q^4\to B'$ for the free extension of the bottom class
on $S^3$ into the loop group of $BS^3$, so $c=(\Omega d)E$.
Then $d D=q$ with the weight-two shift, by the letter comparison
in the [power calculation](../74-theory/power.md#a-correction-in-the-left-product).
Also $d A$ is null after dropping its shift, since $\nu_4$ is
the attaching map of the eight-cell of $\mathbb H P^2$.

By finite EHP with $m=3$ the class $D z-A b$ equals $E r$ for
some $r$ on the three-sphere on $I$, since $H_3$ kills the
difference. Hence $c r=q z$ on $I-1$, including on relative
groups. On $I-2$ stabilization gives
$$
                      \sigma r=\eta\sigma z.
$$
Taking $z=H_2 y$ proves the assertion. In terms of
[the image groups](../66-hidden19/#retaining-three-layers),
$r$ represents $R y$ from $Q(i-1;i,j-1;j)$ because $c$ is an
isomorphism on this group. Both stabilized classes can be read
in the image on $[i-2,j-2]$ of classes starting later and extending
one step farther whenever the input has the corresponding extra
room at the top. Equality after restriction is sufficient there.

## The relative obstruction at 29

Use now the hypotheses and notation of
[the terminal test](v.md), [the late incoming test](../74-theory/a29.md)
and [the two cuts](../74-theory/cuts.md). If $y$ is a raw lift
of $Y_{29}[4]$ over the tail, then
$$
             \boxed{\sigma R y=\sigma H_2(e y)
                      =\sigma H_2 v\ne0
                        \quad\text{on }[26,34].}               \tag{2}
$$
Here one takes the input through 37 and uses the image on
$[26,34]$ of classes defined on $[27,35]$ in the stable sphere.
For the first equality apply the preceding result to $I=[29,37]$
and commute the suspended right product with $H_2$ and suspension.

We explain the second equality, retaining the relative lower
end throughout. In $Q(28;29,34;35)$ in degree 199 compare $y$
to $R a_4$, where $a_4$ starts on $X_{29}[4]$ and lifts through
35. Their symbols agree up to $8$ by
[the primary comparison](../60-targets15/upper.py). Adjust $y$ by
the boundary from $X_{27}[16]$ if needed. This does not change
$\sigma H_2(e y)$ on $[26,34]$, by naturality of the connecting
map. The difference now starts at 30. Indeed representatives
through 35 starting at 29 exist by the definition of the image,
and there are no first scalar boundaries in the minimal tower.

In $Q(29;30,35;36)$ its right product is
$$
                            e y-2a_4 .
$$
The shifted equality $eR=2$ follows from
[the finite correction formula](../74-rank/correction.md) on
fibres by the [same one-step lift argument](../74-rank/joint.md#finite-doubles-through-27)
as for absolute cutoffs. The choice at the upper layer dies
under right multiplication or doubling. At the lower end a
connecting change from 28 also dies, since it comes from a
single elementary layer.

The [joint table of §73](../73-doubles/#the-test-for-every-lift-from-28)
gives zero through 31 and zero test $[5]$ at 32 on this product.
In this use both initial parameters of the table vanish and
no auxiliary input below 29 is needed. Since the product lifts
through 34 the symbol at 32 belongs to the second kernel.
Its part with test zero is removed using sources at 29 and 30.
At 33 the removals from 29 or later in
[the late incoming test](../74-theory/a29.md#retaining-the-correction)
apply as well. Indeed the product lifts through 36, sufficient for
the second and third tests at 33. At 34 the second kernel is
$\langle 1,12,6\rangle$ and $1,12$ are second images.

If the direction $6$ occurs, subtract a raw lift of this direction
with zero $\sigma H_2$ on $[26,34]$. Such a lift is supplied by the
proof of [the late incoming test](../74-theory/a29.md). Namely
take $J y'$ minus the connecting class from $Z_{28}[8]$ with
its corrections, and remove the second images at 34. The result
lifts over the tail, and after enlarging the interval to start at
28 it is a $J$ image. Its $H_2$ image therefore vanishes from 27.
These removals only use the image of lifts through 37 when
reading the symbols and the final obstruction. In both towers a
change from an earlier source is zero on enlarging the relative
interval to include that source.

The remaining class is terminal at 35 and its obstruction through
37 equals $Y_{37}[128]$. Indeed this is the obstruction of $2a_4$
by [the two cuts](../74-theory/cuts.md#two-kinds-of-temporary-doubles),
and the other terms lift through 37. The terminal columns in that
calculation make this class $v=X_{35}[21]$ modulo $2,8,64,32$.
The first three are second images from 33. The last is $2a_3$
modulo those second images, by the direct relative double there.
Every double used here has zero $H_2$ after the indicated restriction
by [the finite sign argument](v.md#stable-image-and-the-relative-comparison).
This proves (2), since $\sigma H_2 v$ survives the incoming tests
through page eight by [the terminal test](v.md).

## An additional direction in the early image of R

Use $V_s$ as in [the prefix count](../74-rank/prefix.md), the
image in degree 199 through 21 of $R$ on classes in degree 200
defined through $s-1$. We obtain
$$
             \boxed{\dim V_{28}/V_{32}\ \ge\ A_{28}+A_{29}.}
                                                               \tag{3}
$$
The previous lower bound $A_{28}+\Delta_1$ still applies.

Suppose $A_{29}=1$. Take $x$ defined through 28 with connecting
symbol $Y_{29}[4]$, removing $8$ by the known boundary if needed.
The connecting representative $y$ lifts over the whole tail.
Take $R x$ through 27 using the one-step image. It admits a lift
through 29, since
$$
                        R(Y_{29}[4])=0 .
$$
Indeed $Y_{29}[4]=e(T_{28}[1])$ on page two, so the left side
is the primary double of $T_{28}[1]$ by $Re=2$. Its $Sq^1$
column is zero. Equivalently one may use the primary $R$
comparison directly.

For precision, the connecting obstruction on $Y_{29}$ of a lift
of $x|_{27}$ through 28 is the class in
$Q(28;29,29;30)$, natural under the zero-shift operation $R$.
A change at 28 is a first boundary. Thus the vanishing of its
image proves the claimed lift in the minimal tower. For the
longer interval the same connecting calculation identifies $R y$
on $[26,34]$ with the connecting class of $(R x)|_{25}$.
Indeed take the obstruction into $Q(28;29,36;37)$ first and then
include into $[26,34]$. Changing the lift through 28 again adds
a connecting class from 28, killed by this inclusion. Connecting
maps commute with the filtered maps defining $R$ and with the
comparisons, which are isomorphisms on these image groups.

If $R x$ vanishes through 21, its lift through 29 starts at 22.
The [saturated bounds of the prefix count](../74-rank/prefix.md#vanishing)
remove every symbol at 22 through 25, since they need only lifts
through $29,23,27,28$ respectively. Thus $(R x)|_{25}=0$.
This contradicts (2) by the connecting description. Subtracting
any class defined through 31 leaves the obstruction at 29
unchanged, so the direction is nonzero modulo $V_{32}$.

Finally if $A_{28}=1$, the extra direction there has nonzero
test $[6]$ on its obstruction at 28. This test vanishes for the
source just used at 29 and for sources defined through 31. It
also vanishes whenever the early $R$ image is zero, by
[the two tests at 28](../74-rank/prefix.md#earlier-projection).
This proves independence and hence (3).

The argument requires no evaluation of the absolute pinch.
In particular a nonzero relative $\sigma R y$ in (2) can still
be an absolute boundary.

## Replay

Run the [primary check](adjhopf.py) from the repository root.

    python3 -B math/75-h/adjhopf.py

It reads the $Sq^1$ and $Sq^2$ columns out of $T_{28}[1]$ from
the [ordinary window of §49](../49-targets/). The other inputs are
the relative tests cited above.
