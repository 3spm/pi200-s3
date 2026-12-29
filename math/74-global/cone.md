# Retaining a bottom restriction and a coextension together

The following elementary relative obstruction argument explains the
use of the stable comparison on a Moore source in [the lift](lift.md).
Use the [image groups of §66](../66-hidden19/#retaining-three-layers)
and the same finite-source hypotheses. Write $L[a,b]$ for relative
layers in either tower. All source maps here are taken sufficiently
suspended. In particular cofiber sequences give exact sequences of
abelian groups, and the relative constructions can be made in the
stable replacement.

Let $D=S^n$, $P=D\cup_2 e^{n+1}$, $A=S^{n+2}$, and
$f:A\to P$ a coextension of $\eta$. Write $i:D\to P$ for
the bottom inclusion. Use the exact triangle
$$
 C\xrightarrow{j=(j_D,j_A)}D\vee A\xrightarrow{(i,f)}P
   \xrightarrow{\lambda}\Sigma C .
$$
Collapsing the bottom cell and its cone shows
$C\simeq S^n\cup_\eta e^{n+2}$. The map $j_A$ is the top pinch,
and $j_D$ is zero on mod-two cohomology. On the bottom it has
degree two. Thus $j_A^*$ is injective on every single layer and
$j_D^*$ increases filtration by one in the sense of §66. The
same filtration shift holds for $f^*$.

Fix $c<a<l$. The input consists of a map $m$ on $P$ through $l$
retained through $l-1$, a bottom map $t$ through $l+1$ retained
through $l$, and a map $x$ on $A$ through $l+2$ retained through
$l+1$. More precisely take
$$
 m\in Q(c;a,l-1;l;P),\qquad
 t\in Q(c;a,l;l+1;D),\qquad
 x\in Q(c;a,l+1;l+2;A).
$$
One may use a later starting grade for $t$ or $x$ before the
inclusion into these groups. Suppose $i^*m=t$ through $l-1$ and
$f^*m=x$ through $l$, after adjoining layers down to $c$. Both
are equalities of image group elements, using the filtration
shift in the second one.

Choose representatives on the interval starting at $c$. We can
match $m$ to $(t,x)$ through $l$. Indeed the difference on $D$
at $l$ can be supplied by a layer-$l$ class on $P$, since
$i^*$ is onto on single layers and $f^*$ is zero there. Use the
resulting null of $j^*(t,x)$ through $l$ to take its relative
value at $l+1$. It is a first cycle on $C$, since $j_A^*x$
extends through $l+2$ and $j_D^*t$ also does, by the filtration
shift. Its second-page class is denoted by $\theta$.

## The ambiguity

Write $I_K(c;s)$ for the subspace of the second page at $s$ on
$K$ hit by connecting classes from $[c,s-1]$ on $\Sigma K$.
These are precisely the incoming symbols through the indicated
range, modulo first boundaries. The well-defined obstruction is
the class of $\theta$ modulo
$$
       j_A^* I_A(c;l+1)+ j_D^{(1)} I_D(c;l).
$$
Here $j_D^{(1)}$ is the shifted map on the second page. The
argument uses ordinary composition on the retained interval.

To verify the ambiguity, keep $t,x$ fixed. Changing $t$ only at
$l+1$ has zero effect, so this also treats its last free choice.
The difference of two nulls through $l$ is a class on $\Sigma C$
over $[c,l]$. Its pullback along $\lambda$ vanishes through $l-1$,
since the two $P$ maps agree there. By exactness, through $l-1$
it comes from a pair of maps $u_D,u_A$ on $\Sigma D,\Sigma A$.
The $u_A$ term extends through $l$. Indeed the obstruction on
$\Sigma C$ vanishes, $j_D^*$ is zero on the obstruction layer,
and $j_A^*$ is injective there. Use this extension for the $A$
term. For the other term use the automatic one-layer extension
after composition with $j_D$. The difference still to be supplied
is supported at $l$ and contributes only a first boundary.

The first term therefore changes the answer by an incoming symbol
from $[c,l]$ pulled back along $j_A$. The other changes it by the
shifted product of the incoming symbol of $u_D$ at $l$. This last
identity also follows by taking the connecting representative of
$u_D$ in $[l,l+1]$, composing with $j_D$, and lifting off its
zero first layer. The choice of this last lift is exactly a first
boundary at $l+1$. Conversely these two changes can both be made,
using the same two extensions as changes of null. A first boundary
itself is accounted for by a change supported at $l$.

It follows that vanishing in this quotient is equivalent to having
a map on $P$ through $l+1$ matching $t,x$ through $l+1$ and
agreeing with $m$ through $l-1$ on the interval starting at $c$.
Indeed a zero relative obstruction extends the chosen null, and a
null on $C$ is precisely the datum for a lift to $P$.

Every step is natural for maps of towers. Page-two isomorphisms
identify the input image groups, both incoming spaces and the
quotient on the output. Thus this obstruction transfers across
the same zigzags as in §66. In particular a filtered map with a
shift of $-1$ sends it to the obstruction with all indices
decreased by one. It suffices for the image of a single chosen
representative of $\theta$ to vanish on the second page.
