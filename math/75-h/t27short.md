# A one-input test for the obstruction at 27

Work under the hypotheses of the [two Hopf products](j27.md) and
[the two Moore readings](xicollapse.md). All stages here are
inclusive. Let $a(y)$ be bit 8 of the ordinary obstruction at
$T_{27}$ of a degree-199 class through 26. Write $j$ for the
extra ordinary incoming bit at $X_{30}$. Then
$$
                      a(y)=1\Longrightarrow S_{30}=0.
$$
Indeed $j=1$ suffices on its own. If $j=0$ a lift $x_e$ of
$ey$ through 29 gives $B(x_e)=a(y)$ by [the top test on
the two products](j27.md). The [new criterion](xicollapse.md)
uses this bit even if $\xi(x_e)\ne0$.

Suppose $j=0$. Let $x_2$ be any lift from $X_{17}[2]$ in
degree 200 through 29. Its existence follows from [the
reduction at 17](a28x16.md#result-of-the-reduction) and
[the extension through 29](../../A_28.md). It is an
[involution](h30invol.md). Put $b_2=B(x_2)$, independent of
the lift by [vanishing from 18](h30B.md). Then for every
$y$ represented on $[13,26]$,
$$
            \boxed{a(y)=([1]y_{15}+[256]y_{15})\,b_2.}          \tag{1}
$$
The sum uses the indicated representative. In particular every
start at 16 or later gives zero. Even in the absence of a lift
$y$ with odd reading, $b_2=1$ would suffice for $S_{30}=0$.
No value of $b_2$ or existence of such a $y$ is assumed.

## The two successive products

Use the [early signed placement](compat.md) of the
[checker](t27short.hpp), with ordinary $Y$ coordinates.
First the scalar on $T_{17}[16]$ reads just $Y_{14}[1]$ on
the inputs from 13 through 16. Drop this input. Use the
right product cone with zero initial auxiliary. Through 17
the product starts at 15 with support contained in
$X_{15}[16,256]$ and $X_{16}[2,4,8]$ in the first two layers.
Writing $x$ for this representative, the simultaneous projection
gives
$$
 [8](\partial y)_{18}+
 \sum_{i\in\{2,8,16,32\}}[i]x_{17}=[1]y_{15}+[256]y_{15}.
$$
Here the first term denotes the scalar test at 18 on the
prescribed bottom and is zero. These are tests on the actual
product. For the reached outputs and the scalar test the
contributing inputs have no predecessors among the allowed
inputs, the outputs are incomparable and every interval is
direct or empty. This is the
[common projection](../42-two-obstructions/#why-the-tests-apply-to-a-lift).
Both readings on $Y_{15}$ are on minimal inputs.

Take the lift $x_e$ furnished by [the product argument](j27.md)
retaining this product at least through 25. The possible change
at $Y_{24}$ leaves the calculation through 17 unchanged.
Use the chosen null below 15 for its relative representative.
For the next product use the two allowed cells at 15 and
**all** inputs from 16 through 19. The reused inputs
$X_{16}[1]$ and $X_{17}[2,8,16,32]$ have no predecessors
on this list. Thus the second projection reads the same
coordinates with the chosen null, without transporting a signed
coordinate to a different computation.

The scalar at $Y_{20}[4]$ kills $[16]x_{17}$. With
$[1]x_{16}=0$, the product has zero readings through 17.
At 18 only 16, 32 and 64 can occur. The reading on 32 is
the displayed sum on $X_{17}$. Subtract
$([1]y_{15}+[256]y_{15})x_2$ from $x_e$. The new product has
bit 32 zero and still has no other possible readings except
16 and 64. In this subtraction the relative class on the
single layer at 17 changes the four readings by its symbol.

Apply the [two tests from 14](erqk.md#two-tests-when-the-half-starts-at-14)
to the difference, which is an involution through 29.
The auxiliary corrections at $W_{13}[1]$ and $W_{14}[2]$
are both unnecessary. The corrections at $W_{15}[1]$ and
$W_{16}[2]$ clear 16 and 64 while preserving the zero readings
on 4 and 8 and the two tests at 19. Hence the product through
19 is zero or the absolute image of $Z_{19}[6]$. Its bottom
therefore has $B=0$ by [the Moore comparison](b30cone.md).
Additivity proves (1).

## A necessary second test

If $j=0$ and $b_2=1$, then
$(1,0)\in(D,\xi)(F^{19} A_{29}(200))$.
Indeed the construction in [the normalization from 16](h30N.md#choosing-the-source)
uses the bottom only through 29 to choose the extension
starting at 16. Apply it to $x_2$. For $Nm$ use
[vanishing on every extension](h30comm.md) in place of the
earlier argument using the lift of the bottom beyond 29.
The same removals through 18 preserve both readings.
This condition alone does not prove $b_2=1$.

Run `python3 -B math/75-h/xicollapse.py early` from the root.
