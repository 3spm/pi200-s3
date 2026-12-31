## Detecting involutions through 29

Let $x$ be a degree-200 class through layer 29, with the hypotheses
of [the finite doubling calculation](../74-rank/joint.md#finite-doubles-through-27).
Then
$$
                 2x=0\quad\Longleftrightarrow\quad
                 2x|_{23}=0 .
$$
In particular, this holds with both sides zero for any such lift
starting in grade 16 or later, by [the terminal calculation](../../A_28.md#a28terminal27).
The same conclusion applies to a lift starting in grade 15 with bit
1 zero.

To check the last assertion through 23, use [the null through 20](../60-grade18/#choosing-a-null-of-the-double)
with $\alpha=\beta=\gamma=u_1=0$. The absolute restrictions used
there through 19 hold for this half by [the finite calculation](../74-rank/joint.md#finite-doubles-through-27).
With that null the two bits 16 and 32 agree at 21 by
[the same argument through 21](../60-grade18/#consequences-for-jumps).
Here [the restriction by the cone of $\nu$](../50-grade21/#the-test-on-doubles)
still applies. Take $(Rx)\bar\eta$ on the image groups through
22, with bottom $2x$ there by the shifted identity $eR=2$.
It starts at 15 since $x$ does. The prescribed bottom null through
20 gives the same test at 22 as in that proof. Every representative
at 21 obtained from a null lifts through 29 using $2x$ itself. Thus
the third kernel and the failure of the literal mask 8 through 27
give vanishing through 21. The [remaining finite exclusions](../74-rank/joint.md#finite-doubles-through-27)
give vanishing through 23.

### Lifting the Moore extension

Suppose now that $2x|_{23}=0$. The exhaustion of grades 24 through
26 in [the finite calculation](../74-rank/joint.md#finite-doubles-through-27)
gives vanishing through 26. Inductively let $s=27,28,29$ and choose
a Moore extension on $P_{200}$ through $s-1$ of the restriction of
$x$. Its connecting class on $P_{199}$ in the interval $[s,36]$
has bottom in stem 199 and top in stem 200. The given lift of $x$
through 29 specifies the bottom null there. With this null the
first possible bottom coordinate is the ordinary obstruction at
$Y_{30}$, in $\langle3,16\rangle$ by
[the raw bound](../70-grade21/#the-common-projection-at-26-and-30).
At layer $s$ the remaining symbol $X_s$ is the obstruction to
extending the Moore map over that layer. It can be varied by
incoming symbols, by changing the Moore map by a pinch from
a degree-201 class through $s-1$. If it can be cleared then $2x$
vanishes through $s$, since the extended bottom agrees with $x$
through $s-1$ and the last layer has exponent two.

At 27 remove $1,4,8,32$, at 28 remove $1,2,8$, and at 29 use
$8,16$ at the end. These are all [earlier images](../70-grade21/#the-same-coefficient-at-the-incoming-test-at-30).
Apply the following tests to the connecting class. Within each
group of rows each column listed in the rightmost column has
coefficient 1 in its own row and zero in all earlier rows. Every
other column vanishes in every row.

| $s$ | Tests in order | Corresponding input units |
|---|---|---|
| 27 | $Y_{29}[8],Y_{30}[16],Y_{31}[32],Y_{31}[64]$ | $X_{27}[16],X_{28}[4],X_{27}[2],X_{27}[64]$ |
| 28 | $Y_{30}[16]$ | $X_{28}[4]$ |
| 29 | $Y_{31}[8],Y_{32}[1],Y_{32}[4],Y_{36}[16]$ | $X_{29}[1],X_{29}[2],X_{30}[8],X_{29}[4]$ |

The [signed check](h30invol.hpp) retains every later top unit,
bottom units $1,2,16$ at 30 and every later bottom unit. In each
test group the contributing inputs and reached outputs are
separate antichains and the intervals across are empty or direct.
Thus the scalar entries for the top and the $Sq^1$ entries for the
bottom use common coordinates. All tested rows vanish since the
connecting class exists through 36. Triangularity kills each listed
coefficient in turn, leaving only removable terms at the initial
layer. This proves the equivalence.

Run `python3 -B math/75-h/chi_zero.py` for the joint replay.
