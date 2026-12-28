# A second way to compute the rank in stem 58

We use the algebraic tables of [Baer](https://github.com/jfbaer/adams-ehp/tree/765bf2f13b8022a7e3c016ba419d778b9a8901df/data)
and the EHP and composition conventions in
[Propositions 2.1 and 2.2](https://arxiv.org/pdf/2609.23984#page=4).
The corresponding third differential on $S^3$ is left open in the
[released chart](https://github.com/jfbaer/adams-ehp/blob/765bf2f13b8022a7e3c016ba419d778b9a8901df/charts/data/E3_76.csv)
(the `nulldif` column on `3_55_8`).

## Computing the bottom rank

In this part write $[n,w,s]_i$ for Baer's zero-based index $i$ in
sphere dimension $n$, **relative** stem $w$ and filtration $s$.
Omit the index for a singleton. The following groups retain their
full second-page dimensions on page three. The independent small
runs above check all incoming and outgoing second columns. In
particular $d_2[6,50,6]=0$ even though the target has dimension one.

| $n$ | Source $(w,s)$ | Source dimension | Target $(w,s)$ | Target dimension |
|---|---|---|---|---|
| 18 | $(38,4)$ | 1 | $(37,7)$ | 3 |
| 11 | $(45,5)$ | 1 | $(44,8)$ | 1 |
| 6 | $(50,6)$ | 1 | $(49,9)$ | 2 |
| 7 | $(50,6)$ | 1 | $(49,9)$ | 2 |
| 8 | $(50,6)$ | 1 | $(49,9)$ | 3 |
| 5 | $(53,7)$ | 2 | $(52,10)$ | 2 |
| 3 | $(55,8)$ | 1 | $(54,11)$ | 2 |

The same check gives both dimensions at $[6,49,10]_i$ on page three.
The [algebraic replay](compare.py) verifies the following table
lookups against the released data.

**From $S^{18}$ to $S^{11}$.** Put $a=[18,38,4]$ and $t_i=[18,37,7]_i$.
After suspension to the stable range on $S^{40}$ the source is
$[40,38,4]_0$. The three targets map respectively to
$0,[40,37,7]_0,[40,37,7]_1$. Use the
[stable input](https://github.com/jfbaer/adams-ehp/blob/765bf2f13b8022a7e3c016ba419d778b9a8901df/python/stable/stable_sphere_diffs.csv)
at $(38,4)$, whose third matrix has a single one in position $(0,0)$.
There is no second image into the target. This is the stable
differential of [§60](../60-stable29/) (Lin chart arrow $181\to204$),
here in Baer's coordinates. By naturality
$$
                      d_3 a=t_1+\epsilon t_0 .
$$
Left composition with $h_3=[11,7,1]$ sends $a$ to $[11,45,5]$,
kills $t_0$ and sends $t_1$ to $[11,44,8]$. By the
[shifted map of towers](postcomposition.md) these are the values
of a map commuting with $d_3$. Hence
$$
                     d_3[11,45,5]=[11,44,8].
$$

**From $S^6$ to $S^5$.** Put $x=[6,50,6]$ and $u_i=[6,49,9]_i$.
The Hopf map on the Adams pages sends $x$ to $[11,45,5]$ and
$u_0,u_1$ to $[11,44,8],0$. The first coefficient of $d_3 x$ is
therefore one. On the right $x h_0=0$ while
$u_0 h_0=u_1 h_0=[6,49,10]_1\ne0$ on page three. The right factor
$h_0$ is a suspension of the degree-two class. The Leibniz rule
gives
$$
                         d_3 x=u_0+u_1.
$$
Suspend twice and compose on the left with $\nu=[5,3,1]$. This
time the right input is a suspension on page three, with preimage
$[7,50,6]$. The left factor is permanent. The tables give
$$
  \nu\circ E^2 x=[5,53,7]_1,\qquad
  \nu\circ E^2 u_0=0,\qquad \nu\circ E^2 u_1=[5,52,10]_0.
$$
Thus $d_3[5,53,7]_1=[5,52,10]_0$.

**Return to $S^3$.** The Hopf map sends $[3,55,8]$ to $[5,53,7]_1$
and carries $[3,54,11]_i$ to $[5,52,10]_i$ for $i=0,1$. Therefore
$$
               d_3[3,55,8]=[3,54,11]_0.
$$
This is the claimed rank one in absolute stem 58.

## Replay

    python3 -B math/62-lambda/signed.py --window small
    python3 -B math/62-lambda/compare.py ADAMS_EHP

The first command uses the [small-sphere window](README.md#reduction-to-a-rank-on-the-3-sphere).
The second takes a local checkout of
[Adams-EHP at 765bf2f](https://github.com/jfbaer/adams-ehp/tree/765bf2f13b8022a7e3c016ba419d778b9a8901df).
It reads only the algebraic tables and the stable sphere input.
