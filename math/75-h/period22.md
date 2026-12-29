# The five-sphere source in filtration 22

Use the hypotheses and Lin coordinates of [the stable test](v.md)
and the [finite EHP comparison](../74-theory/finite.md).
Write $C(n,s)$ for the second page of the five-sphere in absolute
degree $n$ and $S(k,s)$ for the stable second page in stem $k$.
For stabilization $\sigma$ one has
$$
  \boxed{\sigma C(201,22)\subseteq
   \langle S(196,22)[2], S(196,22)[8]\rangle
    =d_2 S(197,20).}
$$
This holds on the whole second page. In particular the stable
symbols $1,4$ are absent before imposing any lifting conditions.

The page-two exact sequence reads
$$
 Z_{23}\xrightarrow H C(201,22)\xrightarrow\phi Y_{23}
     \xrightarrow J X_{24},
 \qquad
 C(202,20)\xrightarrow\phi X_{21}\xrightarrow J Z_{22}.
$$
The [primary checks](period22.py) show that $J X_{21}[2]$
is supported on $Z_{22}[4]$. But $\sigma H Z_{22}[4]$ has bit
2 in $S(196,21)$, so $H J=0$ forces $J X_{21}[2]=0$.

Choose $b\in C(202,20)$ with $\phi b=X_{21}[2]$. The
[compatibility of the boundary](v23.md#the-connecting-symbol)
and the [second column](../44-doubling/ordinary28.txt) give
$$
            \phi d_2 b=d_2 X_{21}[2]=Y_{23}[1].
$$
This is the single unit of $Y_{23}$. Hence every element of
$C(201,22)$ differs from a multiple of the five-sphere boundary
$d_2 b$ by $H z$ for some $z\in Z_{23}$. On the six units of
$Z_{23}$ in order, the stable columns of $H$ are
$0,0,2\epsilon,0,2,2$ for some $\epsilon\in\mathbb F_2$.
Both types of summands therefore stabilize to
second boundaries by the [stable second columns](v.md#the-next-three-possible-sources).

In particular a lift of such a symbol may be adjusted by a genuine
five-sphere connecting class to have its leading symbol in
$H Z_{23}$. After stabilization one can remove the entire leading
symbol by a stable connecting class. These two removals take place
in different towers. A later stable symbol left by the second
removal need not arise from a five-sphere class starting later.

Run `python3 -B math/75-h/period22.py` for the primary comparison
checks. They use the original coordinates at $X_{21}$, with
primary degree limit 12.
