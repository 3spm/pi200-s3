# Stable right products from filtration 18 through the test at 25

Write $L$ for the stable sphere tower in the conventions of
[the terminal test](v.md) and $S(n,s)$ for its second page.
Assume the signed hypotheses of [the lift at 24](moore.md).
Suppose that $t$ is a stem-195 class on $L[18,25]$ and that the
absolute restriction of $\eta t$ through 25 extends through 33.
Then
$$
              \boxed{\eta t|_{25}\text{ extends absolutely through }34.}
$$
In particular the
[stable obstruction at 29](adjhopf.md#the-relative-obstruction-at-29)
cannot arise from a degree-200 source starting at 19 or later.

## A relative Moore lift of a partial double

We give the argument for spectra. Let $F\to E\to B$ be a fibre
sequence, $M=S^{194}\cup_2 e^{195}$, $p:M\to S^{195}$ the pinch
and $f:S^{196}\to M$ any coextension of $\eta$. Suppose
$t\in\pi_{195} E$ maps to $2x$ in $\pi_{195} B$. There is a map
$m:M\to F$ such that
$$
       m|_{S^{194}}=\pm\partial x,\qquad
       (M\xrightarrow m F\longrightarrow E)=t p .
$$
In fact null the image of $t p$ in $B$ by the standard null
of $2p$ followed by $x$, using the given homotopy to $2x$.
In the cofiber sequence this null, restricted to the bottom
sphere, represents a loop of degree one up to sign. This follows
also by writing the pinch as the collapse of the target of
$2:S^{194}\to S^{194}$ and using the cone coordinate to move
across the two successive maps. The restriction of the homotopy
to $2x$ is constant there. This gives the stated bottom in the
homotopy fibre. In particular $m f$ maps to $\eta t$.

By [the earlier reduction](stable19.md) we may take $t$ to start
at 19 with symbol zero or 4. The connecting changes used there
preserve the absolute class and extend over the whole tail.
Use
$$
             L[20,25]\longrightarrow L[18,25]\longrightarrow L[18,19].
$$
Take $x$ zero or the lift of $S(195,18)[1]$ in its upward closure
through 19. Its double through 19 has symbol 4 by the primary
$Sq^1$ column. The lift exists by minimality.
The bottom $b$ of the resulting Moore map starts with zero or
$S(194,20)[8]$, by the second differential. Moreover
$$
                         b_{24,1}=0 .                         \tag{1}
$$
Here subscripts give filtration and unit mask in the signed
diagram of [the checker](eta18.hpp). There is no path from
$S(195,18)[1]$ to $S(194,24)[1]$. Take the connecting representative
in the same upward closure, which therefore misses this cell.
We may keep that bottom map fixed by the homotopy extension property.

## The extended cone test

In addition to the inputs of [the stable cone test](eta20.md)
allow $S(194,20)[8]$ on the bottom. Write $c$ for the Moore top
in stem 195 and $a$ for the auxiliary input in stem 197 in the
cone on $f$. The only nonzero tests on all outputs through 22,
on $S(196,23)[4]$ and on $S(196,25)[2]$ are
$$
\begin{array}{c|l}
22[1]&b_{20,8}+b_{21,8}+c_{20,8}\\
22[2]&b_{21,4}+c_{20,2}+c_{21,4}+a_{20,1}\\
22[8]&a_{20,8}\\
25[2]&b_{24,1}.
\end{array}
$$
The contributing inputs and reached outputs form separate
antichains and the intervals across are direct or empty.
No allowed input precedes the bit in (1). As in the
[ordinary coextension](wlift.md#computing-the-two-products),
the columns use the second Milnor coefficient in degree three,
the $Sq^2$ coefficient and the scalar, respectively.

Add the pinched connecting class from $S(196,16)[1]$ to the
Moore top if necessary. Its bit 8 at 20 is one by
[the fourth image](eta20.md#removing-the-fourth-image-before-composing).
This clears the first row without changing the absolute product.
Use the auxiliary bits to clear the next two. No stem-196 cell
from grade 22 on precedes either later tested output. Thus the
test at 23 and the last row remain zero during the
[removals at 23 through 25](eta20.md#the-cone-test).
In particular the correction of a possible unit 4 at 24 comes
from an ordinary right product on the Moore top, leaving the
bottom unchanged. The remaining symbol at 25, modulo second
images and subject to the lift through 33, can only be 2.
It is excluded by (1), proving the claim.

## Applying the test at 29

Suppose that $x$ on the three-sphere tower through 28 starts
at 19 or later with obstruction $Y_{29}[4]$. Its stabilized
Hopf image $t=\sigma Hx$ is defined through 25 with start at
least 18. For the comparison first retain $x$ through 27 as
the image of a lift through 28, then apply $H$ with shift $-1$.
By [stabilization of the finite operation](adjhopf.md),
$\eta t$ agrees through 25 with the stabilized $R$ image.
Its stable connecting class on $[26,34]$ is
$S(195,34)[3]$ by the relative obstruction computation there.
Thus the class through 25 extends through 33 but fails through
34, contrary to the test just proved.

## Replay

Run the signed check in the same primary basis, window and
widths as [the lift of mask 4](moore.md).

    python3 -B math/75-h/eta18.py
