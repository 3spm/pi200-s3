# Recovering the high rank from three Moore classes

Use the ordinary minimal tower, its comparison and convergence
hypotheses and the [endpoint theorem](../73-doubles/). Write
$A_j=\pi_{200}P_{\le j}$ with the **inclusive** last layer $j$.
Put $G=\pi_{200}(S^3)_{(2)}$, $T=F^{35}G=F^{38}G$, $W=F^{24}G=F^{30}G$,
$g=a+b$, and $B=2G$. Let $F^s A_j$ denote the kernel of restriction to
$A_{s-1}$. As in the [rank comparison](../74-rank/), put
$$
 h=\dim (W+B)/(T+B)=S_{30}+S_{32}+S_{34}.
$$
Here $S_t$ is one for a surviving dimension unused by doubles and
zero otherwise.

One can use a **single finite group** with no image correction to
recover the two multiplicities. In fact
$$
 \boxed{A_{35}\cong G\oplus (\mathbb Z/2)^3\oplus (\mathbb Z/4)^2,
 \qquad A_{36}\cong G\oplus (\mathbb Z/2)^7.}                    \tag{1}
$$
These are abstract isomorphisms. The natural maps out of $G$ kill $T$.
One can also use the image of the top pinch
$$
 \pi:A_{35}\longrightarrow[M,P_{\le35}],\qquad
 M=S^{199}\cup_2 e^{200},
$$
which has kernel $2A_{35}$ by the cofiber sequence. The smaller tests are
$$
 \boxed{\dim\pi F^{30} A_{35}=5+h,\qquad
        \dim\pi F^{34} A_{35}=3+S_{32}+S_{34}.}                \tag{2}
$$

In the second test there are two independent possible contributions
beyond the compulsory three. For a test with **no** compulsory
contribution take the following elements of $A_{35}$.

* Let $v$ be the image of the terminal symbol $X_{35}[21]$.
* Take $u$ from any relative lift of $X_{34}[6]$ through 37.
* Take $w$ from any relative lift of $X_{30}[3]$ through 37.

The lifts exist by [§52](../52-high/), [§51](../51-tail/) and
[§73](../73-doubles/). Then
$$
 \boxed{\begin{aligned}
 \dim\langle\pi u\rangle&=S_{34},\\
 \dim\langle\pi u,\pi v\rangle&=S_{32}+S_{34},\\
 \dim\langle\pi u,\pi v,\pi w\rangle&=h .
 \end{aligned}}                                                \tag{3}
$$
Using [rank one](../74-global/rank-one.md) and the [late incoming bound](a29.md),
$\pi u\ne0$ implies $g\ge28$. Also $\pi v\ne0$ alone implies $g\ge27$, $a\ge24$ and
$b\le4$, while $\pi v=0$ implies $S_{32}=0$ and $g\le32$.
These assertions include the case where $\pi v=\pi u\ne0$.
They follow from (3) and the [joint bounds](../74-global/).
The actual value of $\pi v$ has not been determined.

## Two kinds of temporary doubles

Write $I_j$ for the image of $G$ in $A_j$. By the
[projection theorem](../51-tail/#consequences), $I_{34}$ is the image of
$A_{36}$ and projection identifies $I_{36},I_{35},I_{34}$ with $G/T$.
The restriction $A_{36}\to A_{34}$ has kernel of length eight. Indeed in
each of $X_{35},X_{36}$ there are seven units, three incoming dimensions
and four outgoing dimensions, with no surviving class. For 35 the three
second images are $2,8,64$ in the original basis, and for 36 there are
two second images and one third image. These are the
[known counts](../51-tail/#the-two-fourth-differentials).
There is no first scalar differential. Thus
$$
 A_{36}=I_{36}\oplus F^{35}A_{36},
$$
and the second summand is elementary since the primary double on $X_{35}$
vanishes. This proves the second statement in (1) since $T$ is a split
involution.

For $A_{35}$, the kernel $K=F^{35}A_{35}$ is elementary of rank four
with representatives $1,4,16,32$ at $X_{35}$. The obstruction
$$
           A_{35}\longrightarrow Y_{36}
$$
has rank four. Its kernel $I_{35}+K$ equals the image from $A_{36}$
by the projection theorem and the vanishing first differential. Its
image has the following four generators, using
[§52](../52-high/#targets-through-grade-36),
[§62](../62-lambda/) and [§60](../60-stable29/).

| Class | Initial symbol | Obstruction in $Y_{36}$ |
|---|---|---|
| $a_1$ | $X_{34}[2]$ | $64$ |
| $a_2$ | $X_{33}[2]$ | $7$ modulo $64$ |
| $a_3$ | $X_{33}[128]$ | $128$ modulo $64$ |
| $a_4$ | $X_{29}[4]$ | bit $8$ nonzero |

Use the indicated relative lifts to define the four representatives.
The first three double to the terminal symbols $64,8,32$, respectively.
For the first one this is the primary $Sq^1$ column. For the next two,
the primary double out of 33 is zero. In the interval $[33,35]$ the
second obstruction of each input vanishes, and the direct $Sq^1$
coefficient across two layers is respectively $8,32$. To see this by
the Moore extension test, use the bottom input at 33 and zero on the
top there. Both first obstructions vanish. The second top obstruction
is the displayed operation on the bottom, as every input-output interval
is direct or empty. A change on the bottom at 34 adds at most $64$
by the primary column, and a top change at 34 has zero first scalar.
Equivalently use the upward closure of the single bottom input with
constant null on the top, since the primary column out of 33 into
$X_{34}$ vanishes. After passage to $A_{35}$ the vectors $64,8$
vanish and $32$ is nonzero. Therefore
$$
             2a_1=2a_2=0,\qquad 2a_3=X_{35}[32]\ne0.          \tag{4}
$$

For the fourth class keep **two layers of the obstruction together**.
Let
$$
        \partial:A_{35}\longrightarrow \pi_{199}P[36,37]
$$
be the connecting map. On the latter group the double of a class
with bottom $y\in Y_{36}$ lies in $Y_{37}$ and has symbol
$[8](y)\,128$ by the primary column. The inclusion of $Y_{37}$ is
injective by minimality. In particular
$$
                         \partial(2a_4)=128 .                  \tag{5}
$$
On $K$ this same connecting map takes values in $Y_{37}$ and is the
second column. Its values on $1,4,16,32$ are $20,4,144,0$, so
$\partial v=128$ and its kernel on $K$ is spanned by $2a_3$.
The nonzero value in (5) shows that $2a_4$ is independent of
$I_{35}$ and $2a_3$. The latter is independent of $I_{35}$ by
projection to $A_{34}$. Also $2a_4\in I_{35}+K$ since it lifts
through 36. It starts above 29, so its $I_{35}$ component comes from
$W$, which is killed by two. Hence $4a_4=0$.

It follows that $A_{35}$ has exponent at most four and
$$
 \ell A_{35}=\ell G+7,\qquad
 2A_{35}=2I_{35}\oplus\langle 2a_3,2a_4\rangle .
$$
This proves the first statement in (1), and also shows that
$\pi$ on $I_{35}$ has kernel precisely $2I_{35}$.
The two extra doubles here need not reduce to two extra doubles
at the preceding stage.

## The rank formulas

Under the inclusion of $G/T$ as $I_{35}$ followed by $\pi$, the
images of $W,F^{32}G,F^{34}G$ have dimensions
$h,S_{32}+S_{34},S_{34}$. The four temporary generators above
are independent modulo $I_{35}+K$, with initial grades $34,33,33,29$.
For $s=30,34$, the subgroup $F^s A_{35}$ is generated by
$F^s I_{35}$, $K$, and the temporary generators of initial grade at
least $s$. Indeed the four outgoing classes have independent
leading symbols modulo classes lifting through 36 and corrections
from larger grades. This follows also by counting the
outgoing ranks on the interval starting at $s$. Both extra doubles
belong to $F^{30} A_{35}$. In degree 30 there are three temporary
generators and four terminal units besides the actual image, giving
$h+3+4-2=5+h$.

By (5) the sum $2a_4+v$ belongs to $I_{35}+\langle 2a_3\rangle$.
Its projection through 32 is supported on grade 32, with test
$[5]=1$ before additional boundaries by the
[partial double calculation](../52-middle/). In particular it is
zero through 31 and spans the actual grade 32 if that grade is
nonzero. Thus $\pi v$ is the image of an actual class in $F^{32}G$
and spans the quotient of that image by the image of $F^{34}G$,
since there is no surviving grade 33. Both statements hold if this
quotient is zero. The same projection argument shows that $u,w$
are in $I_{35}+\langle 2a_3\rangle$, since their lifts through 37
make $\partial$ vanish. Their indicated symbols span the respective
quotients for $34,30$ when nonzero. This proves (3).

Finally the three independent contributions to $\pi F^{34}A_{35}$
in addition to $\pi u,\pi v$ are those of $a_1$ and the terminal
units $1,4$. The first has nonzero obstruction at 36, and the other
two have independent obstructions at 37 modulo $128$. These tests
annihilate doubles by (4) and (5), and annihilate $I_{35}$. They
account for all contributions since the remaining terminal units
are generated modulo them by $v$ and $2a_3$. This proves (2).

## Verification

Run `python3 -B math/74-theory/cuts.py` from the repository root.
The [signed test](cuts.hpp) uses the unmodified input and widths
of [§41](../41-incoming37/) for the primary columns, the two direct
secondary doubles and the second columns at 35. The four rank
inputs at $Y_{36}$ and the projection theorem are the results
linked above.
