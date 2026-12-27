# The Moore comparison at 21

Assume the [filtered Moore comparison](../prime2-dec20/powerlift/)
and the ordinary, finite-source and signed hypotheses of
[the joint calculation](../53-joint/). Use $U,Y,X$ for the
layers in stems $198,199,200$. We prove
$$
                         z_{21}\ge3.
$$
More precisely, every symbol at $X_{21}$ lifting through 27 has bit 4 zero.

## Transferring the Moore lift

For the accelerated free group tower $A$ on the two-sphere and the
accelerated tower $B$ on the loop group of $BS^3$, the filtered
doubling argument gives a map of towers
$$
           \Omega A\longrightarrow\operatorname{Map}_*(P_1,B),
          \qquad P_j=S^j\cup_2 e^{j+1},
$$
restricting to $\Omega R$ on the lower cell. Apply homotopy in degree
198. By adjunction the target tests the Moore source $P_{199}$.
The [comparison with the ordinary tower](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/bockstein_20261214/R_comparison.md)
gives isomorphisms from page two for both ordinary and two-cell
sources. They commute with restriction to the lower cell by naturality.
Thus from page two we have a morphism carrying a class at $X_{21}$ to
a Moore class at 21 with prescribed bottom the primary $R$ column.

If the input lifts through 27, so does some representative of the
Moore class. Indeed the input supports no nonzero differential
through page six. The same holds for its image by naturality, also
if that image becomes zero earlier. In the exact couple this is
precisely the condition that there is a lift over the relative
interval $[21,27]$. A representative hit by an earlier differential
has a connecting lift over the tail. Equivalently, at each page a
vanishing obstruction modulo earlier boundaries can be killed by
changing later corrections, preserving the initial symbol. In
minimal ordinary coordinates the first scalar differential is zero,
so passing to the Moore page two leaves the bottom symbol unchanged.
The top symbol will be allowed to vary freely. This transfer uses
only the isomorphisms from page two, without assuming any equivalence
of raw intervals under a backwards comparison.

By the [three ordinary tests](../53-joint/#counting-the-loss)
the input belongs to $\langle45,18,8\rangle$. The
[primary columns of $R$](../34-doubling/#adding-the-primary-test-in-filtration-21)
on those vectors are $10,20,0$. Hence bit 4 nonzero would require
a Moore lift with bottom $Y_{21}[10+\epsilon 20]$.

## Two evaluations of one correction

Let $t$ be the ordinary coordinate on $Y_{24}[1]$. Its strict
predecessors from 21 have no stems 199 or 200. Thus projection of
the bottom to its downward closure gives a well-defined coordinate.
The discarded strict predecessors have both $\pi_{199}$ and
$\pi_{200}$ zero. In particular the Moore and ordinary projections
below read the same $t$.

For each of the two blocks of four outputs in the following table
take all contributing inputs from grade 21 up, using only the four
possible bottom units $2,4,8,16$ at 21. On the ordinary bottom the
input stem is 199. On the Moore top the input stems are 199 and
200. In each block separately the [signed check](check_power21.hpp)
verifies that the contributing inputs and outputs are antichains
with all intervals between them direct or empty. Thus by the
[common projection argument](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
each block uses one set of corrections. On top, the entries from
the bottom use $Sq^1$ and the entries from the top use the scalar.

Write $a,b,d$ for the ordinary corrections on $Y_{22}[1,2,4]$.
Write $a'$ for the bottom correction on $Y_{22}[1]$ in the top
calculation. Here $a'=a$ since there is no adjacent scalar or
$Sq^1$ from stems 199 or 200 to this coordinate. Let $e,f$ be the
tests $[18],[5]$ on the top input $X_{21}$ and $w$ the top
correction on $X_{22}[2]$. Letters in capitals denote unknown
coefficients in the same signed system.

| Output | Required zero |
|---|---|
| $U_{25}[1]$ | $1+b+d$ |
| $U_{25}[2]$ | $a$ |
| $U_{26}[16]$ | $d$ |
| $U_{27}[2]$ | $1+t+A(1+b)+Ba+Cd$ |
| $Y_{23}[1]$ | $e$ |
| $Y_{25}[4]$ | $1+e+f$ |
| $Y_{25}[8]$ | $w$ |
| $Y_{27}[4]$ | $t+D(1+f)+Ee+Fw+Ga'$ |

The coefficient of $\epsilon$ vanishes in both last rows. The
first block gives $a=d=0$, $b=1$, $t=1$. The second gives
$e=w=0$, $f=1$, $t=0$, a contradiction.

Consequently all lifting symbols at 21 belong to
$\langle18,8\rangle$. The [literal 8 fails by 27](../42-two-obstructions/),
so at least five of the six directions are outgoing by then.
After the two original charges this gives $z_{21}\ge3$.
