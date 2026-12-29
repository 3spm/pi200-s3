# The lower factor of the fourth differential at grade 18

[Decision roadmap](../../B.md) · [Fourth-page source and target](lift.md) · [Finite lifting algorithm](../77-decision/)

Use the hypotheses and absolute mask coordinates of
[§31](../31-prime2-degree73/ehp.md) and [§73](../73-doubles/).
Write $U_m(n,s)$ for the second page of the unstable Adams spectral
sequence of $S^m$ in homotopy degree $n$ and filtration $s$.
The source in the test $A_3=1+d$ of §73 factors on the second page.
More precisely, set $x'=U_3(123,8)[2]$. Then

$$
x' c_2 = U_3(164,11)[4], \qquad d_2 x' = U_3(122,10)[2] \ne 0.
$$

Here $c_2$ is the unique nonzero stable class in stem 41 and filtration 3.
The columns of right composition on $U_3(123,8)$ are $2,4$. Thus no
second cycle in that group has the required product. The product itself
reaches page four by §73. Its fourth differential remains open.

## A comparison across the square of degree 64

Let $E$ denote suspension and use $P:U_9(n,s)\to U_4(n-2,s+2)$
as in §31. The maps and the composition rule are those of
[Baer, Propositions 2.1 and 2.2](https://arxiv.org/pdf/2609.23984#page=4).
Write $Q$ for the scalar matrix in the primary resolution obtained by
reading the coefficient of the single square $Sq^{64}$. Its bidegree
is $(63,1)$. Where $n\ge64$ this is right composition by $h_6$.
We also use the matrix for $n<64$ when $n+s\ge64$.

The matrix $Q$ commutes with $E$, $P$ and $E^2$ below in
the indicated degrees. In the chain-map equation read the coefficient
of $Sq^{64}$ at the relevant generator. Its excess is allowed since
the generator has degree at least 64 after the necessary looping.
Products of two positive-degree operations have zero coefficient
there, by primitivity of $\xi_1^{64}$ in the dual Steenrod algebra.
Only the scalar part of the comparison on either side remains.
This argument does not require an unstable Hopf class on $S^{60}$.

Let $z=U_3(60,7)[1]$, $u=U_9(63,5)[1]$ and $v=Qu$.
The following are columns in order of increasing input bit.

| Input | $E$ | $P$ | $E^2$ to $S^{11}$ | $Q$ |
|---|---|---|---|---|
| $U_3(60,7)$ | 2 | | | 2 |
| $U_3(59,9)$ | 4 | | | 2 |
| $U_4(61,7)$ | | | | 0, 4, 2 |
| $U_4(60,9)$ | | | | 10, 0, 128, 0 |
| $U_9(63,5)$ | | 2 | 1 | 2 |
| $U_9(62,7)$ | | 0, 2, 12, 8 | 3, 0, 6, 4 | 6, 0, 8, 0 |
| $U_{11}(65,5)$ | | | | 2 |
| $U_{11}(64,7)$ | | | | 4, 24, 0 |

The two signed calculations give

$$
d_2 z=U_3(59,9)[1],\qquad
d_2v\in U_9(125,8)\big[\langle 6,8\rangle\big].
$$

Since $Pu=Ez$, we get $P d_2u=4$, so $d_2u$ is 12 or 13.
Suspension to $S^{70}$ kills $u$ and has columns $1,0,0,0$ on
$U_9(62,7)$. This forces $d_2u=U_9(62,7)[12]$.
Consequently $Q d_2u$ is 8 and belongs to the displayed plane. On that plane
$E^2$ is injective. Indeed, the columns on 6 and 8 are respectively
$28$ and $24$, by commuting $E^2$ with $Q$.

Now $E^2v=(E^2u)h_6$ and $(E^2u)h_0=0$ by the $Sq^1$ column.
The right factor $h_6$ on $S^{65}$ desuspends to $S^{64}$, as
required in the unstable composition rule. On $S^{65}$ its second
differential is $h_0h_5^2$ by
[Adams' formula](https://www.sas.rochester.edu/mth/sites/doug-ravenel/otherpapers/burklund-xu.pdf#page=2).
Stabilization is injective on this target already on page two, since
all lambda words of stem 62 and their possible boundary sources
have first index below 65. It follows that

$$
E^2d_2v=d_2((E^2u)h_6)=(E^2d_2u)h_6=E^2Q d_2u.
$$

Injectivity on the plane gives $d_2v=Q d_2u=U_9(125,8)[8]$.
As $x'=Qz$, we have $Pv=Ex'$ and hence

$$
E d_2 x'= P d_2v=Q P d_2u=Q E d_2z=E Q d_2z.
$$

The [retraction in §31](../31-prime2-degree73/ehp.md#three-comparison-maps)
gives $d_2x'=Q d_2z$, the asserted unit 2.

## Reproduction

Run the following with the unpacked project archive from
[the archive branch](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify).

    python3 -B math/76-grade18/lower.py ARCHIVE

The [checker](lower.py) uses the low-degree chain lifts of §31, the
ordinary signed equations of [§33](../33-secondary/) with
[these two tests](lower.hpp), and the product algorithm of
[§60](../60-products15/). The signed windows are $45\ldots70$ in
filtrations $2\ldots13$ on $S^3$ and $109\ldots131$ in filtrations
$3\ldots10$ on $S^9$. The retained widths are $(15,14,12)$ and
$(14,13,11)$ respectively. No differential chart is imposed in
either window. For prepared compact resolutions, pass
$\texttt{--from-dg DIR}$ with subdirectories s4, s9, s11 and s70 covering
$(124,10)$, $(131,10)$, $(128,8)$ and $(124,7)$ respectively.
