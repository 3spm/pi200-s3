# Lifting the stable filtration-24 source by eta

Use the stable sphere tower $L[i,j]$ with inclusive endpoints and the
signed hypotheses of [§41](../41-incoming37/stable.md). Let $S(n,s)$
denote the Lin second page in stem $n$ and grade $s$. Then
$$
 \boxed{S(196,24)[4]\text{ lifts to }\pi_{196}L[24,34].}
$$
This removes the tenth differential from the possible incoming
arrows to [the terminal test](v.md). In particular, a source in the
stable tower starting at 24 or later can hit $S(195,34)[3]$ only
if one starting on $S(196,25)[2]$ can. This deduction uses
the second boundaries at 24 and the source reductions in that test.
It does not require that a lift at 24 before stabilization admit
this same correction.

Write $z$ for the terminal image of $S(195,34)[3]$.

## Normalizing the obstruction in degree 194

Suppose $x$ is a class of degree 195 on $[21,29]$. Its connecting
class $y$ in degree 194 is defined on $[30,34]$. Let $b$ be the
coefficient on the unit 4 in its initial symbol. Then
$$
              \eta y=bz\quad\text{on }[27,34].
$$
In fact the second columns from $S(194,30)$, in increasing unit
order, are $0,1,0,0,6,0,0,16,0$. Hence only the units
$1,4,8,32,64,256$ can occur. Subtract second images 8 and 256
from units 1 and 8 at $S(195,28)$, then the third image 96 from
unit 8 at $S(195,27)$. The last has zero second column and its
third column is direct. These connecting classes become zero upon
adjoining $[27,29]$ and preserve $b$.

Now test the lift of the remaining symbol on $S(193,34)[8]$.
The only nonzero entries from grades 30 and later are ones from
the units $4,32,64$ at 30. All tested intervals are direct or
empty, so the [joint projection](../42-two-obstructions/#why-the-tests-apply-to-a-lift)
gives equality of the remaining bits 4 and 64. The symbol has
the form $a\cdot1+b\cdot68$, and the assertion follows from
[the terminal eta calculation](period.md), including its treatment
of arbitrary later corrections.

The connecting homomorphism commutes with composition by $\eta$,
up to sign, which has no effect on the terminal layer. Thus after
altering $\eta x$ by a class on $[27,29]$, its obstruction
through 34 can be taken to be exactly $bz$. Indeed the kernel of
the map from $[30,34]$ to $[27,34]$ consists of connecting
images from $[27,29]$.

## Producing the class through 29

Use the following units or sums in stem 195. The notation in this
table uses the original resolution basis.

| Input | $X$ | $B$ | $C$ | $E$ | $J$ | $A$ |
|---|---:|---:|---:|---:|---:|---:|
| Grade | 23 | 24 | 25 | 25 | 21 | 23 |
| Mask | 17 | 4 | 2 | 1 | 2 | 8 |

For the signed calculation replace unit 1 in grade 23 by mask 17,
unit 2 in grade 24 by 6, and unit 4 in grade 25 by 12. These changes
are in stem 195 only. Thus all six inputs are individual cells, and
the [checker](moore.hpp) verifies their incomparability.

Use two separate prescriptions. The first uses $X,B,C,E$. The table
gives all obstruction bits through 27, omitting zero rows, then bits
1 and 4 at 28 and bit 4 at 30. Letters in the body denote scalar
entries of the same signed calculation, with no assumed values.

| Output in stem 194 | $X$ | $B$ | $C$ | $E$ |
|---|---:|---:|---:|---:|
| Grade 27 bit 16 | $u$ | 1 | 0 | 0 |
| Grade 27 bit 4 | $v$ | 0 | 1 | 0 |
| Grade 28 bit 1 | $w$ | 0 | 0 | 1 |
| Grade 28 bit 4 | $w$ | 0 | 0 | 1 |
| Grade 30 bit 4 | $q$ | $q_B$ | $q_C$ | $q_E$ |

The second prescription uses $J,A$. Its complete columns through 28
are $p,1$ on grade 26 bit 4 and $1,0$ on grade 28 bit 8. At grade
30 bit 4 the two entries are zero.

For each prescription take the upward closure of the inputs. All
intervals from the inputs to the specified obstruction cells through
27 and on the indicated bits at 28 and 30 are direct or empty. The
tested cells in the closure are incomparable, and none precedes an
input. Thus one can prescribe the input symbols simultaneously.
This uses the [direct lifting argument](../60-targets15/#reading-the-signed-rows).
The first prescription with coefficients $1,u,v,w$ lifts through
27 with bits 1 and 4 zero at 28. The second with coefficients $1,p$
lifts through 27 with obstruction 8 at 28.

The remaining bits of the first obstruction at 28 must lie in
$\langle8,16\rangle$. Indeed the second columns on $S(194,28)$
are $0,8,0,0,0$, and a connecting class must be in their kernel.
Add the second lift as needed and use the second column on
$S(195,26)[2]$ to clear bit 16. At 29 the second columns of
$S(194,29)$ are $4,32,0$, so only bit 4 is possible. Clear it
by the second column on $S(195,27)[4]$. This gives $x$ through 29.

To evaluate grade 30 bit 4 of its obstruction, restrict to the
downward closure of that output. No stem-195 input at 26 through
29 belongs to it. In the upward closure of the six initial inputs
every path to this output from an initial input is direct. Thus
the later nulls and all three corrections at 28 and 29 leave the
projected scalar of the first prescription unchanged. In particular
$$
                  b=q+u q_B+v q_C+w q_E.
$$

## The nonlinear relation and the product

The signed equations imply
$$
                 q+u q_B+v q_C+w q_E=0.
$$
For this test it matters that monomials in the elimination represent
products of Boolean coefficients. Form the four terms in that ring,
reduce their sum by the pivot equations, then distribute the
abbreviations occurring in the remaining products. The resulting
polynomial is identically zero. The [checker](moore.hpp) verifies
this identity with no specialization of the coefficients.

It remains to read the product of $x$ before the correction on
$[27,29]$. On the cone of $\eta$ use the six inputs above on the
bottom and a possible auxiliary top input $S(197,22)[1]$.
Through 24 the only nonzero top projections are the following.
The cross entries are the $Sq^2$ coefficients.

| Output in stem 196 | $X$ | $J$ | Auxiliary |
|---|---:|---:|---:|
| Grade 24 bit 1 | 0 | $t$ | 1 |
| Grade 24 bit 4 | 1 | 0 | 0 |

The direct test with incomparable inputs and outputs applies here
as in [the terminal product calculation](period.md).
Choose the auxiliary coefficient to cancel bit 1. Thus the product
has a representative starting at 24 with mask 4. In this same
gauge there is no extra input on $S(196,25)[2]$. More generally,
neither $S(196,23)[4]$ nor $S(196,25)[2]$ has any predecessor in
stems 195 and 197 from grade 20, or in stem 196 from grade 22,
up to the grade of the test. This includes all the prescribed cells.
Take the zero initial auxiliary null at grade 21. This observation
is about this choice of representative, with no separate claim of
a canonical coordinate on arbitrary two-layer lifts.

Since $b=0$, change the product on $[27,29]$ as above and extend
through 34. More explicitly, the restriction through 23 is still
zero with the prescribed null. The exact sequence for the interval
then lifts the result into $L[24,34]$ using this same null, so its
grade-24 mask is unchanged.

## Replay

Run the following from the repository root with assertions enabled.

    python3 -B math/75-h/period.py
    python3 -B math/75-h/moore.py

The [second driver](moore.py) uses the Lin primary resolution on
stems 145 through 198 and grades 14 through 36, primary degree
limit 21 and widths $18,17,15,13,11,9,7,5,3$. It checks the inverse
basis change before running the signed calculation. No staircase
equations are added to that calculation.
