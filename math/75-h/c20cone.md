# The primary stable image at 20

Use the [algebraic EHP sequence](../74-theory/lambda.md) and
the [boundary bound at 20](at20.md). Write $Y_s=U(199,s)$,
$Z_s=U(201,s)$ and $L_s=S(196,s)$ in the original coordinates.
Suppose $c$ has degree 201 on the five-sphere on $[20,31]$, and
write
$$
               (\phi c)_{21}=6a+24b\quad\text{in }Y_{21}.
$$
Then the **raw** stable symbol is
$$
                      (\sigma c)_{20}=18b\quad\text{in }L_{20}.
$$
This value is prior to any connecting changes.

## A comparison homotopy

Use $F=\sigma H$ and $J$ as in the
[primary comparison](../74-theory/j34.md). In the free lambda
resolution write $j$ for left insertion of $\lambda_1$ and $f$
for removal of a leading $\lambda_2$ followed by stable inclusion.
These formulas commute with the differential and right
coefficients in the retained range. For $j$ this is
[the cone comparison](../74-theory/lambda.md#the-cone-of-j).
For $f$, right multiplication preserves the kernel $\lambda_1
\Lambda(3)$, and on $\lambda_2 w$ gives the right product on $w$
after projection. Here the right coefficients have ample room in
the instability bounds. In particular $f j=0$.

Use comparison maps $i,p$ between the minimal and lambda
resolutions, with $i$ in the direction from minimal to lambda
cochains. Let $d$ denote the differential on each, using the
appropriate resolution. On the intermediate ordinary resolution
take $T$ with $dT+Td=1+ip$. Write
$$
                  J=p j i,\qquad F=p f i,\qquad K=p f T j i.
$$
The outer comparison maps use the indicated source and stable
target. Then $K$ satisfies
$$
                           dK+Kd=FJ.                            \tag{1}
$$

The comparison maps and homotopy are taken on free resolutions,
so (1) applies to the individual Steenrod coefficients. For
operation degree $u$ the columns have bidegrees
$$
\begin{array}{rcl}
 J:U(n,s)&\to&U(n+1+u,s+1),\\
 F:U(n,s)&\to&S(n-5+u,s-1),\\
 K:U(n,s)&\to&S(n-3+u,s-1).
\end{array}
$$
For (1) at total degree $r$ the endpoint is $S(n-4+r,s)$.
We only use $190\le n\le n+r\le202$, $18\le s\le25$,
$0\le r\le7$. Every intermediate operation has degree at most
seven, and the generator degrees in this comparison exceed that
bound even after the suspensions or desuspensions of the maps.
The coefficient at either endpoint is therefore computed by
ordinary Steenrod products.

Take the scalar part of the maps. For $y\in\ker J$ the term
$T j i y$ has differential $j i y$. Thus $H(T j i y)$ is a
cocycle with connecting class $y$, by the cochain description
of the EHP boundary. It follows that $K y$ gives the stabilized
symbol of a preimage of $y$ under $\phi$, and all other choices
differ by an image of $F$. Here the differential on the minimal
scalar complexes vanishes. The argument uses just one choice of
transferred comparison maps. The following test allows every
solution of their equations.

## The local equations

Use the [left comparison](../73-doubles/left.cc) and
[stable Hopf comparison](../74-theory/j34.py), both through
operation degree twelve with their prescribed initial
conditions. Retain all parameters on the coefficients of $J,F$
needed in (1). Form linear equations by allowing an independent
variable for each distinct product of two parameters, one from
each system. A factor equal to one retains the variable of the
other system. This relaxation includes the actual product.
The [local check](c20cone.cpp) gives
$$
                   F Z_{21}=0,\qquad K(6)=0,\quad K(24)=18 .
$$
In particular the full stable symbol is independent of the
choice of preimage, proving the formula.

## Replay

Run from the repository root with assertions enabled.

    python3 -B math/75-h/c20cone.py
