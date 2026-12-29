# A finite EHP sequence and bounds on all finite doubles

Use the accelerated mod-two lower central towers on the looped
spheres, and the [ordinary comparison hypotheses](../55-joint21/power.md)
when passing to the ordinary tower. In high degrees the result is
$$
 \boxed{4\pi_n P_{\le s}(S^3)=0,\qquad
        8\pi_n P_{\le s}(S^5)=0}
                                                               \tag{1}
$$
for **every** absolute cutoff $s$, including in the ordinary minimal
tower. We first give exact sequences at the individual accelerated
stages, with a Moore formula for the whole subgroup of doubles on
the five-sphere. Only certain groups, including all the subgroups
of doubles, need to be identified along the comparison.

## The accelerated stages

For a pointed simplicial set $K$ write $F(K)$ for the free
simplicial group and $\Gamma_r$ for its mod-two dimension filtration.
Set
$$
       Q_s^m=F(S^{m-1})/\Gamma_{2^{s+1}},\qquad Q_{-1}^m=* .
$$
These are stages on $\Omega S^m$. For $m\ge2$ and $t\ge0$ we have a
homotopy fibre sequence, compatible with cutoff maps,
$$
 Q_t^m\xrightarrow{E}\Omega Q_t^{m+1}
       \xrightarrow{\Omega H}\Omega Q_{t-1}^{2m+1}.           \tag{2}
$$
The same holds on taking the homotopy fibres of the projections
between any two cutoffs.

Here are details concerning the nullhomotopy and the layer
calculation in (2). Use the suspension with parameter $u\in S^1$
given by applying $F$ to $\sigma_u:x\mapsto u\wedge x$.
It preserves weight and is the usual suspension on homotopy.
For $H$ take the two-letter projection of
[Curtis, §11.4](https://math.mit.edu/~hrm/palestine/curtis-simplicial-homotopy.pdf#page=87).
This is the free homomorphism taking a letter to the product
of its two copies followed by projection to the first mixed basic
commutator in the Hilton–Milnor decomposition. A basic word of
length $l$ multiplies weights by at least $l$ under inclusion, and
in a cutoff at $r$ the corresponding factor uses cutoff
$\lceil r/l\rceil$. This follows from the
[weighted splitting](../prime2-dec20/powerlift/#filtered-doubling)
by taking associated graded, with the usual free Lie decomposition
for the basic words, then adjoining one central weight at a time.
In particular $H$ descends as stated. Equivalently use the
[weight estimate of Pavutnitskiy and Wu, Corollary 3.9 and Theorem 3.10](https://msp.org/agt/2019/19-1/agt-v19-n1-p03-s.pdf#page=21)
for the combinatorial map.

For each parameter one has
$$
 H F(\sigma_u)=F(\sigma_u\wedge\sigma_u)H.
$$
The right side with independent parameters $u,v$ on the two
letters factors through $S^1\wedge S^1$. A based null of the reduced
diagonal of $S^1$ therefore gives the required nullhomotopy,
simultaneously at all cutoffs. One can use a common subdivision
as in the weighted splitting. The replacements of sphere models
are harmless by the free restricted Lie description on associated
graded and homotopy invariance in simplicial vector spaces.

On the layer at $t$, projection to the first weight $2^t$ is
a weak equivalence, since the intermediate weights of a sphere have
zero homotopy by [Curtis, §§7.8–7.12](https://math.mit.edu/~hrm/palestine/curtis-simplicial-homotopy.pdf#page=63).
The homotopy groups are the admissible words of $\Lambda(m)$ of
length $t$. Suspension on layers is the suspension of the free
restricted Lie functor, namely inclusion. In these coordinates $H$
deletes a leading $\lambda_m$ and is zero on all other admissible
words, as in [Curtis, §§11.1 and 11.4](https://math.mit.edu/~hrm/palestine/curtis-simplicial-homotopy.pdf#page=83).

To check the last statement at the level of layers, use the
[restricted Lie action and decomposition of §8](https://math.mit.edu/~hrm/palestine/curtis-simplicial-homotopy.pdf#page=68).
On leading weights the input letter goes to the sum $a+b$ of
the degree $m$ letters of the two copies. The operations
$\lambda_i$ are additive below the degree of the input. Once a
letter is strictly below that degree, admissibility keeps all
later operations strictly below their input degrees. Thus the
only initial part requiring calculation is a string
$\lambda_m\lambda_{2m}\cdots\lambda_{2^{j-1}m}$, acting by
$j$ successive restricted squares. For $j\ge1$ its mixed
two-letter coordinate is the $(j-1)$-fold restricted square of
$[a,b]$. Indeed for this coordinate we can quotient the free
restricted Lie algebra on $a,b$ by the span of the restricted
powers of ordinary Hall brackets of length at least three.
This is a restricted ideal since brackets of restricted powers
expand into ordinary brackets of the full length. In the quotient
the first square gives $a^{[2]}+b^{[2]}+[a,b]$, and the terms
commute in every subsequent square. The remaining operations
are additive and natural under inclusion of each basic factor,
giving the claimed deletion. The summands on the mixed bracket
are independent by the same free Lie decomposition.

It follows that on homotopy of the layers the sequence is short
exact in each degree, with the evident zero last term for $t=0$.
The chosen nullhomotopy now gives an equivalence from the first
layer to the homotopy fibre on the other two. Induct on $t$, taking
fibres of the vertical maps in the diagram for consecutive cutoffs,
to obtain (2). The spaces involved are connected, with no component
problem for these fibres since $2m+1\ge5$.

## The finite left product

Take a representative $\alpha:S^2\to\Gamma_2 F(S^1)$ of the
adjoint of $\eta_2$. This is possible since the quotient is
$K(\mathbb F_2,1)$. Its leading weight is $\lambda_1$.
One can check nonvanishing without normalizing any Hopf map.
For the usual simplicial circle with edge $z$, the commutator
$[s_0 z,s_1 z]$ has all faces trivial. Its leading weight
projects under the two-letter comparison to the shuffle
fundamental class on the smash of the two circles, modulo two.
Indeed expanding the commutator of the sums of the two copies
gives the two crossed terms. Thus the map on $\pi_2$ to weight
two is nonzero, so is nonzero on the integral generator.

Extending $\alpha$ freely gives
$$
       \widetilde\eta: Q_s^3\longrightarrow Q_{s+1}^2 .
$$
The leading weight map on layers is left composition by
$\lambda_1$ by Curtis §7.8. This identifies every group in
degrees $\ge2$ on layers, since the positive-stem words in
$\Lambda(2)$ are precisely $\lambda_1\Lambda(3)$. The missing
word $\lambda_0^{s+1}$ is in degree one. The same identification
holds on $\pi_i$, $i\ge2$, of the stages by induction starting
with $*\to Q_0^2=K(\mathbb F_2,1)$. In the induction at $i=2$
the source layer has trivial $\pi_1$, so by naturality and the
induction hypothesis the connecting map to $\pi_1$ of the target
layer is zero. This gives the required isomorphism there too.

Write
$$
 A_{n,s}=\pi_{n-1}Q_s^3,\qquad C_{n,s}=\pi_{n-1}Q_s^5,
 \qquad J_s=E\widetilde\eta:Q_s^3\longrightarrow\Omega Q_{s+1}^3 .
$$
On actual homotopy the left product is $E(\eta_2 x)=\eta_3 Ex$.
For high $n$ the sequence (2) at $m=2$ gives the exact sequence
$$
 A_{n+2,s+1}\xrightarrow{H}C_{n+2,s}
 \xrightarrow{\phi_s}A_{n,s}\xrightarrow{J_s}A_{n+1,s+1}
 \xrightarrow{H}C_{n+1,s}.                                    \tag{3}
$$
We use the connecting homomorphism of (2) followed by the inverse
of $\widetilde\eta$ to define $\phi_s$.

At these cutoffs $2H=0$ by the [filtered sign argument](../74-outgoing/finite-hopf.md).
Also $2J_s=0$. Indeed by [filtered doubling](../prime2-dec20/powerlift/#filtered-doubling)
twice the input can be represented by applying $F$ to degree two
on $S^2$. The resulting map on letters into $\Gamma_2F(S^1)$
is homotopic, up to sign, to
$$
       S^1\wedge S^1\longrightarrow\Gamma_2 F(S^1),
                  \quad x\wedge y\longmapsto [x,y].
$$
This uses the Whitehead square $[\iota_2,\iota_2]=\pm2\eta_2$
and the isomorphism on $\pi_2$ induced by inclusion of $\Gamma_2$.
The homotopy extends freely respecting the weight bound. After $E$
the displayed commutator becomes $[u\wedge x,u\wedge y]$. Replacing
the second $u$ by an independent $v$ again gives a family indexed
by $S^1\wedge S^1$ which extends freely with the same weight bound.
The null of the reduced diagonal proves the assertion.

Now $2A_{n+1,s+1}\subseteq\ker H=\operatorname{im}J_s$, and
$2J_s=0$ gives the first bound of (1). At $s+1=0$ that bound
already follows from the single elementary layer. The second
bound follows by applying $\phi_s$ and using $2H=0$ in (3).
The same proof works in the accelerated tower after taking
fibres of projections, and for maps out of sufficiently suspended
finite sources, since the homotopies used above respect all
cutoffs and the Hopf identification is an equivalence on the
simply connected covers.

## The Moore formula at finite cutoffs

Let $V=\ker J_s\subseteq A_{n,s}$, $C=C_{n+2,s}$. Define a
homomorphism on this kernel by
$$
               L_s(\phi_s z)=2z .
$$
This is well defined because $2H=0$, and compatible with restriction
to earlier cutoffs. Thus $\phi_s L_s=2$ on $V$ and
$L_s\phi_s=2$ on $C$. This is the part of the double suspension
identity needed for the rank calculation. The notation distinguishes
it from a specified double suspension on the entire stage.
On actual classes lifting from the fibre the formula is the
[ordinary double suspension formula](../prime2-dec20/identities/power.md).

For $x\in V[2]$ take an extension of $x$ to the mod-two Moore
space, apply $J_s$ and write the result as a pinch of
$K_s x\in A_{n+2,s+1}$. Then
$$
            L_s x=H K_s x .
$$
Indeed apply the [Moore lifting lemma](README.md#an-exact-kernel-identity)
to the homotopy fibre of $J_s$ using (2). The map on the fibre
induced by $\widetilde\eta$ is an isomorphism on high homotopy
groups. The connecting homomorphism is $H$ up to sign. The pinch
ambiguity consists of doubles, and changing the extension adds an
image of $J_s$, so $K_s$ is unambiguous modulo $J_s$ by (3).
Consequently for $k\ge1$
$$
 \begin{aligned}
  2^k C&=L_s(2^{k-1}V),\\
  2^k C\cap\operatorname{im}H&=H K_s((2^{k-1}V)[2]),\\
  \ell(2^k C)&=\ell(2^k V)+
         \operatorname{rank}(K_s\bmod J_s\mid_{(2^{k-1}V)[2]}).
 \end{aligned}                                                   \tag{4}
$$
Apply $\phi_s$ to the first line to obtain the other two.
Here $\ell$ denotes log-order. This proves the finite analogue
of the [primary rank formulas](lambda.md#moore-coordinates-and-the-whole-image).

## What passes through the ordinary comparisons

Let $D_s$ denote a homotopy group at the absolute stage through $s$
of a tower with elementary layers, and put
$$
                  I_s D=\operatorname{im}(D_{s+1}\to D_s).
$$
A map of such towers inducing an isomorphism from page two identifies
the $I_s D$ by the [image argument](../74-outgoing/finite-hopf.md#what-transfers-to-the-ordinary-filtration).
It also identifies the subgroups
$$
                         2D_s\subseteq I_s D .                    \tag{5}
$$
Indeed the obstruction to lifting one layer is killed by two,
proving the inclusion and hence injectivity. For surjectivity
project a prospective half to $I_{s-1}D$ in the target tower.
Lift its preimage through stage $s$ of the source tower. Its image
differs from the prospective half by a last-layer element, killed
by two. The same argument applies to halves starting at any fixed
filtration, since the isomorphisms of the image groups commute with
projections and preserve their kernels. If the half starts on the
last layer its double is already zero. At $s=0$ use $2D_0=0$.
This proves (1) for ordinary stages under the stated comparisons.
It also proves invariance of the ranks of the higher powers in (4).

There is an **exact** part of (3) on one-step images. In the notation
of (3), using $I_s$ in the indicated dimensions, it is
$$
 I_s A_n\xrightarrow{J_s} I_{s+1} A_{n+1}
         \xrightarrow{H} I_s C_{n+1} .                         \tag{6}
$$
For a middle class killed by $H$, take a lift one step farther.
Its $H$-image comes from the terminal layer of the five-sphere.
On layers $H$ is onto by deletion of the first letter. Subtract
the image of a terminal class of the three-sphere to obtain a
lift killed by $H$. Now use (3) one step farther and project.
Thus (6) is exact in the middle and the kernel contains
$2A_{n+1,s+1}$, including doubles of halves that fail to lift
the extra step. The maps on the ordinary image groups are the
ones transported along the comparisons. This does not require
that the whole sequence (3) be exact on raw minimal stages.

## Rank consequences for degree 200

Write $A_j=\pi_{200}P_{\le j}(S^3)$ for the ordinary minimal
stages, and write $G=\pi_{200}(S^3)_{(2)}$ as usual.
For the [restriction cokernel](../74-outgoing/cokernel.md)
we now have $4C_{20,27}=0$. In the notation of that calculation,
$2B\ne0$ implies $2(T/I)=0$. Indeed if $2(T/I)\ne0$ then
$2C_{20,27}$ contains a representative of the generator of $B/K$,
and doubling this representative generates $2B$.

For the two [late cuts](cuts.md), (5) gives
$$
       \dim 2A_{35}=b+2,\qquad\dim 2A_{36}=b
$$
in **either** tower. There are actually three independent
temporary directions in $\operatorname{im}J_{34}$.
Use $I=I_{35}A_{200}$ and the notation of [the late cuts](cuts.md).
By (6) this image contains $2a_3$ and $2a_4$, independent modulo the
actual image of $G$. In addition the
[terminal calculation](left.py) with the equations of
[§73](../73-doubles/#a-partial-class-in-stem-198) gives
$$
          J(Y_{34}[2])=X_{35}[4]\pmod{\langle8,32\rangle},
       \qquad J(Y_{34}[16])=X_{35}[32].
$$
These are the actual columns in the terminal subgroup of $I$
modulo its incoming boundaries. Indeed every terminal input in
minimal coordinates lifts one step and its image on this last
graded piece is given by the primary comparison modulo boundaries.
The accelerated leading map of $J$ is $\lambda_1$, identified
with that comparison in the [lambda proof](lambda.md#the-cone-of-j).
The extra direction with bit 4 has obstruction 4 through 37,
independent of the obstruction 128 on $2a_4$, and $2a_3$ is the
terminal unit 32.

The actual image of $G$ here is $G/T$ for a split involution $T$.
Projection is injective on $J\pi_{199}S^3_{(2)}$ since $H$ detects $T$.
It follows that
$$
 \boxed{\operatorname{rank}\big(J_{34}:I_{34} A_{199}\to I\big)
     \ge 3+\dim(J\pi_{199}S^3_{(2)})\ge b+3.}                   \tag{7}
$$
Since $\ell I=a+2b+3$, this bounds the rank of $H$ on $I$ by $a+b$.

For more local tests put $f_t=\dim H(F^t I)$ in $I_{34}C_{200}$,
and $\chi=\dim\langle\pi v\rangle$ in the [Moore test](cuts.md).
We have
$$
  \boxed{f_{30}\le 1+h,\qquad f_{34}\le1+S_{32}+S_{34},
        \qquad f_{35}\le1+\chi.}                              \tag{8}
$$
Indeed $F^{30} I$ is the sum of the actual image of $W$ and the
four-dimensional terminal group $K$. By (5), (6), and the terminal
columns, $H$ kills $2A_{35}$ and the terminal symbols 4 and 32.
The terminal group modulo those symbols is generated by 1 and
$v=X_{35}[21]$. By [the late cuts](cuts.md), $v$ modulo doubles
is represented by an actual class from $F^{32}G$. Thus only the
terminal symbol 1 can contribute beyond the image of $W$ modulo
actual doubles and $T$. For $F^{34}I$ the actual part comes from
$F^{34}G$ and adjoining $v$ can add at most $S_{32}$ beyond it.
This proves (8).

In particular independence of the two images of the terminal symbols
1 and 16 in $I_{34}C_{200}$ implies $\chi=1$ and hence $a+b\ge26$,
$a\ge23$ and $b\le4$. The highest possible value $f_{34}=3$ forces
$S_{32}=S_{34}=1$, giving $a+b\ge28$ and $b\le3$.
These implications are conditional. The ranks $f_t$ have not
been evaluated.

Run `python3 -B math/74-theory/left.py` and
`python3 -B math/74-theory/cuts.py` at the repository root for the
terminal matrices used in (7) and (8).
