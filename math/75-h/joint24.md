# All three high pinches are independent down to layer 24

Use the hypotheses of the [finite cuts](../74-theory/cuts.md),
[low stage quotient](sat.md) and [relative exponent calculation](h30xi.md).
Cutoffs are inclusive. Write $B[i,j]$ for the ordinary three-sphere interval,
$B_j$ for the absolute stage and $X,Z$ for degrees 200 and 201.
Use the same letters for homotopy groups of an interval, with
$X_j^{\rm abs}=\pi_{200}B_j$. Write $P_n=S^n\cup_2 e^{n+1}$,
and $\pi$ for pullback by the top pinch of $P_{199}$.
The kernel of this pullback is the whole subgroup of doubles.

Take the three classes from the finite cuts. Use lifts of
$w=X_{30}[3]$ and $u=X_{34}[6]$ through 37, and the terminal class
$v=X_{35}[21]$ through 35. Then
$$
 \boxed{\dim\langle\pi w,\pi u,\pi v\rangle=3
          \quad\text{in }[P_{199},B[24,35]].}                \tag{1}
$$
In fact on this interval they span the pinch of the entire image of
$X[30,37]$. The result is relative. It does not give an absolute
lower bound on $h$.

## An elementary calculation with the two endpoints

Let $U=X[24,35]$ and write $F^t U$ for the kernel of restriction
through $t-1$. Let $a_3,a_4$ be the temporary lifts on
$X_{33}[128],X_{29}[4]$ through 35. Let $d\in U$ be the
connecting image of the terminal $Z_{23}[8]$ through 23.
It is supported from 30 by the [lift through 29](../44-doubling/through28.md#a-fourth-incoming-direction-at-30).
It can be zero. We claim
$$
             2U\cap F^{30}U=\langle 2a_3,2a_4,d\rangle .       \tag{2}
$$
The first two are independent even absolutely. The third maps to
zero absolutely and is a double here since
$Z_{23}[8]=2z$ through 23 for a lift of $Z_{20}[2]$ by
[the low double calculation](sat.md#quotienting-by-all-doubles-at-the-low-cutoff).
Apply the connecting homomorphism from the absolute cutoff 23.

Suppose $2x\in F^{30}U$. By the
[cut decomposition](../74-theory/cuts.md#the-rank-formulas),
the absolute image of $x$ through 35 belongs to
$F^{30}X_{35}^{\rm abs}+\langle a_4\rangle$. Indeed its actual
component starts at 24, hence at 30 by
[the candidate list](../73-doubles/#candidate-list), and all
temporary or terminal generators except $a_4$ start at 30 or later.
Lift the first term on $[30,35]$. Exactness gives
$$
                 x=t+k a_4+\partial z,\qquad
 t\in F^{30}U,\quad z\in\pi_{201}B_{23}.
$$

The double $2t$ vanishes through 34 by the
[relative exponent calculation](h30xi.md#a-relative-group-of-exponent-two).
It is therefore terminal at 35. The terminal subgroup here injects
into the absolute group. Indeed all three absolute incoming dimensions
at 35 are supplied by second images from 33, already inside the
interval. Absolutely $2F^{30}X_{35}^{\rm abs}=\langle2a_3\rangle$
by the cut decomposition and $2F^{30}G=0$. This proves
$2t\in\langle2a_3\rangle$ on the interval.

Consequently $\partial(2z)$ vanishes through 29, so $2z$ extends
through 29. Its restriction through 22 extends through 34 by
[the quotient by all low doubles](sat.md#quotienting-by-all-doubles-at-the-low-cutoff).
It extends through 35 as well, by the same second images from 33.
Subtract this extension through 23. The result is terminal at 23
and extends through 29. By [the relative count](sat.md#the-relative-count)
it is represented by a combination of $Z_{23}[8]$ and $Z_{23}[32]$.
The latter extends through 34 by the
[eleventh differential calculation](chi_zero.md), hence through
35 after a change at 33. This leaves only $d$ in the connecting
image. This proves (2).

## Separating the three coordinates

Suppose $\lambda w+\mu u+\nu v=2x$ in $U$. Use (2).
Through 30 only $w$ can have bit 1 nonzero. Indeed the connecting
representative of $d$ has mask 4 modulo 64 at 30, and all
connecting changes from 24 on miss bit 1 by
[the incoming test](../70-grade21/#the-same-coefficient-at-the-incoming-test-at-30).
The double $2a_4$ starts at 32 after the correction from 28 by
[the partial double calculation](../52-middle/#removing-the-boundary-and-allowing-all-corrections).
Thus $\lambda=0$. Any remaining multiple of $d$ must vanish through
30 and so vanishes through 35. In detail, $Z_{23}[8]$ would then
lift through 30. Such a lift makes the symbol a boundary by
[the removal at 23](sat.md#the-relative-count), so its terminal
absolute class at 23 is zero.

The same partial double calculation gives $[5]=1$ at 32 on
$2a_4$. This is nonzero on $[24,32]$ because the incoming images
from 24 onward miss the test by the
[incoming calculation at 32](../60-incoming32/).
Hence the coefficient of $2a_4$ is zero. At 34 the test $[2]$
detects $u$ on $[24,34]$ by [the exclusion through page ten](../65-incoming34/).
Thus $\mu=0$. Finally $v$ is independent of $2a_3$ even as
a terminal element before pinch, by the
[two-layer obstruction](../74-theory/cuts.md#two-kinds-of-temporary-doubles).
This gives $\nu=0$, proving (1). In particular this proof of the
relative pinch assertion for $v$ does not require stabilization or
the [five-sphere source exclusion](c24.md).

## The full image from 30

In $U$ put $g=2a_4+v$. This class is supported from 32 and
lifts through 37. Its obstruction on $[36,37]$ is zero since
the two terms have the same obstruction 128 by the cut calculation.
A chosen null through 31 can be kept on taking this lift by the
fibre sequence. Thus $\pi g=\pi v$ belongs to the pinch of the
image of $X[30,37]$.

For the reverse inclusion remove initial symbols successively
from a lift on $[30,37]$, working in the image on $[24,35]$.
Connecting representatives used below extend over the tail.
* At 30 the possibilities are spanned by $3,4,16,32,64$
  by [the third tests](../52-middle/#the-next-possible-start).
  Use $w$, the representative of $d$, and the three internal
  connecting representatives from 27 and 28.
* At 31 only 6 remains, supplied from 29 by the same tests.
  At 32 use $g$ and the four internal images from 29 and 30
  by [the second kernel](../52-middle/#passing-to-the-grade-model).
* At 33 the lift through 36 suffices to leave only the three
  images from 29 and 31 by [the late calculation](../74-theory/a29.md#retaining-the-correction).
  At 34 use $u$ and the two second images.
* At 35 the kernel of the obstruction through 37 modulo the
  second images from 33 is precisely $\langle 2a_3\rangle$.

The internal removals are zero on adjoining their source layers.
Equivalently one can subtract their full connecting lifts on
each remaining interval before proceeding to the next symbol.
Since $d$ and $2a_3$ are doubles in $U$, this proves the span assertion.

## One quotient at 23 measures the entire loss

Use the source $P_{200}$ with bottom inclusion $i$. Let
$L_{29}$ be the image of actual degree-200 classes through 29.
For a wholly finite prescription use the image through 29 from 36.
Inside $[P_{200},B_{23}]$ define
$$
 \begin{aligned}
 D&=\operatorname{im}\big(\{m\in[P_{200},B_{29}]:i^*m\in L_{29}\}
                     \longrightarrow[P_{200},B_{23}]\big),\\
 E&=\operatorname{im}\big([P_{200},B_{35}]\longrightarrow[P_{200},B_{23}]\big).
 \end{aligned}
$$
Then $E\subseteq D$ and
$$
      \boxed{D/E\cong
       \ker\big(\langle\pi w,\pi u,\pi v\rangle_{[24,35]}
             \longrightarrow [P_{199},B_{35}]\big),\qquad
       h=3-\dim_{\mathbb F_2}D/E.}                             \tag{3}
$$
For the inclusion, the bottom of a Moore map is an involution.
An involution through 35 has no $a_4$ coefficient by independence
of the two temporary doubles from the actual doubles. The other
temporary classes restrict to zero through 29.

The map in (3) from left to right is the connecting homomorphism
from the cutoff 23 with Moore parameter, using
$P_{200}=\Sigma P_{199}$. Its kernel on $D$ is exactly $E$.
To see that its image is in the displayed span, take the indicated
map through 29. On connecting into $[30,37]$ its bottom vanishes
since that bottom extends. Hence the connecting class there is
a pure pinch by the Moore sequence. Restricting to $[24,35]$ and
using the full image assertion proves the inclusion.

Conversely write a kernel element as the pinch of a combination
$r$ of $w,u,g$ lifted on $[30,37]$. Its absolute restriction through
35 is $2x$ for some $x\in X_{35}^{\rm abs}$. Since $r$ lifts
through 37, the obstruction 128 of $2a_4$ forces the $a_4$
coefficient of $x$ to be zero. Hence $x|_{29}\in L_{29}$.
Choose a homotopy identifying $2x$ with the absolute image of $r$.
Its projection together with the specified null of $r$ through 29
gives a null of $2x|_{29}$, hence a Moore extension of $x|_{29}$.
The connecting map for this extension to $[30,35]$ is the pinch
of $r$ up to sign. Indeed lift its bottom by $x$ and the remaining
top-cell obstruction is twice that lift with the specified null,
as in the [Moore obstruction argument](../74-rank/flags.md#why-the-finite-condition-suffices).
On adjoining down to 24 this gives the prescribed kernel element.
The sign has no effect on a pinch. This proves surjectivity, and
(1) and the [absolute test](../74-theory/cuts.md) give (3).

## The exact rank through the next three lower endpoints

Let $h_s$ be the rank of the three pinches on $B[s,35]$,
so $h_{24}=3$. Let $\alpha=z_{23}$ and, only if $\alpha=0$,
let $\beta$ be the [second test on the unit at 22](z22joint.md).
Put $d_{22}=0$ if $Z_{22}[2]$ lifts on $B[22,34]$, and
$d_{22}=1$ otherwise. Then
$$
  \boxed{h_{23}=h_{22}=h_{21}=3-d_{22},\qquad
  d_{22}=\begin{cases}1&\alpha=1,\\ \beta&\alpha=0.\end{cases}}     \tag{4}
$$
Thus these three layers together cost at most **one** relation.
When one occurs, it is generated by the connecting class of
$Z_{22}[2]$. It has a nonzero $w$ coefficient when $\alpha=1$
and is the $u$ relation when $\alpha=0$.

First, the ordinary image of $X[30,37]$ in $X[23,35]$ is spanned
by $w,g,u,2a_3$, since $d$ disappears on adjoining 23.
These four are independent before pinch. The first three are
detected in order at 30, 32 and 34 by
[the test from 23](../70-grade21/#the-same-coefficient-at-the-incoming-test-at-30),
[the exclusion from 20](from20.md) and [the eleventh differential](chi_zero.md),
respectively. The last is nonzero absolutely.
The connecting class of the literal unit $Z_{22}[2]$ belongs
to this image, since it lifts through 29. It is a double in
$X[23,35]$ by [the low double](sat.md#quotienting-by-all-doubles-at-the-low-cutoff)
$2Z_{20}[1]=Z_{22}[2]$ through 22, with the stated corrections.
If $d_{22}=1$ the indicated obstruction at 30 or 34 makes this
a nontrivial relation after pinch. In the latter case the
obstruction has been cleared through 33, so no $g$ term occurs.
This proves $h_{23}\le 3-d_{22}$.

On adjoining 22, the ordinary image through 34 loses exactly
$d_{22}$ dimensions. Indeed an additional relation there must
come from a single-layer $Z_{22}$ class lifting through 29.
Modulo symbols extending over the tail its only possibility is 2
by [the reduction at 22](sat.md#restricting-farther-to-grade-19).
The actual obstruction of that symbol is as above. The terminal
$2a_3$ still injects. The [relative half lemma](half21.md)
shows that passage from 22 to 21 introduces no new pinch
relation on the span, since all its representatives are
supported from 30. We check that doubles on $[22,35]$ do not
give a further loss among $w,g,u$.

**Halves with absolute restriction zero through 23.**
For any $x\in X[22,35]$ of this kind the proof of (2) gives
$$
                   2x\in\langle 2a_3,2a_4\rangle.              \tag{5}
$$
Indeed use the same decomposition of its absolute image.
Here the connecting source $z$ is through 21.
If $z$ extends through 22, its double extends through 34 by
[the low quotient](sat.md#quotienting-by-all-doubles-at-the-low-cutoff),
hence through 35. The sole obstruction at 22 is 4, by the
[raw tests at 22](half21.md#keeping-the-terminal-equality),
supplied by a lift $z_0$ from $Z_{19}[1]$ by the
[third chart](z19lift.md#through-29). Now $2z_0$ through 21
is supported on the last layer. Indeed the
[primary check](joint24.py) gives $R Z_{19}[1]=0$, so $eR$
vanishes through 20 by the shifted power formula. Its connecting
image is twice a class starting on $X_{22}[4]$, zero through
24 by [the Moore test at 22](half21.md#keeping-the-terminal-equality).
Thus the terminal representative of $2z_0$ lifts through 24.
The third test excludes unit 1 at $Z_{21}$ and the other unit
extends over the tail by [the same calculation](half21.md#keeping-the-terminal-equality).
Subtracting $z_0$ when necessary proves (5).

**The possible start at 23.** An arbitrary half on $[22,35]$ has
absolute image through 23 either zero or represented by
$X_{23}[12]$, by the cut decomposition, the incoming image at 22
and [the raw test at 23](../54-grade23/). The second case requires
$\alpha=0$ by [the common projection](../70-grade21/).
If $\alpha=\beta=0$ take the lift of $Z_{22}[2]$ through 34 and
extend it through 36 by the second and third images at 35 and 36.
The [low-symbol comparison](r23half.md#the-low-symbol) gives an
$R$ image with absolute symbol $X_{23}[12]$ modulo the two
incoming units. It is represented on $[22,35]$ by applying $R$
to the image from $[22,36]$ in $[21,35]$. Its double is zero
on $[21,35]$ by the filtered sign identity. It is also zero on
$[22,35]$. Indeed it vanishes through 24 by the same Moore test
at 22, so any connecting difference from 21 lifts through 24
and vanishes as above. Subtract this representative if necessary.

In both cases where (5) applies, a relation on $w,g,u$ given by
such a double can involve only $2a_3$ on the right since
$2a_4$ fails to lift through 37. This costs no extra rank because
$2a_3$ is the independent terminal element. It remains to consider
$\alpha=0$, $\beta=1$. Then $u$ already vanishes after pinch.
The class $w$ is independent of $g$ after pinch. Indeed all
doubles vanish through 31 after adjoining 20 by the
[exchange argument](v20.md#assembly) and the
[lift on mask 8](z19lift.md). The direction of $w$ at 30
survives there by [the test from 19](z19lift.md#an-obstruction-at-30-seen-by-r)
since $\alpha=0$. The pinch of $g$ is nonzero by
[the exclusion on the five-sphere](hbeta.md).
This finishes (4).

The only new primary calculation is reproduced from the repository root by

    python3 -B math/75-h/joint24.py
