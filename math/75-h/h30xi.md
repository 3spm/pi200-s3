## The involutive source has zero second test

Use the hypotheses and notation of [the two tests](xi.md) and
[the Moore comparison](w.md). If $S_{30}=0$ then the involution
$u$ through 29 there can be taken to satisfy
$$
              D(u)=1,\qquad \xi(u)=0
$$
where $D=[1]\partial_{30}$ is the first test. Consequently
$$
          S_{30}=0\quad\Longrightarrow\quad
                      A_{32}=\operatorname{rank}\xi .
$$
In particular if $\xi\ne0$ and $A_{32}=0$ then $S_{30}=1$.

### A relative group of exponent two

In [the image notation of §66](../66-hidden19/#retaining-three-layers),
$$
                      2Q_{200}(27;30,34;35)=0 .
$$
Indeed take a lift through 35 on the interval starting at 30.
The scalar test at $Y_{32}[4]$ forces bit 8 at $X_{30}$ to
vanish. The connecting representatives on $Z_{27}[4,8]$ and
$Z_{28}[8]$ start at $X_{30}$ on $32,16,64$ respectively.
Remove these three bits. This preserves the image on $[27,34]$.

Keep units $1,2,4$ at $X_{30}$ and allow all later units. The
three units at $X_{31}$ have no predecessor among the allowed
inputs. Tests at $Y_{33}[8],Y_{34}[32]$ give the sum of all
three bits and the first bit at $X_{31}$ respectively. Thus
only the mask 6 can occur. Remove it by the connecting class
on $Z_{29}[1]$. These simultaneous readings use additive input
coordinates in the projection, so the last removal leaves
the three units at 30 unchanged.

Now compute the double using zero auxiliary input. Through 33
it is zero. At 34 the only possible coordinates, read together
with one vanishing scalar obstruction of the given lift, are
$$
\begin{array}{c|c}
 \text{test} & \text{input functional at } X_{32} \\ \hline
 Y_{34}[4] & [16] \\
 X_{34}[1] & [1] \\
 X_{34}[4] & [128] \\
 X_{34}[8] & [16]+[128].
\end{array}
$$
This leaves only $1,12$ at $X_{34}$, the second images from
$Z_{32}[1,16]$. The [signed check](h30xi.hpp) verifies all the
rows, with contributing inputs and reached outputs separate
antichains in each projection and no intervening cells. The last
three rows use $Sq^1$ on the prescribed bottom, as in
[the double through 29](h30invol.md).

### Passing the obstruction through coevaluation

Use the Moore characterization as in
[the first test](w.md#applying-the-operation-to-an-obstruction).
Choose $m$ on $P_{200}$ through 29 with upper obstruction $X_{30}[3]$
whose bottom extends through 35. In the incoming case take the
bottom to be zero. Put $u=Lm$ on image groups through 28 and take
any lift through 29. Then $2u=0$ and $D(u)=1$ as proved there.

Take the connecting class in $Q(27;30,34;35)$, using the appropriate
source. This is a natural operation on the image through 28 of lifts
through 29. Indeed a change at 29 changes the connecting class
by a connecting representative from that layer, zero after adjoining
27 through 29. The connecting lift exists over the whole tail.
Thus the operation transfers by naturality and the comparison
isomorphisms of §66. The bottom extension through 35 makes the
connecting class of $m$ on $[30,35]$ a pure pinch by exactness.
Write $v$ for the corresponding degree-200 class. By $Lp^*=R$
the connecting class of $u$ in the relative image group is $Rv$.

On this group $eR=2$. Use the [finite identity on fibres](../74-rank/correction.md)
on the accelerated interval and pass through the comparison as in
[the relative product calculation](half21.md#reading-a-double-through-23).
Here the ordinary unshifted image suffices, since all maps respect
the two cutoffs. Thus $e\partial u=2v=0$ already on $[27,34]$,
hence on $[24,34]$. By [the intrinsic second test](xi.md) this is
exactly $\xi(u)=0$. The rank conclusion now follows by subtracting
$u$ to clear the first test.
