# Four finite images determining the entire pair

The following test uses **no group in absolute degree 200 on the
three-sphere**. It needs the abelian groups and induced maps on four
finite images. This is a different use of the tower from the
[shorter cokernel test](finite.md).

Take the same functorial towers and comparison assumptions. Write
$T^m_{<s}=T_{<s}(S^m)$ with layers $0,\ldots,s-1$ and put
$$
 D^m_i=\operatorname{im}\big(
    \pi_i T^m_{<102}\longrightarrow \pi_i T^m_{<101}\big).
$$
Use the four groups
$$
 A=D^3_{198},\qquad Y=D^3_{199},\qquad
 C=D^5_{200},\qquad Z=D^5_{201}.
$$
Take the induced $J=\eta_3 E\colon A\to Y$, double suspension
$E^2\colon Y\to Z$, and right composition
$e=(-)\eta_{200}\colon C\to Z$. In the binary vector space $Z/2Z$
let
$$
 U=E^2 Y\bmod 2Z,\qquad W=e(C[2])\bmod 2Z .
$$
Then
$$
 \boxed{\begin{aligned}
 b&=\dim(U\cap W),\\
 a&=\ell C-\ell\ker J+\dim U-2\dim(U\cap W).
 \end{aligned}}                                                    \tag{1}
$$
The rank tests in (1) have not been evaluated. In particular,
counting available second-page symbols in the four degrees does
not evaluate (1).

## The upper filtration bound used for the cutoff

Let $U_m(k,s)$ here denote the second page of the unstable mod-two
Adams sequence of $S^m$ in **relative** positive stem $k$ and
filtration $s$. Write $L(k)=\lfloor(k+3)/2\rfloor$. We use
$$
 \begin{array}{ll}
 U_m(k,s)=0 &\text{for odd }m\ge5,\quad s>L(k),\\
 U_3(k,s)=0 &\text{for }s>L(k)+1.
 \end{array}                                                       \tag{2}
$$
Here is a proof from algebraic EHP. Use the
[lambda algebra and its exact sequences](https://www.sas.rochester.edu/mth/sites/doug-ravenel/mybooks/ravenel3rd.pdf#page=100)
of Ravenel, Proposition 3.3.4 and Theorem 3.3.5. A letter
$\lambda_i$ has stem $i$ and filtration one. The differential lowers
stem by one and raises filtration by one. The admissible words with
first index below $m$ span $\Lambda(m)$. For odd $m$ use the quotient
$$
 Q=\Lambda(m+2)/\Lambda(m).
$$
Its subcomplex on words starting with $\lambda_m$ and its quotient
on words starting with $\lambda_{m+1}$ are the complexes
$\Lambda(2m+1)$ and $\Lambda(2m+3)$ with the shifts of the indicated
letters.

Induct on $k>0$, proving the first line of (2) for all odd $m\ge5$.
At large $m$ the three consecutive stems needed for cohomology
agree with the stable complex, since all indices are nonnegative.
Use the [stable positive-stem bound](../03-structural-adams/01-theorem.md)
$s\le L(k)$ there. To descend by two in $m$, it suffices that $Q$
has zero cohomology in stem $k+1$ and filtration $s-1$ for $s>L(k)$.
The two shifted terms come from stems $k+1-m,\ k-m$ and filtration
$s-2$. If positive these stems are at most $k-4$, so the induction
hypothesis applies since $s-2>L(k-4)$ whenever $k-4>0$.
Negative stems give zero.

When either stem is zero one must account for the diagonal tower.
For $j\ge0$ the lambda differential gives
$$
 d(\lambda_{m+1}\lambda_0^j)
     =\lambda_m\lambda_0^{j+1}\pmod{\Lambda(m)}.
$$
Indeed the first coefficient is $m\bmod2=1$ and every other term
has smaller first index. The stem-zero classes $\lambda_0^j$ in
each smaller complex are nonzero in cohomology. Thus at $k=m-1$
the first tower is hit, taking $j=s-3\ge0$. At $k=m$ the second
tower maps injectively to the first, taking $j=s-2$. This proves
the required vanishing of $Q$ and hence the first line of (2).
For $m=3$ descend once from $m=5$. The positive stems now are
at most $k-2$, and $s>L(k)+1$ implies $s-2>L(k-2)$ if $k-2>0$.
The same diagonal calculation applies. This proves the second line.

## From the second page to finite images

For a principal tower with the project's convergence hypotheses,
suppose the ordinary second page in absolute degree $i$ vanishes
in filtrations $\ge N$ and in degree $i-1$ in filtrations $>N$.
Then projection identifies the actual group in degree $i$ with
$$
 \operatorname{im}(\pi_i T_{<N+1}\to\pi_i T_{<N}).
$$
The first vanishing and separatedness give injectivity. For
surjectivity start with any lift through layer $N$. The obstruction
at layer $N+1$ is a first cycle by exactness. By the second
vanishing it is a first boundary. Changing the lift at layer $N$
therefore removes it while preserving the projection to $T_{<N}$.
Inductively remove each next obstruction by changing just the
last lift. The restrictions to every fixed earlier stage stabilize,
giving a compatible family realized by convergence.

In (2) the upper bounds on the last possible filtration are as follows.

| Sphere | Absolute degree $i$ | Relative stem | Bound at $i$ | Bound at $i-1$ |
|---|---:|---:|---:|---:|
| $S^3$ | 198 | 195 | 100 | 99 |
| $S^3$ | 199 | 196 | 100 | 100 |
| $S^5$ | 200 | 195 | 99 | 98 |
| $S^5$ | 201 | 196 | 99 | 99 |

This proves the identifications at $N=101$ simultaneously. For
the five-sphere alone $N=100$ also works. The natural maps from
the tower of a loop space to the looped tower as in the
[finite cokernel test](finite.md) allow suspension and double
suspension on stage images. Since the four projections are
isomorphisms onto the indicated images, their compatibilities with
actual suspension suffice. Use functoriality for postcomposition by
$\eta_3$ and ordinary precomposition for the right product.

## Recovering the ranks

With these identifications the first line of (1) is the
[Moore-space order-four criterion](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/work/lower_orderfour/criterion.md)
used in the [Hopf detector](../03-structural-adams/evidence/seed.md).
For clarity, the splitting on homotopy groups in that criterion
identifies $G$ with a direct summand of $[P_{200},S^5]$, where
$P_{200}=S^{200}\cup_2 e^{201}$. The pinch includes $Z/2Z$.
Its intersection with the summand is $U$, and the doubles in
the full Moore group form $W$ by $2_{P_{200}}=i\eta p$.
Intersecting doubles with a direct summand gives exactly the doubles
of that summand. This use of the splitting is at the abutment.

For the length use EHP. The image of $H\colon G\to C$ has
log-order $\ell C-\ell\ker(J\colon A\to Y)$. Its kernel is the
image of $J\colon Y\to G$, canonically isomorphic to $U$.
Indeed $Jy=0$ gives $y=\phi z$ by exactness and $E^2 y=2z$.
Conversely $E^2 y\in2Z$ gives $Jy=qE^2 y=0$. Adding the two
lengths and subtracting $2b$ proves the second line.
