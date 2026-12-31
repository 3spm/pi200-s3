# A page-four source for the test at 18

[Decision roadmap](../../B.md) · [Lower factor](README.md) ·
[Primary comparisons](maps.py) · [Products and signed tests](page.py)

We use the hypotheses and mask conventions of [§31](../31-prime2-degree73/ehp.md)
and [§73](../73-doubles/#an-earlier-conditional-exclusion). Write
$U_m(n,s)=E_2(S^m;n,s)$ in **absolute** homotopy degree $n$,
filtration $s$. A bracket after a group specifies an input mask.
On an output, $[2]$ reads the coordinate indexed by bit 2.

Set $x=U_3(164,11)[4]$, $w=U_3(163,15)[2]$. The question is the bit

$$
 d=[2]d_4 x,\qquad A_3=1+d .
$$

By §73 the source lifts through 14, bit 1 of the target is a second
boundary and corrections through 14 miss bit 2. We obtain an alternative
source and a detected target on the Adams fourth page. **The value of
$d$ is open.** Identifying a class on which the output functional is
one does not determine whether that class occurs in $d_4$.

## Maps

Use $E$ for suspension, $H_m:U_m(n,s)\to U_{2m-1}(n,s-1)$
for the algebraic Hopf map, and $P:U_9(n,s)\to U_4(n-2,s+2)$.
Write $\rho$ for the [retraction of $E:S^3\to\Omega S^4$ on Adams
pages](../31-prime2-degree73/ehp.md#three-comparison-maps). Put

$$
 F=\rho P E^2: U_7(n,s)\longrightarrow U_3(n-1,s+2).
$$

These maps commute with the Adams differentials, using
[Baer, Propositions 2.1 and 2.2](https://arxiv.org/pdf/2609.23984#page=3)
and the retraction argument. The right products below with $c_2$ and
$f$ are used on **page two**. They have stable stems 41 and 40,
filtrations 3 and 4. We use the unique $c_2$ and the first generator
of the latter group in the [§60 construction](../60-products15/).
They desuspend as needed in the indicated high absolute degrees.
On the primary page the comparisons respect these right products.
In lambda coordinates $H_m$ removes the initial $\lambda_{m-1}$ in
the quotient by the previous sphere, $E$ is inclusion, and $P$ is
the connecting map. Right concatenation with the suspended cycle
preserves that subcomplex and commutes with its connecting map.

## Source

Use the following elements and products.

| Sphere | Lower factor $v_m$ | $v_m c_2$ |
|---|---|---|
| $S^3$ | $U_3(123,8)[2]$ | $x=U_3(164,11)[4]$ |
| $S^4$ | $U_4(124,7)[1]$ | $x_4=U_4(165,10)[8]$ |
| $S^7$ | $U_7(124,6)[1]$ | $x_7=U_7(165,9)[8]$ |
| $S^9$ | $U_9(126,6)[2]$ | $x_9=U_9(167,9)[2]$ |
| $S^{13}$ | $U_{13}(124,5)[1]$ | $0$ |

The comparison columns give $H_4v_4=v_7$, $H_7v_7=v_{13}$,
$E^2v_7=v_9$ and [the lower calculation](README.md) gives
$P v_9=E v_3$. Consequently

$$
 H_4x_4=x_7,\quad H_7x_7=0,\quad E^2x_7=x_9,\quad
 P x_9=E x,\quad F x_7=x.
$$

The lower classes have nonzero second differentials. On $S^4$ it is
$U_4(123,9)[8]$, whose product with $c_2$ vanishes. The Hopf and
suspension columns on this output are successively $2$ on $S^7$,
$2$ under $H_7$ on $S^{13}$ and $8$ under $E^2$ from $S^7$ to $S^9$.
For $S^3$ see the [separate proof](README.md).

The [signed calculation](page.hpp) tests $x_4$ itself. Both second and
third obstructions are zero, with the specified representatives.
In particular the source maps above are defined on page four.
There are no incoming second or third sources for $x$ since
$U_3(165,9)=U_3(165,8)=0$. Its nonzero fourth-page class proves
that all three $x_4,x_7,x_9$ are nonzero there. It follows that

$$
 d=[2]F d_4 x_7=[2]\rho P d_4 x_9.
$$

## A target on which the functional is one

The following identities hold on the primary page. Here $\sigma$ is
the Hopf class in stable stem 7.

$$
\begin{aligned}
 w_4=U_4(164,14)[9216]
 &= U_4(123,11)[2]\,c_2\\
 &= U_4(124,10)[4]\,f\\
 &= U_4(157,13)[2]\,\sigma,\\
 w_7=H_4 w_4=U_7(164,13)[128]
 &= U_7(123,10)[2]\,c_2\\
 &= U_7(124,9)[4]\,f,\\
 w_9=E^2 w_7=U_9(166,13)[3712]
 &= U_9(125,10)[1802]\,c_2.
\end{aligned}
$$

Indeed $H_4$ sends the two lower inputs to 2 and 4 respectively.
$H_7$ kills the latter, so $H_7w_7=0$. Double suspension sends the
first one on $S^7$ to 1802. The comparison $P w_9$ is mask 64,
which is exactly $E w$. In particular the number 128 on $S^7$ must
be transported by the suspension matrix. Using mask 128 directly
on $S^9$ would give $P$ image 960.

To verify survival of $w_9$, take $z=U_9(159,12)[1058]$, with
$1058=2+32+1024$. Change the basis at $(159,12)$ by replacing unit 2
by $z$, changing adjacent matrices inversely. The signed calculation
gives $d_2 z=0$ and a third image represented in the span of 8.
All second corrections from $(159,13)$ miss the other coordinates.
The right $\sigma$ product of $z$ is $w_9$ and the four product
columns on $(158,15)$ are $0,64,0,0$. Since $\sigma$ is permanent
and desuspends, the composition rule gives zero second and third
differentials on $w_9$. Its image under $\rho P$ is $w$, whose
bit 2 survives earlier boundaries by §73. Thus $w_9$ is nonzero
on page four and $[2]\rho P$ evaluates to one on it. This proof
does not assume that $w_4$ or $w_7$ survives to that page.

## The next lift

See [the two primary lifts and the remaining second tests](six.md).
Here is the remaining sphere calculation as a linear decision test.

1. Use the primary suspension $E:U_6(164,9)\to U_7(165,9)$.
   Since $H_7x_7=0$, exactness of the lambda EHP sequence supplies
   a primary preimage. For **page four** compute the second cycles
   modulo second boundaries, then third cycles modulo third boundaries,
   on both sides. Retain the correction words. Solve $E u=x_7$ on the
   resulting page, allowing the full kernel of $E$. Primary exactness
   alone does not guarantee this later lift.
2. On the source and target respectively use $H_6$ to form the square

   | | Source | Target |
   |---|---|---|
   | $S^6$ | $E_4(164,9)$ | $E_4(163,13)$ |
   | $S^{11}$ | $E_4(164,8)$ | $E_4(163,12)$ |

   The horizontal maps are $d_4$. Compute the bottom value
   $z'=d_4(H_6u)$. In either sphere the groups at $(n,s)$ require
   incoming second and third sources at $(n+1,s-2),(n+1,s-3)$ and
   outgoing targets at $(n-1,s+2),(n-1,s+3)$, with their own
   second-page reductions. Record the quotient bases.
3. On the entire top target put $J=H_6$ and $M=[2]F E$.
   Find $y_0$ with $Jy_0=z'$. Check whether $M$ vanishes on $\ker J$.
   If so, solve $\lambda J=M$ and return $d=\lambda z'$. Indeed
   $y=d_4u$ is a solution and $M y=[2]F d_4 x_7=d$.
   If several lifts $u$ are available, an answer forced this way is
   independent of $u$ by naturality.
4. If there is no page-four lift, exhibit a row zero on $\operatorname{im}E$
   reading one on $x_7$. If $M$ survives on $\ker J$, give $k$ there
   with $Mk=1$. Then $y_0$ and $y_0+k$ prove that the Hopf equation
   alone cannot decide the bit. They need not both be realizable
   differentials. An inconsistent equation $Jy=z'$ after a valid lift
   signals an error. Recheck the comparisons before proceeding.

In the inconclusive cases the [decision algorithm](../77-decision/#computing-a-column)
still specifies an evaluation of $D_{18}$ on the original source
$Z_{14}[4]$. No branch depends on guessing an Adams differential.

## Reproduction and primary conventions

From the repository root use the unpacked [project archive](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify),
a C++20 compiler and Python with assertions enabled.

    python3 -B math/76-grade18/lower.py ARCHIVE
    python3 -B math/76-grade18/page.py ARCHIVE --build NEW_DIRECTORY

With compact resolutions already available replace `--build NEW_DIRECTORY`
by `--from-dg DIR`. For the second command the subdirectories
`s4`, `s7`, `s9`, `s13` must cover respectively
$(165,15),(165,13),(167,16),(165,9)$. The builder changes the
dimension parameter as in §31 and uses a maximum word degree of 170.
Building these resolutions from scratch can take hours and substantial
temporary disk space. The [next checker](six.py) continues on $S^6$.

The [primary code](maps.py) imposes necessary chain-map equations
contravariantly on shifted free resolutions and checks that each reported
scalar is forced. It keeps products through degree 6 for the two high
$E,P$ tests, through degree 9 for the lower Hopf and suspension tests,
and independently reads the indecomposable square coefficient in
higher power-of-two degrees. Positive products cannot affect such a
coefficient. The suspension bottom map has unit 1 and the $P$ seed has
mask 3 as in [§31](../31-prime2-degree73/ehp.md#primary-computations).

For $H_m$ the dual comparison is from the free resolution of the
$(2m-1)$-sphere into the shifted, once-looped resolution of the
$m$-sphere. In the lambda resolution this includes the summand dual
to words beginning with $\lambda_{m-1}$. Its bottom generator is the
relation $Sq^m$ on the degree-$m$ generator before looping. In a
minimal resolution choose a lift of that relation before looping.
After looping its differential vanishes by instability. Two such
choices differ by a boundary, and the change can be absorbed by chain
homotopy. For $m=4$ take the $Sq^4$ generator. For $m=7$ use
$Sq^3$ on that generator since $Sq^3Sq^4=Sq^7$. The corresponding
rule for the next calculation is $Sq^6=Sq^2Sq^4+Sq^5Sq^1$.

The [signed driver](page.py) uses the ordinary primary input with
no differential chart, and the [two tests](page.hpp) on these windows.

| Sphere | Stems | Grades | Widths | Columns | Arrows |
|---|---|---|---|---:|---:|
| $S^4$ | 118–165 | 4–13 | 22, 21, 19 | 2,048 | 72,925 |
| $S^9$ | 143–167 | 7–16 | 14, 13, 11 | 1,876 | 53,883 |

On $S^9$ the single change of basis is the replacement by $z$ described
above. The products are checked in the original bases.
