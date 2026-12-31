# Retaining the shifted stabilization of the five-sphere operation

Use the [accelerated stages](../74-theory/finite.md), the
[weighted projection lemma](../74-rank/correction.md#a-projection-lemma)
and the [quaternionic insertion](adjhopf.md). The maps here
are on the accelerated towers before passage to ordinary image
groups. Intervals include both endpoints. With the notation of
the insertion, let $I=[i,j]$ and let $z$ be a class on $Q^5(I-1)$.
One can take the three-sphere class $r$ on $I$ satisfying
$c r=qz$ on $I-1$ so that
$$
             \boxed{\sigma r=\eta_{(1)}\sigma z
                                \quad\text{on }I.}                 \tag{1}
$$
Here $\eta_{(1)}$ is the stabilized free map on a weight-two
representative of the Hopf map on letters. After forgetting its
one-step shift it acts by composition with $\eta$. This distinction
matters when an initial layer has not been adjoined.

## Two weighted brackets

Use $D$ for the free extension of the weight-two letter
$S^4\to\Gamma_2 F(S^3)$ representing $\eta_3$, as in that
calculation. Let $K$ be the free extension of a weight-two lift
$S^8\to\Gamma_2 F(S^6)$ of $\eta_3\wedge\eta_3$. This lift
exists and is unique up to homotopy since the abelian quotient
is $K(\mathbb F_2,6)$. We have on homotopy, including fibres,
$$
                       H_3D=K H_4,\qquad H_6K=0.              \tag{2}
$$
Both equalities have **zero net shift**, retaining the original
cutoffs. Compute the first mixed projection on two copies as in
the [three-colour calculation](../74-rank/correction.md#the-three-colours-in-the-hopf-insertion).
On a letter the pinch after $D$ has just the two pure summands.
Indeed the ordinary letter factors through $S^3$, and the
mixed length-two sphere already has dimension six. Equality
lifts to weight two by the abelian quotient. The same argument
applies to the letter of $K$, with dimensions 8 and 12.

The bracket of the two copies of the letter of $D$ is a map
$$
                    S^8\longrightarrow
                \Gamma_4 F(S^3_L\vee S^3_R).
$$
Under the weighted Lyndon splitting its two pure factors
vanish by deletion. Its length-two factor is a weight-two lift of
$\eta_3\wedge\eta_3$ by naturality of the Samelson product on
the ordinary letters. All factors of length at least three have
zero homotopy in degree eight. For length three use the
weight-two restriction, with zero kernel on that homotopy group
since the abelian quotient has degree nine and the Hurewicz map
in degree nine is onto. Consequently the bracket equals the
inclusion of the indicated $K$ on the first mixed factor in
weight four. Signs on this order-two letter do not matter.
For the bracket of two copies of the letter of $K$, use
$S^{16}$ and the two target spheres of dimension six. The
length-two projection in weight two is zero since its ordinary
value $\eta^4$ is zero in the stable range, and the abelian
quotient has degree twelve. Again all higher lengths vanish
by dimension. Thus this bracket is already null in weight four.
Every longer mixed bracket on these two copies is then null in
its required weight, by inserting this null before the remaining
brackets. This gives the second equality in (2).

Here is detail for the longer mixed words in the first equality.
For a bracket on $l\ge3$ copies of the letter of $D$, use $l$
distinct target colours first and then fold to the two colours
$L,R$. Before folding, the image lies in weight $2l$, and its
weighted splitting uses only factors involving **all** its
colours, since deleting any one kills the bracket. Such a
factor has length $a\ge l$ and its coordinate has weight at
least $\lceil 2l/a\rceil$. After folding its inclusion is
an ordinary bracket word of length $a$ on $L,R$, on a sphere
of dimension $3a$. By the pure-word case of the projection
lemma, its free extension has zero first mixed projection.
Indeed the collection has the same graded signs as in the
lemma, the exceptional square on the first mixed word is
null by multiplication on $S^7$, and the identities on
$S^{3a}$ hold in weight $a$ by the dimension bound with $d=3$.

To apply this to the free extension of the whole bracket,
take one input sphere $S^{3a}$ of weight $a$ for each of the
retained factors. Map the original generating sphere into the
free group on these spheres by the product of the coordinate
maps, of weight at least $2l$. Substitution of the
folded words recovers the required weighted letter. In the
weighted splitting on the new spheres every further mixed term
substitutes a pure bracket of length the sum of its input
lengths, again at least three. Its projection vanishes by the
same lemma. Cut off the inputs in their weighted filtration
before substitution, so this argument uses only finitely many
spheres. All homotopies and the product decompositions can be
taken at the highest finite cutoff and then projected. They
also apply to relative intervals. This removes all the longer
words, leaving exactly the first mixed projection $H_4$
followed by $K$. It proves (2).

## Retaining two filtration shifts on a stable zero

Here is a low observation. Let $k=4,5$ and take $d$ sufficiently
large. A map $S^{d+k}\to\Gamma_4 F(S^d)$ null in $F(S^d)$
and with zero symbol in weight four is null in $\Gamma_4$ at
two. Indeed, the kernel is the image under the boundary of
$\pi_{d+k+1}(F(S^d)/\Gamma_4)$. Weight one is concentrated in
degree $d$, and the only remaining possibility is
$\lambda_{k+1}$ in weight two, since weight three has no homotopy.
Its image has nonzero weight-four symbol by the first differential
of the lambda algebra. For $\lambda_5$ that differential contains
$\lambda_3\lambda_1$ and for $\lambda_6$ it contains
$\lambda_5\lambda_0$. Thus a zero symbol rules out this ambiguity.

The letter of $K$ can be lifted to weight four. In fact
$\eta_3\wedge\eta_3$ represents $\eta^2$ in the stable range,
so compose two weight-two free extensions of its two factors.
The result agrees in weight two with the chosen letter by uniqueness.
Consequently $A K$ has a representative on letters in weight
eight. After sufficiently many suspensions its ordinary class
is $\nu\eta^2=0$. It is therefore null in weight four by the
observation with $k=5$.

The same reasoning gives
$$
                          \eta_{(1)}\nu_{(1)}=0                 \tag{3}
$$
with both shifts retained, for the stabilized weight-two free
extension $\nu_{(1)}$ representing $\nu$. Indeed the composition
on letters has weight-four symbol $\lambda_1\lambda_3=0$ by
the [lambda algebra relation](../74-theory/lambda.md), in that
order since the outer map acts by left insertion. The ordinary
stable class is zero and we use $k=4$.

In both uses, put the suspension parameters on the output letters
as in the [one-step argument](xi.md#one-more-layer-in-the-stabilized-power-comparison).
Thus the weight-four null after stabilization extends on letters
with the parameters, multiplying weights by four throughout.
This gives the null simultaneously at the shifted cutoffs. Moving
the suspension parameters between a free map and its stabilized
letter uses the weight-two comparison on the suspended generator.
The two letters agree in ordinary homotopy and hence in weight
two by the abelian quotient. This also justifies computing the
composite (3) on the suspended letters. Forgetting the shift of
either single map gives ordinary stable composition by its letter.

## The stabilized difference

Take $b=K H_4 z$ on $I-1$. By (2), $H_6 b=0$. Hence
$(H_3A)b=b$ on $I-1$ by the [insertion formula](adjhopf.md#insertion-of-the-quaternionic-hopf-map).
By (2) again $b=H_3D z$. This is precisely the required
$b=(H_3A)^{-1}H_3D z$. The finite sequence therefore supplies
$r$ with $E r=D z-A b$ on $I$ and $c r=qz$ on $I-1$. The
weight-four null makes $\sigma A b=0$ on $I$, since
$H_4 z$ is on $I-2$. This proves (1).

Equations (1) and (3) allow subtraction of a shifted $\nu$
product from $\sigma z$ before evaluating (1). These statements
are prior to any change of representative by a connecting
class at the lower endpoint. Such a change requires its own
account of the shifted image of that connecting class.
