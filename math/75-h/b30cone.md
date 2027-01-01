# From an eta null to a Moore null at 30

Use the standing comparison hypotheses of [the Moore test](w.md),
[the correction argument](../74-rank/correction.md) and
[the two incoming tests](xi.md). All endpoints are inclusive.
Write $e$ for right composition with $\eta$. Suppose $i_{30}=1$,
so that all degree-201 lifts through 29 have bit 1 zero in their
obstruction at $X_{30}$. For an absolute degree-200 class $x$
through 29 with $2x=0$, write $B(x)$ for bit 1 of the top obstruction
of a Moore extension through 29. It is [additive and independent
of the extension](h30B.md).

**Claim.** If $(ex)|_{19}$ is zero or the absolute image of
$Z_{19}[6]$, then $B(x)=0$. This tests the top obstruction even
when the ordinary obstruction of $x$ at 30 is nonzero.

## A comparison with the bottom fixed

Put $C\eta_k=S^k\cup_{\eta_k}e^{k+2}$ and $P_k=S^k\cup_2 e^{k+1}$.
Use the diagrams $A=Q^3$, $B'=G(BS^3)/\Gamma$ with accelerated
cutoffs, $c:A\to\Omega B'$ the comparison, and $R=qH_2:A\to B'$.
For $k=8$ there is a map of derived mapping spaces on every finite
diagram of these cutoffs
$$
       F_*(C\eta_k,A)\longrightarrow F_*(P_{k+1},B').
$$
On bottom restrictions it is $c$ with adjunction. On pure tops it
is $R$ up to sign. Use the homotopy fibre descriptions with maps
out of $S^k$ and $S^{k+1}$ respectively. The required square
uses a homotopy of diagrams, on $a\in\Omega^k A$,
$$
                         (Ra)\eta_k\simeq 2(ca).
$$
Apply $R$ to the input null and use this homotopy on its bottom.

Here are details ensuring coherence of the square. Apply the proof of
[(3) of the finite power comparison](../74-theory/power.md#a-correction-in-the-left-product)
in the homotopy category of based finite diagrams to the evaluation
$K=\Sigma^{k-1}\Omega^k A\to\Omega A$. As in
[the common parameter argument](q27.md#the-null-with-a-common-parameter),
choose cofibrant sources and fibrant targets. The sign null,
the two-hemisphere homotopy, the projection argument for $JU=J$
and the homotopy on letters $qE^2=cJ$ work in these diagrams.
The parameters used here and their once desuspended versions are
simply connected suspensions, so inversion of the Hopf comparison
on simply connected covers applies. In more detail, for evaluation
$a$ put $y=\Omega H_2 a$. Extend $y$ over the mod-two Moore object
on $K$ by the sign null. After desuspending the parameter once and
adjoining the extra loop, apply the fibre map $P$ of the power
comparison. The lift of the bottom supplied by $a$ gives a pinch
with top $\widetilde\eta t$ and $Jt=\pm 2a$ by the Moore lifting
lemma. The lemma uses the pinch cofibration and the homotopy fibre
and thus applies in the diagram category. The two-hemisphere identity
$E^2H_1P=\pm2$ and the Moore formula $2_M=i\eta p$ give
$p^* E^2 U t=p^*(e y)$ for $U=H_1\widetilde\eta$, with $e$
on the sphere parameter. The difference before the pinch is a
double, killed upon applying $q$ by the common parameter null in
[q27](q27.md). Thus $eRa=cJUt=cJt=2ca$ up to sign, immaterial
since $eRa$ is involutive. Here the Hopf
map acts on a sphere factor of the parameter, so the assertion
uses $2\eta=0$ on that sphere. Under adjunction this is exactly the
displayed square, with $\eta$ on the $S^k$ factor. Equality here
gives a choice of based homotopy of diagrams. At cutoff zero the
high loop space of $Q^3_0$ is contractible, so including that
cutoff gives the same assertion. No choice of this
homotopy will enter the calculation.

## Necessary primary equations

Transfer the primary maps and first differentials as in
[the primary Moore equations](../prime2-dec20/powerlift/#necessary-matrix-equations).
Write $D$ for the ordinary primary differential matrix, with output
on the left, and $\partial$ for contraction dual to multiplication
by $\xi_1$ in the dual Steenrod algebra. In the bottom and top
splittings the cross terms for the two source complexes are
$\partial^2D$ and $\partial D$, by the Cartan formula. This also
works across changes to minimal coordinates. Indeed for any primary
matrix $M$ its matrix on the two copies has diagonal $M$ and
lower left entry $\partial^j M$, for $j=2,1$ respectively.
The intermediate Cartan term for $j=2$ has a factor $Sq^1$
on the two-cell parameter, hence vanishes. Equivalently the
contractions here satisfy the product rule for composition since
$\xi_1,\xi_1^2$ are primitive. Thus one can apply the same rule
to the inclusion and projection in cancelling scalar pairs.
Normalize the bottom comparison $c$ to the identity by composing
on the output with the inverse primary matrix on both copies
including its Cartan entry. This inverse exists degree by degree
since the scalar comparison is invertible in minimal coordinates
and positive operations strictly raise stem. This normalization
implements the ordinary identification on scalar obstructions.

The resulting matrix and equations are
$$
 \begin{pmatrix}1&0\\ T&R\end{pmatrix},\qquad
 DR+RD=0,\qquad DT+TD=\partial D+R\partial^2D .
$$
Here $T$ is unrestricted apart from these equations. A coefficient
of degree $u$ from stem $n$ lands in stem $n-1+u$ for $R$ and
$n+1+u$ for $T$. These equations use only primary operations in
the stable range. In the calculation the inputs have stems at
least 186, $k=8$, and operation degrees at most 16. One may
restrict to each single layer generator before reading a primary
operation. All component dimensions in such a composite are far
above the excess of the operations and below the first possible
product degree on that input.

In the scalar block at grade 30 the equations imply
$$
                [1]T(Y_{30})=0,\qquad [1]R(Z_{30})=0 .
$$
Run `python3 -B math/75-h/b30cone.py`. The [checker](b30cone.py)
reads the ordinary primary data. Nine entries follow from one
equation each. For the first column of $Z_{30}$ take the sum of
the [316 rows](b30cone.txt). A row $n,s,i,m,j,t,h$ reads the
zero-based Milnor coordinate $h$ in degree $m+2-2t-n$ between
unit indices $i,j$ at $(n,s),(m,s+1)$ of the $R,T$ equations
respectively for $t=0,1$. Only the desired scalar survives.
There is no gauge assumption or signed higher entry.

Suppose $ex=0$ through 29. Take a map on $C\eta_{200}$ extending
$x$ there. Retain through 28 in the image from 29, transfer and
apply the comparison above with extra parameter $S^{191}$.
Indeed $\Sigma^{191}C\eta_8=C\eta_{199}$ maps to the loop
tower and $\Sigma^{191}P_9=P_{200}$ maps to the group tower. Its obstruction at 30 is natural modulo first
boundaries by [the obstruction argument](w.md#applying-the-operation-to-an-obstruction).
The source obstruction has bottom in $Y_{30}$ and top in $Z_{30}$.
The two scalar readings annihilate bit 1 of its image on top.
A first boundary there is invisible since the $Sq^1$ row to bit
1 from $X_{29}$ is zero. The Moore bottom agrees with $x$
through 28. Their difference starts at 29 and is killed by
[the late-start result](h30B.md). This proves $B(x)=0$ in this case.

## Reducing to a full null

Throughout we change $x$ only by involutions in the kernel of $B$.
In particular any through-29 class starting at 18 or later is allowed
by [the involution test](h30invol.md) and [the late-start result](h30B.md).

First suppose $(ex)|_{23}=0$. Normalize $x$ by the corrections
at 27 through 29 in [the two tests](xi.md#the-two-tests).
For the normalized lift, the right product of the ordinary connecting
class on $[30,33]$ vanishes **on that interval** by the prescribed
cone table with auxiliary $Z_{31}[4]$ as there. Thus $ex$ now
extends through 33 retaining its values through 29. Take this
extension from 24. At 24 the entire possible symbol is connecting
by [the two directions there](hopf24.md#two-incoming-directions-at-grade-24).
At 25 unit 32 is connecting from $W_{21}[4]$, leaving only 5.
Use [the lift of $X_{23}[12]$](../60-incoming32/#an-eta-product-from-grade-23)
through 29. Its ordinary bit at 30 is $z_{23}=0$ since otherwise
the [common coefficient](../70-grade21/) gives the excluded
incoming rank at 30. By the same normalization this lift can be
made to extend through 31, preserving its restriction through 25.
Its right product has initial symbol 5 modulo 32 and extends through
32 because the product of its connecting class starting at 32 with
$\eta$ is zero on the elementary layer at 32. Subtract this
product if needed. The remainder is represented on $[26,32]$.
Use [the removals on that interval](h30r26.md#removing-the-symbols)
to clear through 29 by connecting classes and the product of the
lift of $X_{27}[2]$. This gives the full null through 29 after
the allowed changes of $x$.

Finally suppose only the hypothesis at 19. The right product
through 23 extends through 33 by [the intrinsic test](xi.md) and
its $R$ image through 23 is $2x|_{23}=0$. Perform the removals of
[the reduction through 23](erqk.md). The double $2w$ for mask 6
through 19 can be subtracted through 23 as $eRw$, using a lift
of $Rw$ through 29 from the Moore comparison with $B=0$ as in
[h30B](h30B.md). For mask 32 at 20 subtract the product of the
lift on $X_{19}[16]$ through 29. At 21 and 22 all remaining
possibilities are connecting or excluded by the zero $R$ image.
At 23 the symbol of a lift through 33 is a multiple of 32 modulo
connecting classes by [the exclusions at 23](../60-incoming32/#remaining-possibilities-at-grades-21-through-23)
and [the exhaustion at 24](hopf24.md). Subtract the product of
the lift on $X_{19}[1]$ by [its through-23 formula](xi.md#the-product-of-the-first-unit-at-19).
These are equalities on the absolute restriction through 23.
We have reached the preceding case, proving the claim.
