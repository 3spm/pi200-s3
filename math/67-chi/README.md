# A grade-21 test with top correction 6

Use the hypotheses of [§60](../60-grade18/) and write $Y,X,Z$ for
the ordinary layers in stems 199, 200, 201. In the notation of that
section put $N=\langle68,8,32\rangle$ in $X_{14}$.

Take a lift over the Moore source $S^{200}\cup_2 e^{201}$ in the
relative interval from 14 through 20. Suppose its bottom extends
through 21 and its initial symbol, in bottom and top order, is
$$
    (X_{14}[u],Z_{14}[v]),\qquad u\in N,\quad v\in\langle2,4\rangle.
$$
Then the top obstruction at 21 has **equal bits 16 and 32**.
This applies in particular with the top $\beta Z_{14}[6]$ used
to read the two [earlier obstructions](../60-grade18/#choosing-a-null-of-the-double).
There is no requirement on how the top was continued from grade 15 on.

## Common coordinates

Here is the calculation in the [signed check](check.hpp). For an
input the brackets indicate a binary vector. For an output they
denote a dot product. Use the following three outputs in one projection.
$$
            X_{21}[48],\qquad X_{19}[8],\qquad Y_{21}[16].
$$
We use three basis changes to keep the relevant intervals direct.

* At 14 replace unit 4 by 68. The other changes there replace
  1 by 67 and 16 by 56. Thus the first bottom symbol uses only
  units 4, 8 and 32 in the new coordinates.
* At 15 replace unit 1 by 65.
* At 21 replace unit 16 by 48. The new coefficient on unit 32
  reads the old dot product with 48.

The [driver](replay.py) transforms the primary matrices and the two
ordinary charts together, then undoes the changes to check the input.
All references to coordinates below are in this basis.

First, the ordinary projections to $Y_{17}[8]$ and $Y_{18}[64]$
read the coefficients of $X_{15}[64]$ and $X_{15}[128]$, respectively.
Both vanish. The Moore projection to $X_{17}[2]$ reads
the sum of the coefficients of $X_{15}[4]$ and $Z_{15}[1]$.
Thus those coefficients agree. The only possible successors of the
initial inputs at grade 15 in either input stem are $X_{15}[256]$
and $Z_{15}[16]$. Neither is used. This ensures that the three
tests read the same coordinates as the final projection.

In the final projection keep all allowed initial inputs and every
later correction in stems 200 and 201 apart from the two zeros
at 15. The contributing inputs are an antichain, the outputs form
another, and each interval between these sets is direct or empty.
As in the [common projection argument](../42-two-obstructions/#why-the-tests-apply-to-a-lift),
we can therefore sum the three coordinates using a single set of
corrections. A bottom input uses the scalar to $Y$ and the $Sq^1$
entry to $X$. A top input uses the scalar to $X$.

The checker gets zero for this sum on every input separately,
with the two equal coefficients at grade 15 tested as a pair.
The term at 19 vanishes by the given Moore lift and the term on
$Y$ vanishes by its ordinary bottom extension. This proves the
claim. Only the initial layer and the obstruction on the last
layer have to be identified between this calculation and §60.

## Replay

The column checks passed on the saved signed calculation. The driver
below reproduced its input byte for byte and passed a fresh end-to-end
run, including the additional grade-14 top correction.

    python3 -B math/67-chi/replay.py

The primary columns and charts come from the [joint input of §54](../54-grade23/replay.py).
The window has stems 183 through 209 and grades 11 through 25. It
uses 1,607 primary columns, primary degree limit 21 and widths
$19,18,16,14,12,10,8,6,4,2$.

The additional [equations](refine.hpp) use the values of
$p_{2487}$ from [§12](../12-prime2-dec25-p2487.md),
$p_{2099},p_{2315}$ from [§15](../15-prime2-comparison/),
$p_{2337},p_{2249}$ from [§23](../23-prime2-compression/compression.md),
$p_{1130}$ from [§25](../25-prime2-filtration24/),
$p_{1011}+p_{1012},p_{2330}$ from [§31](../31-prime2-degree73/),
$p_{1251}$ from [§38](../38-prime2-counts.md),
$p_{1155}$ from [§24](../24-prime2-jump15/)
and $p_{2409},p_{2499}$ from [§57](../57-moore/).

For clarity, every other additional equation is an identity in
the Boolean coefficient ring. A label abbreviating a sum equals
that sum. A product equals the result of replacing any factor by
its reduction under the equations already established. The size
cutoffs only limit which of these identities are inserted. For
the final column tests the checker also expands abbreviations
directly, each time into a sum of strictly earlier labels.
