# Three tests for the high rank

See [H.md](../../H.md) for the combined proofs, the exact refined
integer projection and the remaining questions.

Use [the standing hypotheses and notation of §74](../74-global/).
For $G=\pi_{200}(S^3)_{(2)}$ and $T=F^{35}G$ the target is
$$
 h=\dim_{\mathbb F_2}(F^{30}G+2G)/(T+2G)
   = S_{30}+S_{32}+S_{34}.
$$
The [three Moore classes](../74-theory/cuts.md) through 35 are
$u$ from $X_{34}[6]$, $v$ from $X_{35}[21]$ and $w$ from
$X_{30}[3]$. The map $\pi$ below is pullback along the pinch
$S^{199}\cup_2 e^{200}\to S^{200}$. The rank of the three
images is $h$. The value of $h$ remains open.

## Consequences for pairs

The [new marked comparison](erjoint.md) proves $\theta=c_{21}=0$.
The [comparison at 30](b30.md) proves $c_{30}\le i_{18}$ and
excludes $(25,3),(25,4)$.
The [incoming calculation at 18](i18.md) gives $i_{18}=1$.
In the common placement, $A_2+A_3=1$. The [updated count](i18count.py)
leaves 48 signatures. Several signatures may project to one pair.

| Condition | Pairs |
|---|---:|
| Current constraints | 16 |
| $h=0$ | 7 |
| $h>0$ | 11 |
| $\pi u$ or $\pi v$ nonzero | 10 |
| $\pi u\ne0$ | 8 |
| $S_{30}=1$ | 11 |
| $i_{34}=1$ | 11 |
| $i_{34}=0$ | 12 |

A proof of $h>0$ would remove exactly
$$
 (26,2),(26,3),(27,1),(27,2),(28,0).
$$
Run the following from the repository root.

    python3 -B math/75-h/c21test.py
    python3 -B math/75-h/erjoint.py
    python3 -B math/75-h/c21count.py
    python3 -B math/75-h/a29.py
    python3 -B math/75-h/a28.py
    python3 -B math/75-h/count.py
    python3 -B math/75-h/w.py
    python3 -B math/75-h/i18.py
    python3 -B math/75-h/i18count.py

On the 411 refinements before the restrictions at 21, $t_{27}=1$ by the [joint bounds](../74-rank/joint.md).
The bound $a+b\le27+\tau+S_{30}$ from
[the involutive source](w.md) combines with $\tau\le2+h$ to give
$a+b\le29+h+S_{30}$. The four cases with $a+b=30$ and $h=0$
drop out. Each pair still has a witness for positive $h$.
With $S_{21}=1$ the [lower bound](../../H.md#a-sharper-rank-bound)
improves to $a+b\ge28+h$.

## The obstruction at 34

The [incoming calculation](u.md) defines the bit $\chi$ of the
eleventh differential to 34. The [Moore extension](sat.md#a-prescribed-moore-extension-from-grade-23)
and [its two simultaneous sums](factor.md) give
$\chi=1+(1+f)D$. A [second Moore comparison](adj201r.md)
forces $f=0$. In the signed coordinates used there,
$$
\begin{aligned}
 \chi &=\langle U(207,23)[32],U(206,32)[32]\rangle,\\
 1+\chi &=\langle U(207,25)[2],U(206,32)[32]\rangle.
\end{aligned}
$$
These are direct scalar entries. Either a one on the first
or a zero on the second forces $i_{34}=1$. A zero on the first
does not rule out a longer incoming differential.

There is a separate [right product with $\kappa$](kappa.md)
giving an exact image test for $i_{34}$ and a necessary condition
for $S_{34}=0$ in a degree-215 quotient.

## The terminal class at 35

A nonzero $\pi v$ would already give $h>0$. The present detection
is **relative**. The [stable obstruction](v.md) is nonzero on
layers 27 through 35 and [the five-sphere calculation](hopf.md)
extends that result to layers 26 through 35. The
[combined argument](c24.md) now gives
$$
       \boxed{\pi^*v\ne 0\text{ on }P[24,35].}
$$
Any absolute half requires an incoming source at 22 or earlier
on the five-sphere for $H v$. This leaves the absolute pinch open.

The [stable product](period.md) and the [corrected lift](moore.md)
exclude the proposed stable tenth differential from
$S(196,24)[4]$. A [square argument](early.md) treats the stable
source at 22. The leading symbols on the five-sphere at
[22](period22.md) and [23](v23.md) stabilize into second images.
Removing such an image can leave a later stable symbol.

The [restriction to 27](v27.md), [secondary left products](vleft.md)
and [Hopf reduction](hopf24.md) give a necessary condition at 22.
After the connecting subtraction the leading symbol must have
the form $H\zeta$ with $[4]\zeta=1$ on $Z_{23}$. The
[Moore representative](v22.md) of $Z_{22}[2]$ must pass a
[single stable quotient test](c24.md#the-terminal-obstruction).
An [example through 27](vleft.md#what-changes-for-a-five-sphere-source-at-22)
realizes this first bit. Its lift through 33 is open.
The [stable Moore calculation](eta20.md) and
[mixed cancellation](hopfmix.md) give partial information about
that test.

The [sphere and cone products](right.md) and
[their divisibility tests](right_pinch.md) give further necessary
conditions on $S_{32}$. The [stabilized Hopf operation](adjhopf.md)
shows $\dim V_{28}/V_{32}\ge A_{28}+A_{29}$, with a
[stronger test when the restriction through 19 is zero](adjhopf24.md).

The [stable ninth differential](at22.md) is necessary even for
[a source from 21](at21.md). A [mixed comparison at 20](at20.md)
leaves only $0,6,24,30$ at $Y_{21}$. The [stable reduction from
18](stable19.md) also removes the apparent bit 2 at 19. The
[degree-207 line](adj201-207.md) and [four-layer kappa test](kstable.md)
give independent restrictions on the class at 34.

## The class at 30

Before the reduction at 29, the [involutive source](w.md) improves the count of possible
intermediate ranks from 1,650 to 1,366 without changing the
pair projection. The [Moore products](wlift.md) give a common
source for two of the late tests.
The [degree-199](adj199.md) and [degree-201](adj201.md) results
bound the surrounding doubles. In particular, a nonzero double
in filtration at least 19 of the degree-199 group through 35
would force $S_{30}=1$. The 26-pair projection in the degree-199
calculation uses the earlier 40-pair checkpoint. No such double is
asserted here.
