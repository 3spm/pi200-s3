# Two finite right products for the grade-32 test

Use the ordinary tower, signed comparison, stable chart and convergence
hypotheses of [§73](../73-doubles/) and the right action of
[§60](../60-products15/). Both entries for $X_{32}[5]$ in
[the primary product table](../74-rank/products.md) give **actual
products through the finite cut**. The second uses a two-cell source.

Write $P_j=P_{\le j}$ for the inclusive stage, $G=\pi_{200}(S^3)_{(2)}$
and $B=2G$. Use the two choices
$$
 L=S^{180},\qquad K=S^{183}\cup_\eta e^{185}.
$$
For $C=L,K$ put $d_L=30$, $d_K=31$ and set
$$
 D_C=\operatorname{im}\big([C,P_{d_C}]\longrightarrow[C,P_{28}]\big)
$$
with filtration induced by restriction. There are homomorphisms
$$
 \Phi_C:D_C\longrightarrow G/F^{34}G
$$
given by right composition, with
$$
 \Phi_C(F^{28}D_C)=F^{32}G/F^{34}G,\qquad
 \Phi_C(F^{20}D_C)\subset F^{30}G/F^{34}G.
$$
In the first equality the following classes $\theta_C$ map to the
same generator, possibly zero.

| Source | Grade-28 symbol | Right factor |
|---|---|---|
| $L$ | $U(180,28)[2]$ | $\bar\kappa$ |
| $K$ | bottom $U(183,28)[1+p_{1085}\cdot2]$, top chosen below | coextension of $\eta\kappa$ |

Let $z=\Phi_C(\theta_C)$. Then
$$
 \boxed{\dim\langle z\rangle=1-i_{32},\qquad
 \dim\langle z\bmod (B+F^{34}G)\rangle=S_{32}.}
$$
Here the latter quotient is taken **inside the actual image** in
$\pi_{200}P_{32}$. Doubling in the whole finite group would give a
zero test by the [temporary half at 29](../52-middle/).

For either source, $\theta_C\in 2D_C$ forces $S_{32}=0$ and
$h\le2$. The stronger premise $\theta_C\in2F^{20}D_C$, including
$\theta_C=0$, forces $i_{32}=1$ by $2F^{24}G=0$.
For the sphere source a [single scalar on $\pi_{180}P_{28}$](right_pinch.md)
gives the same implications on a larger subgroup.
In particular $S_{32}=1$
requires both source classes to be nonzero modulo doubles. The numbers
of [late projected pairs](../74-global/late_signatures.csv) allowing
$i_{32}=1$, $S_{32}=0$, $S_{32}=1$ are respectively 31, 38, 27.
The source divisibilities have not been determined.

## A stable coextension with bottom symbol $e_0$

The stable chart has permanent $g$ in $(20,4)$, giving $\bar\kappa$.
The entry $e_0$ in $(17,4)$ supports $d_2e_0=h_1^2d_0$.
Let $\kappa$ be detected by $d_0$. Then $2\kappa=0$ since there is
no surviving higher grade in stem 14. Also $\eta^2\kappa=0$.
Indeed this product lies in filtration at least seven by the second
differential. The only remaining possibility in stem 16 is $Pc_0$,
whose $\eta$ product $h_1 Pc_0$ survives. But $\eta^3\kappa=0$ since
$\eta^3$ is divisible by two in the stable 3-stem.

Choose $\alpha:S^{200}\to K$ projecting to $\eta\kappa$. Its existence
follows by the stable cofiber sequence, in the Freudenthal range.
It has Adams filtration four with symbol the bottom inclusion of
$e_0$. To check this, the coefficient sequence on page two for
$K$ has connecting map $h_1$. The bottom contribution in stem 17
before grade four is zero, since its only possible class
$h_1^2h_4$ comes from $h_1h_4$. In grade four the bottom contribution
is exactly $e_0$. Any earlier leading class, or any grade-four
class projecting nontrivially to the top, would project to a raw
cycle of stem 15 in grade at most four. No incoming arrow to these
grades is possible, since stem 16 has only $h_1h_4$ in grades at
most two, and it survives. This contradicts the top filtration five.
Finally the class $h_1d_0$ of $\eta\kappa$ is the unique possible
representative of that top element at grade five, since both classes
in $(15,5)$ survive. It cannot be a grade-five projection from $K$
since $h_1(h_1d_0)\ne0$ on page two. This proves the claim.

## Filtration shift and the last obstruction

Use the [relative image argument](../66-hidden19/#retaining-three-layers)
four times. A stable factor of filtration four can be written as
four maps trivial on mod-two cohomology using a stable Adams
resolution of the target of the factor. Use finite skeleta of
decreasing dimensions, for example 203, 202, 201 for the three
intermediate sources. Each restricted map still induces zero in
cohomology since its target skeleton is larger than its source.
The maps and their desuspensions are in the stable range.

Each precomposition advances both cutoffs by one. In the absolute
image from $P_d$ through $P_b$ with $b<d$, precompose a representative
through $d$ and lift to $d+1$ since the obstruction in a single
GEM pulls back to zero. A difference starting at $b+1$ lifts off
that layer on composition, giving independence through $b+1$.
The same argument works on relative starting grades. Hence the
four maps send the image from $P_{31}$ through $P_{28}$ to the
image from $P_{35}$ through $P_{32}$.
On initial symbols the iterated connecting map is the primary
right product, as in [the stable right comparison](../prime2-dec20/identities/adjacent.md).
For $\alpha$ this first restricts to the bottom of $K$ and then
uses $e_0$, by naturality of the page-two pairing.

The same rule applies to the obstruction at the next layer. Indeed
take the connecting lift of the original obstruction on the tail
starting at $d+1$. Pull it back along the desuspended factor and
lift off $d+1$ using the null chosen to extend through $d+1$.
By naturality of the fiber sequence this gives the connecting lift
for the extension. Its initial symbol is the one-step connecting
product, up to first boundaries. Iterating gives the four-step
product. The final ordinary sphere layer has zero first differential.

In particular the obstruction at $Y_{36}$ to the product through
35 is obtained from the following columns in increasing bit order.

| Connecting input on the desuspended source | Product in $Y_{36}$ |
|---|---|
| $U(179,32)$ via $g$ | $1,2,4,32,64,128$ |
| bottom $U(182,32)$ via $e_0$ | $32,64,128$ |

Both miss bit 8. By [§52](../52-high/#targets-through-grade-36)
and [$\lambda=1$](../62-lambda/), every such raw obstruction lies
in $\langle7,64,128\rangle$. All three directions are removable by
changing the lift at 33 and 34. Thus the product through 32 is in
the image of $P_{36}$, which is the actual image by
[§51](../51-tail/#consequences). This identifies the target with
$G/F^{34}G$ since $F^{33}G=F^{34}G$. The filtration bound from 20
follows since $F^{24}G=F^{30}G$.

## The sphere input and a further extension

The [ordinary chart](../70-grade21/ordinary.txt) gives second
columns $2,0,0,0$ on $U(180,28)$ and zero third columns on $2,4,8$
modulo $\langle2,4\rangle$. The incoming second and third directions
are $4,8$. In particular the page-four term is the line on $2$.

In fact every grade-28 class lifting through 31 lifts through **32**.
The first row of the obstruction table is injective, so every obstruction at
$U(179,32)$ belongs to $\langle7,16,32\rangle$. The other columns
needed here are

| Input | $g$ product |
|---|---|
| $U(180,28)$ | $2,4,8,64$ |
| $U(180,29)$ | $2,4,16,32,64,128,0$ |
| $U(180,30)$ | $1,4$ |

The second columns at $X_{34}$ are zero on 1 and 64 on 4.
Thus $d_2$ at $U(180,30)$ has columns $0,16$ by injectivity.
The ordinary chart gives zero second columns on $1,32$ at
$U(180,29)$. Their $g$ products are $2,128$ at $X_{33}$,
with third columns $7,128$ modulo 64. Naturality and the same
injectivity now force third columns $7,32$ modulo 16 on the
two inputs. This removes the entire obstruction by changes
in grades 29 and 30, preserving the class through 28.

## Lowering the sphere cutoff to 30

For the sphere input the product is in the actual image through 32
even when the input lifts only through **30**. The additional
primary columns are

| Input | Factor | Output columns |
|---|---|---|
| $U(179,31)$ | $g$ | $1,2,4,8,0$ |
| $U(178,30)$ | $h_1$ | $0,16,0,0,0,0$ |
| $U(178,30)$ | $g$ | $2,0,4,8,32,0$ |
| $U(177,32)$ | $g$ | $1,2,4,16,32$ |
| $U(198,35)$ | $h_1$ | all zero |

Take the connecting lift $y$ of the input, starting at $U(179,31)$.
Its $g$ product starts at $Y_{35}$, whose raw cycles are
$\langle23,2,4\rangle$ by [§52](../52-high/#targets-through-grade-36).
Thus $y_{31}\in\langle2,4,16\rangle$. Remove $2,4$ by changing
the sphere input at $U(180,29)$ on units $2,4$ respectively.
The class through 28 is unchanged. We need only treat the case
$y_{31}=16$.

Let $w$ start on $U(178,30)[2]$. It has zero $g$ product on
page two, so $d_2w=0$ by injectivity of $g$ at $U(177,32)$.
Take $w$ through 32. Its $\eta$ product starts with $16$ at
$U(179,31)$. In the notation of
[§66](../66-hidden19/#retaining-three-layers), use
$$
  w\in Q(28;30,31;32;S^{178}),\qquad
  (w\eta)\bar\kappa=(w\bar\kappa)\eta
                \in Q(33;35,36;37;S^{199}).
$$
The right hand side vanishes. Indeed $w\bar\kappa$ starts at 35,
and the primary $\eta$ column on that grade is zero.

Here is a verification of the interchange in this formula.
Move the suspended $\eta$ past one factor $f$ at a time in the
four-step shift. At each interchange the current group is
$Q(c;a,b;d;-)$ with $c=a-2$, $d=b+1$. After the two shifts
one compares on $[a,d+1]$, so the choices lifting off the first
two layers disappear. Through $d$ ordinary composition commutes
by naturality in the suspended source. For the extra layer consider
the obstruction $u$ in the classifying GEM at $d+1$. The two
extensions use the null of $u$ after the first pullback, pulled
back once more. Changes of that null vanish after the second
pullback, since both factors are trivial on mod-two cohomology.

To compare the two nulls write the source as $A\wedge S^m$,
$f=f'\wedge 1$ and the other factor as $1\wedge\eta_m$.
The high suspensions allow a common $m\ge3$, by desuspending the
finite skeleta in the stable range. For each GEM coordinate write
$u=u'\times\iota_m$ using the reduced external product and the
fundamental class on $S^m$. Choose nulls of $u'f'$ and
$\iota_m\eta_m$. The reduced external product of these two
homotopies is a square of maps with two constant sides. Its
other two sides are exactly the two nulls being compared. This
proves equality through $d+1$, and hence in the shifted image
group. The comparison also works at the ends of the sequence
using the stable identifications of suspended spheres.

Now $y-w\eta$ starts at 32 through grade 33. Its $\bar\kappa$
product starts at 36 with bit 8 zero by the table at $Y_{36}$.
It represents $y\bar\kappa$ in the indicated $Q$ group, which
is the image in the relative interval $[33,36]$. The ambiguity
on passing back to $[35,36]$ comes from connecting classes on
$[33,34]$. For two representatives starting at 36 their difference
therefore has symbol in the incoming space from 33 and 34,
$\langle7,64,128\rangle$. Equivalently the intervening null at
35 is unique up to the zero first differential from $X_{35}$.
It follows that the product through 34 lifts through 35 with
obstruction at 36 missing bit 8. The same corrections at 33
and 34 as before put its projection through 32 in the actual
image. This proves the asserted cutoff for $D_L$.

## The two-cell input

Write $p=p_{1085}$ in the ordinary chart. On $U(183,28)$ the
second columns are $0,0,8,0$ and the third columns on $1,2$
are $p\cdot4,4$ modulo $\langle40\rangle$. Hence
$x=1+p\cdot2$ lifts through 31 on the bottom.

The [signed check](right_cone.hpp) gives the following extension
to $K$. Use bottom $x$ and initially zero top at 28. Both first
obstructions vanish. The only possible second obstruction on
the top is bit 16 at $U(184,30)$, from the bottom unit 2.
If present, cancel it by the ordinary second column of the top
unit $1$ at $U(185,28)$. Choose a lift through 30 whose bottom
extends through 31. This is possible since changing the bottom
at 29 has zero first obstruction on the top, and the top inputs
do not affect the bottom.

At 31 the entire top obstruction is removable. In increasing
order the changes
$$
 U(185,29)[1],\quad U(183,29)[1],\quad
 U(183,29)[16],\quad U(183,29)[32]
$$
have top second columns $1,2,4,8$ and zero bottom second column.
Each starts at 29 with zero first obstruction. For the bottom
changes the signed check reads $Sq^2$ to the top and scalar
entries to the bottom. All intervals to these outputs are direct
or empty, so these values are realized by the
[upward closure argument](../60-incoming32/#direct-columns-and-partial-lifts).
This constructs $\theta_K$ for either value of $p$.

Finally the $e_0$ columns on $U(183,28)$ are $4,8,272,64$ in
$X_{32}$. The two products thus give $4+p\cdot8$ and $4$.
They agree with each other and with 1 modulo the
[known incoming space](../52-middle/#passing-to-the-grade-model)
$\langle13,8,64,256\rangle$. This proves the image and rank
claims, also when the last direction is hit. The quotient by
actual doubles gives the middle summand of
[$h=S_{30}+S_{32}+S_{34}$](../74-theory/cuts.md).

## Verification

Run both commands from the repository root.

    python3 -B math/75-h/right.py
    python3 -B math/75-h/right_cone.py

The first uses the [chain lifts of §74](../74-rank/primary.py)
in the upper strip through stable internal degree 24 and checks
the chart entries and pair counts. The second checks the direct
columns on the cone in a signed window of 828 primary generators.
