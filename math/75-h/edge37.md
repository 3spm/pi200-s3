# A relative isomorphism at 31 and 32

Use the hypotheses and symbols of [the seventh differential](w23edge.md).
With the ordinary three-sphere tower $B$, put
$$
\begin{split}
 L&=\operatorname{im}(\pi_{201}B[31,37]\to\pi_{201}B[23,32]),\\
 K&=\operatorname{im}(\pi_{200}B[32,36]\to\pi_{200}B[23,34]).
\end{split}
$$
Then, applying $R$ to the long lifts, we have
$$
             \boxed{R:L\xrightarrow{\cong}K,\qquad
                 L\cong K\cong(\mathbb Z/2)^2.}                  \tag{1}
$$
The rank left in $K$ on adjoining all earlier layers and
quotienting by the projection of actual doubles is $S_{32}+S_{34}$.

## The obstruction one step higher

Let $z$ be a degree-201 class on $[31,36]$ with initial symbol
$bZ_{31}[2]$, $b\in\mathbb F_2$. Use the following three bits.

* $D$ is bit 32 of the obstruction at $X_{37}$.
* $t$ is bit 256 of its right product with $\eta$ through 34
  starting at 31. The [intrinsic test](w23edge.md#an-intrinsic-test-at-31)
  uses only the restriction through 35 for this bit. The
  calculation also applies with zero initial symbol.
* $d$ is the test $[5]$ at 32 on $Rz$ after adjoining down to 23.
  The primary column at 31 vanishes, so we can represent the
  image starting at 32. This test is independent of the choice
  by [the incoming exclusion](from20.md). When $b=0$, it reads
  bit 4 at $Z_{32}$ by the primary comparison, since bits 1 and
  16 there vanish by the second tests on $X_{34}[1,4]$.

All three are additive on this domain. We claim
$$
                            \boxed{D=t+d.}                      \tag{2}
$$

### The kernel of the two initial tests

Suppose $b=d=0$. To remove the symbol at 32 take connecting
classes from
$$
 W_{28}[2],\ W_{28}[4],\ W_{29}[2],\ W_{30}[2],\ W_{30}[4].
$$
Each has no earlier obstruction. Their masks at 32 are
$128,64,10,8,32$ respectively. These span the remaining five
units. They extend over the tail, so preserve $D$. They
also preserve $t$. Indeed in the upward closures none of
these inputs reaches $Z_{33}[1]$, which is the only input to
the terminal bit for the prescribed null on the cone as in
[the intrinsic test](w23edge.md#an-intrinsic-test-at-31).
The changes vanish in $L$ whenever the long lift exists.

We are reduced to an input starting at 33. On the joint projection
in [the upper window](edge37.hpp), the obstruction bits $8,64$
at $X_{35}$ give the two relations
$$
                z_{33,1}=z_{33,4},\qquad z_{33,8}=z_{33,16}.
$$
On their common kernel the sum of bit 16 at $X_{36}$ and bit 32
at $X_{37}$ reads $z_{33,1}$, allowing all corrections at 34 and 35.
These are direct or empty intervals with no input predecessor on
the contributing inputs. The term at 36 is zero. The remaining
bit is $t$, again by the cone test in this same diagram.
This gives (2) on the kernel.

### Two lifts on the nonzero initial symbol

Construct the first lift $\lambda$ in the upper window of
[the checker](edge37.hpp). The input $Z_{31}[2]$ needs just
a correction on $Z_{34}[1]$ to clear bit 4 of $X_{36}$.
The other outputs through 36 vanish, as does bit 32 of
$X_{37}$. Use the upward closure of these two inputs. The
projection onto all the obstructions through 36 and the last
bit uses direct or empty intervals with incomparable endpoints
on each side. The closure does not contain $Z_{33}[1]$, so
$t(\lambda)=0$ by the cone rows in this same diagram. Since the
obstruction at 37 is raw, it belongs to $\langle4,18,32\rangle$
by [the calculation of $X_{37}$](../41-incoming37/).
Any such obstruction without bit 32 is removed by second
images from 35. Thus $\lambda$ can be taken through 37.

For the other lift use the [temporary class $a_4$](../74-theory/cuts.md#two-kinds-of-temporary-doubles)
starting at $X_{29}[4]$ through 35. The product $ea_4$ extends
through 36 and has obstruction $X_{37}[32]$ by the primary
$\eta$ column on bit 8 of $Y_{36}$. This is the
[one-step rule](right.md#filtration-shift-and-the-last-obstruction).
On the cone use auxiliary inputs $W_{26}[1],W_{28}[1]$.
The three columns from the bottom and these two auxiliaries
up to grade 31 are
$$
            (16,0),\qquad(16,3),\qquad(0,1)
$$
at grades 30 and 31, with nothing earlier and no contributions
from subsequent bottom choices. All contributing inputs are
incomparable, and the intervals to the reached outputs are
direct. This gives a representative $\theta$ from 31 with
$b=1$. In the upward closure there is no $Z_{33}[1]$
predecessor among any of these permitted inputs. As in the
seventh differential this gives $t(\theta)=0$. The connecting
changes do not affect $D$.

By the [shifted power identity](../74-rank/joint.md#finite-doubles-through-27),
$R\theta=2a_4$ through 32 after adjoining 23. The
[calculation relative to 28](from20.md#the-stable-obstruction-of-a-connecting-class)
gives $[5]=1$, unchanged on adjoining 23 through 27 by
[the incoming exclusion](from20.md). Thus $d(\theta)=1$.

The difference $\theta-\lambda$ has $b=0$ and $D+t=1$.
By the kernel argument its $d$ is one. This proves $d(\lambda)=0$
and proves (2), by subtracting $\lambda$ and $\theta-\lambda$
as necessary to put any input in the kernel of $(b,d)$.
No identification of a secondary coordinate in different
diagrams has been made.


## The relative isomorphism

Normalize the initial symbol at 31 using $W_{28}[1],W_{29}[1]$
as in [the seventh differential](w23edge.md). Its remaining
symbol is $b Z_{31}[2]$. The $R$ image belongs to $K$.
Indeed take $R$ on $Q(30;31,36;37)$. The vanishing primary
column at 31 lets us lift off that layer, since there are no first
boundaries there. Then restrict to $[23,34]$.

This value depends only on the class in $L$. If two lifts
have the same class there, the difference after adjoining down
to 23 admits a representative on $[33,37]$. The symbols at 33
and 34 are removable by sources from 31 on. At 33 the third test
leaves only $7,56$ and the fourth excludes 7. At 34 the second
kernel is already filled by incoming changes. These are precisely
the [late raw cycle calculations](adj201.md#the-late-raw-cycles),
which use the lift through 37 here. The difference now starts
at 35 after adjoining 23, and its $R$ image vanishes through 34.
For this comparison keep the two original inputs in
$Q(23;31,36;37)$ and use naturality of the filtered operation.

Both images have order at most four. For $L$, after the normalization
at 31, the kernel of the initial symbol on the domain maps to
a space of dimension at most one by the five changes at 32.
For $K$ the symbol $[5]$ at 32 suffices up to the removal
of 33 and the single test $[2]$ at 34 by
[the same incoming changes](w23edge.md#an-intrinsic-test-at-31).
All these changes vanish after adjoining 23.

Now $R\lambda$ has $[5]=0$ and is nonzero by
[the marked obstruction](w23edge.md#an-intrinsic-test-at-31).
It therefore equals $u$ on $[23,34]$. To get the other generator
add a lift of $Z_{33}[7]$ through 36 to $\theta-\lambda$. This
turns $D$ to zero by the fourth differential and does not change
$d=1$. As above, the second images now clear the obstruction at
37. We have an input with $b=0$ and $d=1$ extending through 37,
and the five changes at 32 give the initial symbol 4. Its $R$
image is independent of $u$. Both images are killed by two
since $2R=0$ on [the accelerated comparisons](../74-rank/correction.md).
This proves (1).

Finally the image of $K$ in the absolute group through 34 is
precisely the projection of $F^{32}G$. Use the [projection
theorem](../74-theory/cuts.md#two-kinds-of-temporary-doubles)
to match a lift through 36 by an actual class through 34,
and conversely use the relative representative of any such
actual class. The kernel of the projection of $G$ is
$F^{35}G$. This proves the asserted rank in the quotient by
actual doubles.

## Check

Run `python3 -B math/75-h/edge37.py` from the repository root. The
ordinary windows are [the upper diagram](h30sigma.md) for the
five changes and the product of $a_4$, and the primary strip of
[§41](../41-incoming37/) with the second and third charts of the
upper diagram wherever available. The latter window uses stems
187 through 214 and grades 29 through 40, starting above all
the basis changes. Both use the [common placement](../../A_28.md#a28translation).
The arguments `sphere` and `late` select the corresponding checks.
The primary $R$ test uses [the same comparison](h30B.py) as the
seventh differential.
