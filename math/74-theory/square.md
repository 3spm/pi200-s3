# Double suspension followed by the finite boundary

Use the [accelerated stages](finite.md) and the [choice of diagonal
null](power.md) throughout. With the notation
$$
    A=Q_s^3,\qquad D=Q_{s+1}^2,\qquad B=Q_{s+1}^3,\qquad C=Q_s^5
$$
we have $E^2:A\to\Omega^2 C$, $P:\Omega^2C\to D$ and the
identification $\widetilde\eta:A\to D$ in high degrees.
Set $\phi=\widetilde\eta^{-1}P$ on these groups. We prove
$$
                 \boxed{\phi E^2=2.}                           \tag{1}
$$
This holds at every accelerated stage, including on the fibres
of projections between stages, and for maps out of sufficiently
suspended finite sources. The direction of the boundary in (1)
is opposite to the [formula involving $H_1$](power.md).

## Two nullhomotopies

Use the free group on $V=S^1_1\vee S^1_2$ and the homomorphism
$$
 \psi:F(S^1\wedge S^1)\longrightarrow F(V),\qquad
       x\wedge y\longmapsto [x_1,y_2].
$$
Let $d:V\to S^1$ be the fold and $L=F(d)\psi$.
All of these constructions work with cutoff $2^{s+1}$ in the
domain and $2^{s+2}$ in the target of $\psi$, by the weight of
the bracket. Using $S^1=\mathbb R\cup\{\infty\}$ write
$\tau_{u,v}:V\to S^2$ for the map on the two summands with
suspension parameters $u,v$, respectively.

The map $EL:A\to\Omega B$ has a null using
$F(\tau_{u,v})\psi$ on a closed hemisphere in the compactified
$(u,v)$-plane bounded by the diagonal. The whole family is
constant at the edges where $u$ or $v$ is the basepoint, since
one of the inputs of each bracket then vanishes. One explicit
parametrization is to translate the diagonal along its normal
from distance zero to infinity. On applying $H_2$ this gives
one null of $(\Omega H_2)EL$. The other is the diagonal null
used in defining the equivalence of $D$ with the homotopy fibre
of $\Omega H_2$. Use the **same** hemisphere in that definition.

The difference of these nulls is a map
$\Delta:A\to\Omega^2 C$ with $P\Delta=L$ up to sign on mapping
groups. Indeed the point of the homotopy fibre representing $L$
has first coordinate $EL$ and second coordinate the diagonal null.
Move its first coordinate to the basepoint by the displayed
null of $EL$. The resulting loop is the two nulls glued on the
boundary, with orientation depending on the convention for $P$.

## Evaluating the difference

Denote by $H_V:F(V)\to F(V\wedge V)$ the natural two-letter
projection used in [the accelerated sequence](finite.md).
By naturality both fillings are obtained from $H_V\psi$. On
one hemisphere apply $F(\tau_{u,v}\wedge\tau_{u,v})$. On the
other apply $F((\sigma_u d)\wedge(\sigma_v d))$, where
$\sigma_u x=u\wedge x$. These agree for $u=v$.

Split the target of $H_V$ by the four summands
$11,12,21,22$ of $V\wedge V$. Use the ordered
[weighted bracket decomposition](../prime2-dec20/powerlift/#filtered-doubling),
with the same proof on an alphabet of four colours. Its two
copies on the hemispheres glue factor by factor, since the
specializations agree on the diagonal. Here are the four
single-colour projections of $H_V\psi$.

| Colour | Projection |
|---|---|
| $11,22$ | The constant map |
| $12$ | The identity |
| $21$ | The homomorphism $x\wedge y\mapsto(y\wedge x)^{-1}$ on generators |

To verify the table take the two copies of $V$ in the definition
of $H_V$ and apply the relevant retraction separately on each
copy, before the mixed bracket projection. The decomposition is
natural in separate maps of these copies. For $11$ or $22$ one
letter of each input bracket is trivial. For $12$ only the
bracket of the first letter in the first copy and the second
letter in the second copy remains. In $21$ those copies are
reversed, giving the inverse commutator. In both cases the
entire input word maps into that one mixed factor. We use the
convention with the first mixed factor given by $[a_1,b_2]$.
Changing its orientation changes the corresponding sign.

For a mixed factor of length $l\ge2$, each generator is an
iterated bracket on $l$ letters. The map on this factor is
obtained by inserting $2l$ circle parameters on the letters
and extending the resulting bracket freely. On the first
hemisphere the parameters on a colour $ij$ are
$(u_i,u_j)$ where $(u_1,u_2)=(u,v)$. On the other they are
$(u,v)$ for every colour. Both constructions agree on the
diagonal, and both send infinity to the basepoint in the
smash of the parameters. In particular a mixed factor uses
both indices, since at least two distinct colours occur.
This gives a based parameter map $S^2\to S^{2l}$. It is null
by dimension. For every value of the smash parameter the
bracket takes values in weight $l$. Thus the null of the
parameter map gives a compatible null after free extension at
all cutoffs. This argument applies also to the whole word
within a factor, with the same $2l$ parameters for each
generator in it.

The two maps on colour $12$ are identical on the hemispheres,
so they give a null. On colour $21$ the parameter pairs are
$(v,u)$ and $(u,v)$. They cover opposite hemispheres once.
The homomorphism in the last row of the table is homotopic
compatibly with the cutoffs to the identity. On the generating
two-sphere it reverses the two circle factors and inverts,
giving degree one on $\pi_2 F(S^2)$. A based homotopy there
extends freely. After accounting for the interchange of the
middle circle coordinates as in [the power comparison](power.md),
the result on this factor is $\pm E^2$. The product over the
ordered factors therefore gives $\Delta=\pm E^2$ on mapping
groups. All the gluings and based homotopies are natural in
the cutoff. Sphere parameters may be represented on common
subdivisions as in the weighted decomposition.

Finally $L$ is the free extension of the Whitehead square
$[\iota_2,\iota_2]=\pm2\eta_2$. The homotopy to the Hopf
representative precomposed by degree two lifts to weight two,
since $F(S^1)/\Gamma_2$ is $K(\mathbb F_2,1)$. Thus
$L=\pm\widetilde\eta\,2$ by the filtered doubling argument.
This proves (1), since $4A=0$ on the indicated mapping groups.

## A lift of a double by an involution

Take the $t$ of [the power comparison](power.md) for a class $x$
of the three-sphere group through $s+1$, so
$$
        J_s t=2x,\qquad E^2 U t=eH_2 x,
        \qquad U=H_1\widetilde\eta .
$$
Now $2Ut=\phi E^2 Ut=e\phi H_2 x=0$ by (1) and exactness.
Here the suspended right product commutes with the boundary
map by naturality in the source. Since $U$ is an equivalence
on these groups, $2t=0$. In particular
$$
        \boxed{2A_{n+1,s+1}\subseteq
           J_s\big((I_s A_n)[2]\big),\quad
           I_s A_n=\operatorname{im}(A_{n,s+1}\to A_{n,s}).}    \tag{2}
$$
The one-step lift of $t$ uses injectivity of $J$ on accelerated
layers as in the power comparison. The same statement holds
in the ordinary minimal stages for image groups, by
[invariance of doubles](finite.md#what-passes-through-the-ordinary-comparisons).
The inclusion holds with both sides restricted to classes of
filtration at least $a$ if the doubles on the left have halves
of filtration at least $a$. Indeed apply the argument to the
fibre of projection to the stage through $a-1$ on the left
and through $a-2$ on the right. This gives a preimage starting
at least at $a-1$. To raise the start to $a$, note that $2x$
is zero on the initial layer. Thus $J$ on the initial layer
of the preimage is zero and injectivity gives the desired
vanishing there. The one-step lift can retain this start by
the same argument. On restriction to the absolute image groups
the filtration is recovered by taking kernels of projections.
