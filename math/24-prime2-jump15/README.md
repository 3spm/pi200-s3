# A required jump or loss at filtration 13

Under the project hypotheses, the third differential of mask 1 at
$U(185,12)$ is mask 8 at $U(184,15)$. Its coefficient $p_{1155}$ is one.
Consequently
$$
m_{13,15}+z_{13}\ge 1.
$$

## Computing the coefficient

Use the two placements and equations (1) and (2) of the
[compression argument](../23-prime2-compression/compression.md).
The [certificate](p1155.json.gz) has three arrays in that argument's row
format. Its first array selects 53 four-grade equations of operation
degrees 2 through 8 and 31 scalar chart equations. Each four-grade
interval satisfies the required absence of a four-arrow primary path.
Adding the 84 rows cancels the compressed track entries, the second
boundary variables and all third-chart parameters except $p_{1155}$.

After removing $1+p_{1155}$, the remainder has 1,431 monomials in the
two placements of the secondary tracks. The next arrays select 10,168
equations on $V$ and 76 on $L=V'+V$. They include 1,914 ordinary scalar
chart entries in the first system. The [checker](p1155.py) substitutes
the two linear systems into the remainder over the Boolean polynomial
ring. The resulting polynomial is zero, with every undetermined
coefficient left free. There are no earlier boundaries in the indicated
third-chart target.

## Passing to the group

By the [filtration-15 rank test](../prime2-dec20/jump15.md), take the
five-dimensional space of masks in $X_{13}=U(200,13)$ with bit 1 zero.
The subspace $S$ of actual leading symbols there has codimension $z_{13}$.
The linear form
$$
\ell(u)=p_{1158}[2]u+[8]u
$$
takes value one on mask 8 for either value of $p_{1158}$. Its restriction
to $S$ has rank $c_{15}$, hence $1\le c_{15}+z_{13}$. The only possible
jump ending at 15 starts at 13, giving the inequality claimed above.
If the rank vanishes, the outgoing loss at 13 must pay for it.

The earlier generator estimate already counts $m_{12,14}+z_{12}=1$.
These new terms are separate. Adding the new inequality to the
generator estimate $a+b\le 52$ gives $a+b\le 51$.
With $a+2b\le 53$, the excluded pairs on the old edge are precisely
$(52,0)$ and $(51,1)$.

Run the following command in this directory with ARCHIVE pointing to
the extracted [archive/pre-simplify](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify)
tag.

    python3 -B p1155.py ARCHIVE
