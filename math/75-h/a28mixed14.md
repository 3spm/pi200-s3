# The first hidden coefficient at 14

Let $x$ be an ordinary degree-200 class starting at 13 with initial symbol in $\langle 4,16\rangle$, admitting a lift through 16. Its $R$ image through 14 has a representative starting at 14 with bit 32 zero. This holds on $Q(12;13,14;15)$, so connecting ambiguity from layer 12 is allowed.

For the computation use the marked fibre construction of [§75-h](mixed_scalar.md), now with the degree-lowering map $R$ in place of the stable comparison. Use the accelerated fibre
$$
 K_j=\operatorname{fib}\left(\Omega^{d+1} U_j\longrightarrow
       \Omega^{d+1} U_{j-2}\xrightarrow R \Omega^d U_{j-2}\right)
$$
with the loop shifts of [§74-theory](../74-theory/power.md) and degree $n$ read on $\pi_{n-d-1} K_j$. The resulting fibre has two ordinary blocks. A unit $U(n,s)$ of the second block occurs at degree $n$ and layer $s+2$. Its primary matrix is the pure matrix and the off-diagonal second columns are the primary $R$ comparison. Only arrows from the first block to the second are allowed across the blocks.

The second obstruction on either input in the first block is zero in both blocks by §45-no15 and §60-targets15. Read the third obstruction in the second block at layer 16, projected to $Y_{14}[32]$. In the signed calculation the tested cell has **no incidence** from either initial input. It has none from either block of degree 200 at layer 14, or from either block of degree 199 at layer 15. This last check also rules out a carry on the last $Sq^1$. Thus the value is zero including all changes by $R X_{14}$ and $d_2 X_{12}$. The scalar test of [§75-h](mixed_scalar.md#the-scalar-test) gives the assertion for any sum of the two inputs. Connecting changes from 12 lift over the whole tail.

## Replay

    python3 -B math/75-h/a28mixed14.py

This uses §60-targets15 for the comparison on stems through 204, §45-no15 for the two primary blocks and their second columns, and the three known second parameters of §69-incoming. The marked calculation has stems 188 through 204 and grades 11 through 18 with widths 13, 12 and 10.
