# The stable pinch of the last endpoint

Use $S(n,s)$ for the stable sphere in stem $n$ and filtration $s$
in the Lin basis. We use the signed comparison hypotheses of
[the stable fourth calculation](../41-incoming37/stable.md) and
the comparison with a stable Moore spectrum followed by pinch in
[§52](../52-high/#a-stable-pinch-excludes-the-sixth-differential).

The image of $X_{34}[6]$ at $S(195,33)$ is $4$ modulo $16$,
and this image **dies on page five**. More precisely,
$$
 \boxed{d_5 S(196,28)[16]=S(195,33)[4]\pmod{\langle8,16\rangle}.}
$$
Thus the stable pinch does not obstruct either an incoming image
or a nonzero double at 34 merely by the nonvanishing of its primary
column. The computation leaves $c_{34}$ open.

## The target through page four

At the target the second image consists of the units $8,16$,
obtained on the first two units at $S(196,31)$. In the relative
tower starting at 29, the only input of stem 196 with a nonzero
entry on either of the target tests $2,4$ is $S(196,29)[1]$.
It gives one on both. All intervals from stem 196 on these two
outputs are direct or empty. The sum of the tests therefore
annihilates every connecting image from 29 or later, independently
of any choice of corrections. For the common projection keep the
downward closures of the two output cells. The only contributing
inputs are incomparable, and no intermediate null can affect
either test. This is the [joint test rule](../42-two-obstructions/#why-the-tests-apply-to-a-lift).

In particular the fourth differential on $S(196,29)[1]$ is
nonzero. This unit has zero second and third columns, and
no change of representative after 29 affects bits 2 or 4.
Bit 1 is immaterial here. The sum of the two tests takes value
one on the proposed fifth target.

## A simultaneous lift to the last cut

Use the following three inputs. Entries through layer 32 give
the entire obstruction in degree 195. The last column is
restricted to the three bits indicated.

| Input | Through 30 | At 31 | At 32 | At 33 on bits 1,2,4 |
|---|---:|---:|---:|---:|
| $S(196,28)[16]$ | 0 | 6 | 0 | 4 |
| $S(196,29)[4]$ | 0 | 2 | 0 | 0 |
| $S(196,29)[8]$ | 0 | 4 | 0 | 0 |

The three units are incomparable and every interval from them
to the displayed outputs is direct or empty. In their upward
closure the inputs can therefore be prescribed together. Through
32 the only possible obstructions are in stem 195, where all
the displayed sums vanish. On the last layer no other cell of
stem 196 in the closure can affect the three tested bits. This
gives a lift through 32 with the stated final column, by the
[same argument as in the third-column calculation](../60-targets15/#reading-the-signed-rows).
The other two bits are removable by the second images.
The joint test above ensures nonvanishing on page five.

## Replay

Run `python3 -B math/74-theory/stable34.py` with assertions enabled.
The [checker](stable34.hpp) runs from the stable primary resolution
on stems 151 through 198 and filtrations 20 through 37 with primary
limit 21 and widths 16, 15, 13, 11, 9, 7, 5. No chart values
enter the differential. The comparison uses the same coefficients
and generator numbering as the pinch verification in §52.
