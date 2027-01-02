# The Moore endomorphism on the three obstruction rows

Use the hypotheses of [the two ranks](dr.md), including the comparison
on positive-gap images. Endpoints are inclusive. For an **absolute**
map $m:P_{200}\to B_{29}$ put
$$
   (P,B,T)(m)=(D i^*m,[1](\partial m)_{\rm top},\xi i^*m).
$$
Here the top test is at $X_{30}$ and uses the chosen Moore map. In
particular it need not factor through its bottom. Then the image
$U$ of the three rows is invariant under
$$
                  (p,b,t)\longmapsto (b,0,0).                    \tag{1}
$$
More precisely the coevaluation $N$ has a Moore lift on the
one-step images which induces this operation. The second entry of
(1) is the new test. The [previous comparison](h30comm.md) gives the
last entry for the same bottom.

## Constructing the lift

Work first on accelerated diagrams with enough loops, as in
[the coevaluation calculation](w.md#dualizing-the-moore-comparison-on-its-parameter).
Let $c$ be the sphere comparison and use the filtered lift
$\widehat R$ into the Moore parameter, subtracting $t\pi c$
if necessary so its primary top column $C$ is normalized to
$[1]C(X_{30})=0$. Here $t$ is the bit of [the top test](h30B.md)
and $\pi$ denotes pullback by a top pinch. Write $L$ for the
coevaluation of this normalized lift, so $L-c i^*$ represents $N$
modulo doubling the bottom. A double of the bottom is zero for
a map on the Moore source.

Let $M$ be the Moore spectrum with bottom $i$ and pinch $p$.
Use a coevaluation $\gamma:S^1\to M\wedge M$. Then
$$
                     2\gamma=(i\wedge i)\eta.
$$
Indeed apply $2\,1_M=i\eta p$ to the first factor and use
$(p\wedge1)\gamma=\Sigma i$, with any sign harmless here. Fix
this homotopy of suspended maps. Evaluate $\widehat R$ on a
Moore input $m$ with bottom $x$, retaining both Moore factors.
Composing with $\gamma$ gives $Lm$. The displayed homotopy
gives a path from $2Lm$ to $(Rx)\eta$. Use the diagram homotopy
$(Rx)\eta\simeq 2cx$ from
[the eta-null comparison](b30cone.md#a-comparison-with-the-bottom-fixed)
on the same free sphere parameter. This gives a null of
$2(Lm-cx)$ and hence a Moore map $\widehat N m$ with this bottom.
Use the sign in the difference matching the homotopy. Addition and
negation can be performed on a spare loop factor. These are based
maps on derived mapping spaces of the finite diagrams, using
the suspended representatives of the fixed parameter maps. For
example one may reserve a sphere factor of dimension 16 for
these constructions and suspend further to the required parameter
dimensions. This leaves the primary equations below in the stable
range on each single input.

On $m=\pi z$ the last path is constant, since $x=0$. The
remaining construction is $\widehat R z$ pulled back by a self-map
of the suspended Moore parameter. Indeed apply $p\wedge1$ to
the chosen homotopy for $2\gamma$. This is a null of twice the
bottom inclusion, hence specifies that self-map. It is the
identity on the bottom, thus also on the mod-two top by $Sq^1$.
This proves that the entire column on pure tops agrees on primary
operations with $\widehat R$. This assertion concerns that column
alone and needs no multiplicative structure on $M$.

## The remaining primary row

Write $D_0$ for the ordinary primary matrix here, $\delta$ for
contraction dual to multiplication by $\xi_1$ in the dual
Steenrod algebra. Normalize the target by the primary comparison
$c$ on both Moore copies, with its Cartan term, as in
[the primary equations](b30cone.md#necessary-primary-equations).
The differential on Moore sources and the matrix of $\widehat N$
are respectively
$$
 \begin{pmatrix}D_0&0\\ \delta D_0&D_0\end{pmatrix},\qquad
 \begin{pmatrix}C+\delta R+1&R\\ V&C\end{pmatrix}.
$$
For the first row both middle terms come from the coevaluation,
as in [the two primary readings](h30B.md#the-two-primary-readings).
This formula includes positive operations by Cartan. The matrix
commutes with the indicated differential. With $[D_0,F]=D_0F+FD_0$,
$$
 [D_0,R]=0,\quad [D_0,C]=(\delta D_0)R,\quad
 [D_0,V]=(\delta D_0)(C+\delta R+1)+C\delta D_0 .
$$
Consequently $T'=V+\delta C+\delta^2 R$ satisfies
$$
                [D_0,T']=\delta D_0+R\delta^2D_0.
$$
Indeed $\delta$ and $\delta^2$ are derivations for composition
over the binary field. Thus the five single equations in
[the cone computation](b30cone.py) apply to $T'$ itself. They
force $[1]T'(Y_{30})=0$. Also $[1](\delta C+\delta^2 R)(Y_{30})=0$
by the $Sq^1$ and $Sq^2$ entries of the two-cell comparison.
The normalization by $t$ has no positive entry. Hence
$[1]V(Y_{30})=0$.

Apply the comparison to the image through 28 of lifts through
29 and choose any resulting Moore lift through 29. The obstruction
at 30 is natural modulo first boundaries by
[the connecting argument](w.md#applying-the-operation-to-an-obstruction).
The top bit has no first boundary, since $Sq^1$ from $X_{29}$ misses
it. Its value is zero by the two lower blocks. The bottom gives
$P=B(m)$ by the first row, and $T=0$ by [the commutation
calculation](h30comm.md). This proves (1).

## Consequences for the rank

Write $m_0=\dim U$. The [quotient calculation](quotient23.md)
and [two ranks](dr.md) give
$$
 m_0=\ell M(29)/M(31)=31-a-b+h-S_{30}
     =\operatorname{rank}(P,T)+1-S_{30}.
$$
Here $\ell$ means binary log-order of the quotient. Indeed the rank
of the three rows is $d-r'+\operatorname{rank} T$, and
$\operatorname{rank} T=\ell(2Q)$ by the relative doubling formula.

If $B$ is nonzero, (1) supplies $(1,0,0)$ and so $P$ is
independent of the other two rows. This proves the tests
$$
 \boxed{\begin{aligned}
 m_0\ge2&\iff B\ne0\text{ or }\operatorname{rank}(P,T)=2,\\
 S_{30}=1&\iff B=0\text{ or } B=T,\\
 m_0=3&\iff B,T\text{ are independent}.
 \end{aligned}}
$$
For the second equivalence use $S_{30}=0$ exactly when the rank
on $\ker T$ of $P,B$ is two. In particular the plane $B=T\ne0$
is a genuine algebraic exception to using $B\ne0$ alone to
decide $S_{30}$. In this case $T$ vanishes on every bottom starting
at 18 or later, by [the late-start vanishing](h30B.md), since
$B=T$ excludes a nonzero ordinary bit at 30 on a pure pinch.

Run `python3 -B math/75-h/nend.py` at the repository root.
The check replays the relevant primary rows, enumerates the eight
invariant subspaces and checks the four rank counts $9,9,9,5$
and the two threshold counts $13,12$. These are conditional
counts. No value of a row has been assumed.
