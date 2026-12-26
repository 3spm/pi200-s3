# One rank loss at filtration 18

A [compression argument](compression.md) determines six coefficients of the third differential under the project hypotheses. The coefficient $p_{2337}=1$ reduces the list from **628 to 611 pairs**.

The key step uses an interval with four successive primary arrows in the Adams tower. If no primary path joins the chosen endpoints, one can group the intervening cells into two layers. A signed secondary relation on the shorter filtration then constrains the original third differential. The proof keeps the two placements of the secondary tracks separate and shows exactly which entries agree. This makes it possible to test many such intervals together.

## Counting the loss

Write $X_s=U(200,s)$, $Y_s=U(199,s)$ and $Z_s=U(201,s)$. Masks are sums of the indicated basis vectors over $\mathbb F_2$.

On the five units of $X_{18}$, the second columns are $0,0,1,0,0$. The second images from $Z_{16}$ into $X_{18}$ and from $X_{19}$ into $Y_{21}$ both vanish. The four remaining masks $1,2,8,16$ thus give a basis on page three. All four places are included in the [grade allowance](../../data/baseline_787/transfer/jumps.py). Their third columns in the project chart are

$$
  0,\qquad 4p_{2336}+16p_{2337},\qquad 0,\qquad 0 .
$$

The sum of 587 rows in the [certificate](sums.json) for $p_{2337}$ forces bit 16 on the second column. Its rank is exactly one for either value of $p_{2336}$. Consequently $z_{18}\ge1$. This uses no assertion about the later differentials on the other three masks. The value $p_{2249}=1$ also supplied by the certificate gives mask 32 out of $X_{23}$, where that direction was already counted via mask 24. We charge it only once.

## Pair bounds

Adding $-z_{18}\le-1$ to the [previous system](../../data/duals_line20.json) gives

$$
 a+b\le52,\qquad a+2b\le53,\qquad a+3b\le70,\qquad 3b-a\le49.
$$

The first two inequalities remove $(53,0)$ and $(54-2b,b)$ for $1\le b\le16$. The [integer checker](../../data/bounds_current.py) verifies the row combinations and the set difference. No additional restriction on $b$ is needed in this step.

## Checking this calculation

In the repository root run the following commands, with ARCHIVE pointing to a directory containing the extracted tag [archive/pre-simplify](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify).

    python3 -B math/23-prime2-compression/compress.py ARCHIVE
    python3 -B data/bounds_current.py

The first program reads the ordinary chart and Milnor algebra from the archive. It checks the selected path conditions, signed equations, Boolean cancellations and the ordinary columns in the rank argument. The second works from the checked rank inequalities using integer arithmetic.
