# Removing the correction at finite stages

Use the [accelerated stages and EHP comparison](../74-theory/finite.md)
and the [finite power calculation](../74-theory/power.md). Write
$H_i$ for the second James–Hopf map on loops on $S^{i+1}$.
Set $U=H_1\widetilde\eta$ and $J_s=E\widetilde\eta$ on $Q_s^3$.
Then, on high homotopy groups at every accelerated stage,
$$
                      \boxed{J_s U=J_s.}                     \tag{1}
$$
Consequently at the accelerated stages
$$
       \boxed{eR=(\Omega c_{s+1})_*\,2,\qquad 2q=0.}          \tag{2}
$$
Here the first equality uses the loop of the comparison to
the classifying space, as in (3) of the finite power calculation.
These statements also hold on the fibres of projections between
accelerated cutoffs, with the same shifts, and on mapping groups
out of sufficiently suspended finite complexes. The ordinary
consequences use comparison-invariant groups.

We will compute $U$ up to a single coefficient acting on $H_2$.
The issue in this calculation is that equality on free generators
alone need not give equality of the induced *sums* after free
extension. We keep the mixed terms of those extensions.

## Weights and free extensions

Use the [weighted Lyndon decomposition](../prime2-dec20/powerlift/#filtered-doubling)
on any finite alphabet, with multiplication in decreasing
lexicographic order. For $V=S^1_L\vee S^1_R$ put
$$
            G_N=F(V)/\Gamma_N,\qquad C=[L,R].
$$
Let $p$ be projection to the first mixed factor, indexed by $C$.
It has target $F(S^2)/\Gamma_{\lceil N/2\rceil}$. In particular
$p$ is a map of spaces. We use additivity on homotopy groups
of such a projection, without requiring it to be a homomorphism
of free groups. Products of factors induce sums on homotopy groups.
All sphere models and based homotopies may use common subdivisions
as in the weighted decomposition.

We use the following weight estimate. For a pointed simplicial
set $K$ of dimension $d>0$,
$$
 \pi_i(\Gamma_{\lceil k/d\rceil}F(K))\longrightarrow
           \pi_i F(K)\quad\text{is an isomorphism for }i\ge k .
                                                               \tag{3}
$$
Indeed the weight-$m$ restricted Lie algebra is spanned by
monomials involving at most $m$ simplices of $K$. In dimension
greater than $md$ these have a common degeneracy, since each simplex
uses at most $d$ distinct steps in its degeneracy surjection.
Thus the normalized complex of weight $m$ is zero above $md$.
Filter the quotient by the weights $m<\lceil k/d\rceil$ and
use the homotopy sequences. This proves (3).

In particular every equality on $S^k$ in $F(V)$ holds in weight
$k$ for representatives of that weight. After projection to
$G_N$ it suffices that the equality hold at two, since the
successive quotients have elementary homotopy groups. Thus we
may choose the homotopy in weight $k$ at the largest cutoff in
use, obtaining all lower homotopies by projection. A map on letters
$S^k\to\Gamma_k G_N$ extends freely from
$F(S^k)/\Gamma_{\lceil N/k\rceil}$. A homotopy on the letters
in weight $k$ extends with the same estimate.

For a sum on the letters, use the product of representatives
on a letter. Its free extension factors through the homomorphism
to the free group on a wedge of copies of $S^k$ sending a letter
to the product of its copies. Then substitute the representatives
on the different copies. After the Lyndon splitting, the individual
copies contribute their free extensions. Every other term factors
through the free extension of an iterated bracket on $S^{jk}$
of weight $jk$, with $j\ge2$. This follows by restricting the
substitution homomorphism to each bracket factor. Signs of
individual summands may be absorbed into a degree map on the
letter sphere. We apply this argument only at a fixed finite
cutoff, so it terminates by increasing weight.

## A projection lemma

An ordinary bracket word $W_l$ of length $l$ on $L,R$ denotes
the corresponding map $S^l\to F(V)$. Brackets are Samelson
products, using the usual graded signs. Suppose a map
$S^k\to\Gamma_kG_N$ is obtained from a sum of terms
$$
                  W_l f,\qquad f:S^k\to S^l,\quad l\ge3,       \tag{4}
$$
by lifting to weight $k$ before projection. The lift exists by
(3). We claim that **the projection $p$ after its free extension
is zero on homotopy groups**.

First take a pure bracket $W_l$ with $k=l$. We use the elementary
collection fact that it is a sum of standard Lyndon brackets and
squares $[Z,Z]$ of standard Lyndon brackets, at two. For clarity
a proof is given below. A standard Lyndon bracket of length at
least three projects to zero on free extension, by the splitting
itself. A square factors through the factor of $Z$, since the
inner commutator has weight two there. The only possible exceptional
factor is $Z=C$. In that case the square is null, since the
Whitehead square in $S^3$ is zero. This null also lifts by (3).
In extending the sum of these terms, every mixed term is again
a pure bracket on $L,R$ of strictly larger length, up to signs
on its sphere. Descending induction from $l\ge N$ proves the
claim for pure brackets.

Next, a single term in (4) factors after free extension through
the free extension of $W_l$. Indeed compose $f$ with the inclusion
into $F(S^l)$ and lift it to weight $\lceil k/l\rceil$ by (3).
The composite on letters has weight at least $k$, and by (3)
represents the required lift. Finally, each mixed term of the
sum in (4) again has the form (4). Its ordinary bracket is
obtained by bracketing the $W_l$ and precomposing by the smash
of the corresponding $f$. This uses naturality of the Samelson
product on its two input spheres. It is an ordinary identity
before lifting, so (3) applies in the new dimension. Another
descending induction, now on $k$, proves the projection lemma.

### Collection with signs

Here are details for the graded case. Denote by $P(u)$ the
standard bracketing of a Lyndon word $u$, and allow also $P(uu)
=[P(u),P(u)]$. Collect a bracket of two such expressions on words
$u,v$ into terms with words at least $\min(uv,vu)$. Use induction on
total length, and at the same length use descending lexicographic
order of this minimum. At an equal minimum treat first two Lyndon
words, then one square, then two squares.

For distinct Lyndon words order them $u<v$ by graded skew symmetry.
Equal words give a square. If $(u,v)$ is the standard split of
$uv$ we are done. Otherwise the standard split $u=ab$ has
$a<b<v$. These are the usual Lyndon split rules, using the longest
proper Lyndon suffix. Expand $[[P(a),P(b)],P(v)]$ by Jacobi.
The term with inner bracket on $b,v$ gives words at least $abv$,
and equality at the next collection step can only be the bracket
on $a,bv$, since $bv$ is Lyndon. This has a shorter first word,
which we treat first among such ties. For the other term both
$bav$ and $avb$ exceed $abv$, since $ab<ba$ and $bv<vb$.
This proves the required induction for two Lyndon inputs.

For a square on $p$ bracketed with $v$, Jacobi expresses the
result as a signed multiple of the bracket on $p,[p,v]$.
If $p=v$ is Lyndon the triple is zero at two by Jacobi.
Otherwise the new minimum is at least $\min(ppv,vpp)$, since
$pvp$ lies between these two words. For $v$ Lyndon distinct
from $p$, the earlier minimum $\min(pv,vp)$ of the inner
bracket is Lyndon, so a square in its expansion would strictly
increase that minimum. Thus an equal-minimum tie uses two
Lyndon inputs. For $v$ a square any tie uses at most one square
after expanding the inner bracket. This proves the collection
claim, allowing any graded signs. One applies the two-input
claim recursively to an arbitrary bracket word.

## The three colours in the Hopf insertion

Compute $H_1\widetilde\eta$ using the homomorphism from $F(S^1)$
to $F(V)$ sending a letter to the product of its two copies,
followed by $p$. On the generating $S^2$ of the original input,
the map before $p$ is the sum of
$$
             A=\widetilde\eta_L,\qquad
             B=\widetilde\eta_R,\qquad \pm C .
$$
Indeed its adjoint is $\eta_2$ followed by pinch of $S^2$.
The [degree-three Hilton formula](../prime2-dec20/identities/commute.md)
gives the three terms. The equality holds in weight two by (3).
Choose the orientation of $\eta_2$ to make the sign on $C$ positive.
Reversing that orientation gives the same conclusion after $J_s$,
by $2J_s=0$ and the loop-target argument below.

Use the three-colour splitting on these copies of $S^2$. The
single colours $A,B$ have zero projection and $C$ contributes
the identity. In the mixed terms **only the bracket of $A,B$
can contribute**. To check this it is enough to work on their
generating spheres before free extension.

* The ordinary bracket of $A,B$ on $S^4$ is, by Hilton–Milnor,
  a sum of mixed words of lengths two through four with sphere
  coefficients. The unique length-two term is $C f$ where
  $f:S^4\to S^2$ has suspension zero or $\eta_3^2$.
  Indeed the adjoint component belongs to
  $\pi_5 S^3=\langle\eta_3^2\rangle$, which is a suspension.
  The length-three components are in $\pi_5 S^4$ and are
  suspensions too. The length-four coefficients are degrees.
* Bracketing two terms $W_l f$ uses the smashed coefficient
  as in the projection lemma. Bracketing one of them with $A$
  or $B$ first uses the ordinary universal bracket of $\eta_2$
  with the identity of $S^{l+1}$ in the wedge $S^2\vee S^{l+1}$.
  In degree $l+3$ its only mixed summands for $l\ge2$ are the
  first bracket with coefficient in $\pi_{l+3}S^{l+2}$ and
  the word with two copies of the first inclusion and one of
  the second, with a degree coefficient. Both coefficients are
  suspensions. Substituting $W_l$ therefore gives terms of
  lengths at least $l+1$. Precompose on the second input by $f$
  using the smash as before.

It follows inductively that every other mixed Lyndon word on
$A,B,C$ gives a sum of the form (4). For the bracket $[A,B]$
itself, use one copy at most of $C f$ above. In freely extending
its sum with the longer terms, all mixed brackets have length
at least three on $L,R$, hence are covered by the projection
lemma. All identities used here lift in exactly the input weight
by (3). Thus on homotopy groups
$$
                U=1+\epsilon\,B_2 H_2,\qquad
                         \epsilon\in\{0,1\}.                  \tag{5}
$$
Here $B_2$ is the free extension of an adjoint of $\eta_3^2$
in $\Gamma_2F(S^2)$, which exists by (3). The $[A,B]$ projection
in the three-colour splitting is $H_2$ by deleting the third
colour. Order the two retained colours as in the James–Hopf map.
The input cutoff $N/2$ in (5) goes to $N/4$ under $H_2$ and
back to $N/2$ under $B_2$, where $N=2^{s+2}$. The stage with
trivial mixed factor uses the zero term.

## The loop target

The composite $J_s B_2$ extends a letter map
$S^4\to\Omega\Gamma_4 F(S^2)$ representing $\eta_3^3=2\nu'$
at two, by the [low identities](../prime2-dec20/identities/operations.md).
This equality holds in weight four. Indeed
$F(S^2)/\Gamma_4$ has zero homotopy in degrees five and six.
Weights one and two satisfy the dimension estimate above, and
weight three is acyclic by the [sphere layer calculation](../74-theory/finite.md#the-accelerated-stages).
Thus we can lift $\nu'$ in weight four and represent $J_s B_2$
by extending twice this lift on letters.

For letter maps into $\Omega\Gamma_r$ the free extension of
their sum acts by the sum of the extensions on homotopy groups.
Indeed all mixed brackets are null with their required weights.
Reparametrize two loop inputs to have disjoint supports. Their
commutator then vanishes, and the homotopy of the commutator stays
in the sum of their weights. Insert this null in any larger
bracket and extend freely. The substitution argument of the
first section proves the assertion. In particular $J_s B_2$ acts
by twice a homomorphism. Since $2H_2=0$ by the
[finite sign argument](../74-outgoing/finite-hopf.md), (5)
proves (1). All splittings, substitutions and homotopies in this
calculation respect projection from a chosen top cutoff. The same
proof on fibres uses the product splitting of the fibres and
additivity on their homotopy groups. For sufficiently suspended
finite sources the same argument uses the abelian group of maps
from the source. Every induced map preserves that addition, and
pointwise multiplication of maps into a group gives that addition.
The homotopies used to kill the mixed terms are based, so they
apply to these mapping groups as well.

Finally use (3) of [the power calculation](../74-theory/power.md)
to obtain the first equality in (2). For the second, on the
appropriately looped groups use $E^2 U\phi=\pm2$ from that
calculation. Then
$$
       \pm 2q=q E^2 U\phi=(\Omega c_{s+1})_* J_s U\phi
                     =(\Omega c_{s+1})_* J_s\phi=0
$$
by exactness. These conclusions use the finite comparison maps
specified there. They do not identify arbitrary raw ordinary
intervals with accelerated ones.
