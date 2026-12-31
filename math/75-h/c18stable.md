# The leading stable symbol in filtration 18

Continue with the [notation for a five-sphere source](c19stable.md)
and use the [algebraic EHP hypotheses](../74-theory/lambda.md).
If $z$ has degree 201 on $C[18,30]$, then
$$
            \sigma z_{18}\in\langle S(196,18)[8]\rangle .
$$
The ambiguity here is the ordinary stable Hopf image of $Z_{19}$.

## A preimage of the right Hopf comparison

Write $L=\Lambda(3)$, $H=H_2$, $J=L_1$, and $h=R_0$ for right
multiplication by $\lambda_0$. Use the chain maps and derivation
$D_3$ of the [lambda calculation](../74-theory/lambda.md#the-cone-of-j).
On $L$ write $R=\lambda_1 H$. This is the primary map of the
[weight-two extension](../74-theory/power.md#a-correction-in-the-left-product)
after $H$, using left composition on layers as for $J$.
In positive stem there is a cochain identity
$$
               L_0=JR.
$$
Indeed the only leading letters are $\lambda_1,\lambda_2$.
The first gives zero and $\lambda_0\lambda_2=\lambda_1^2$.

Take the ordinary Moore parameter with bottom degree $n$ and
top degree $n+1$. For its lambda cochains write $(x,u)$ in
bottom and top order, with differential $(dx,du+hx)$.
The formula
$$
                      P(x,u)=H(D_3 x+u)
$$
is a cochain map with values in $\Lambda(5)$, lowering the
filtration by one. In fact $dD_3+D_3d=L_0+h$ and $H L_0=0$.
For a cocycle in positive stem we have
$$
                 d(D_3 x+u)=J R x,\qquad \phi P(x,u)=R x
$$
on cohomology by the cone formula.

## Primary comparison to the stable sphere

Postcompose $P$ with stabilization. In the free lambda resolution
the coefficient of $Sq^r$, for $r\ge1$, on the Moore parameter is
$$
   (x,u)\longmapsto
   (x\lambda_{r-1},u\lambda_{r-1}+x\lambda_r).
$$
The extra term is the contraction against $\xi_1$ on $Sq^{r+1}$,
by [the Cartan rule](../57-moore/#the-comparison-on-two-units).
Applying $P$ gives $P(x,u)\lambda_{r-1}$. Indeed $H$ respects
the right coefficients and
$$
 D_3(x\lambda_{r-1})=(D_3x)\lambda_{r-1}+x\lambda_r
$$
by the derivation rule and $D_3=D+\lambda_3 H$. This is used in
the range of the free right coefficients, with a spare degree on
the bottom copy for the contraction.

Consequently the comparison has primary matrices in minimal
coordinates as well. The upper restriction is $F=\sigma H$.
Write $G$ for the additional matrix from the bottom copy of the
Moore source. With $d$ the ordinary primary matrix and $V$ its
contraction against $\xi_1$, the equations into the stable
primary matrix $d'$ are
$$
                 d'F=Fd,\qquad d'G=Gd+FV .
$$
Indeed the two-cell Cartan rule transfers the Moore differential,
the contractions and all changes to minimal bases. No scalar
normalization on $G$ is needed. In the lower equation use the
primary squares one degree shorter than for $F$. The checker
imposes only equations up to excess $n+s-3$ on the bottom and
$n+s-2$ on the top, for source units of absolute degree $n$ in
filtration $s$. These truncated equations persist under the
resolution comparisons since contraction lowers excess by one.

## Application

The symbol $y_{19}$ of $y=\phi z$ is in the raw plane spanned
by 8 and $23+\epsilon\,8$ by the
[bound through 23](adj199.md#the-image-under-the-right-hopf-product).
Both occur as primary $R$ images from $X_{19}$. Right multiplication
by $h_0$ on $X_{19}$ is identically zero. Hence for any such
image choose a Moore cocycle with that bottom. The
[primary check](c18comp.py) gives zero on the first three
coordinates of $S(196,18)$ for every bottom input of $G$.
Changing the top adds $\sigma H Z_{19}$, contained in unit 8
by the [stable comparison](c19hopf.py). Since $z_{18}$ differs
from $P(x,u)$ by another such Hopf image on page two, the claim
follows.

## Replay

    python3 -B math/75-h/c18comp.py
