# Two independent fifth differentials into filtration 25

Write $Z_s=U(201,s)$ and $X_s=U(200,s)$. Use the project's resolution, finite tower and signed comparison hypotheses. We prove
$$
            \operatorname{rank}(d_5:E_5(Z_{20})\longrightarrow E_5(X_{25}))=2.
$$
In particular $i_{25}\ge 2$. This includes the [previous payment at 25](../29-prime2-filtration25/README.md).

## Testing an entire space of symbols

A mask on an input specifies a vector and a mask on an output specifies a mod-two dot product. Consider the three-dimensional space
$$
 L=\{ Z_{20}[x] : x=2a+5b+24c,\quad a,b,c\in\mathbb F_2\}.
$$
The three masks have disjoint supports. Their second columns vanish on every summand. The [checker](verify.py) verifies that each of the three vectors has zero third column, including the cancellation on each sum of two summands. There is no second boundary ambiguity at $X_{23}$ since the second columns of $Z_{21}$ vanish.

Use the [compressed pair operations](../27-prime2-fifth/README.md) across three, four and five grades. Denote them by $D_3,D_4,D_5$ respectively, so $D_5$ is the operation called $T$ there. We use their scalar entries in the chosen coordinates. A subscript on the input specifies its original grade. Write
$$
             q_j=[j]D_4 Z_{21}[1]\quad(j=1,4).
$$

Suppose a class with leading symbol $Z_{20}[x]$ lifts through grade 25. Write $u$ for its coordinate on $Z_{21}[1]$ in the relative diagram described below. At $X_{24}$ the signed evaluations give

| test | $D_4 Z_{20}[2]$ | $D_4 Z_{20}[5]$ | $D_4 Z_{20}[24]$ | $D_3 Z_{21}[1]$ |
|---|---|---|---|---|
| $4$ | $1$ | $0$ | $0$ | $1$ |

Consequently $a+u=0$. At $X_{25}$ we use five identities, with mask $7=2+5$.

| test | $D_5 Z_{20}[24]$ | $D_5 Z_{20}[5]$ | $D_5 Z_{20}[7]$ |
|---|---|---|---|
| $1$ | $0$ | $1$ | $q_1$ |
| $4$ | $1$ | unused | $q_4$ |

The test of mask 1 gives $q_1(a+u)+a+b=0$, hence $a=b$. Now the input is $7a+24c$. The test of mask 4 gives $q_4(a+u)+c=0$, so $c=0$. Thus a lift through 25 must have mask 0 or 7.

Finally the [incoming calculation at 24](../25-prime2-filtration24/README.md) gives $[33]d_4 Z_{20}[2]=1$, and the [first calculation at 25](../29-prime2-filtration25/README.md) gives $[33]d_4 Z_{20}[5]=0$. This functional kills the earlier boundaries. Mask 7 therefore fails to lift through 24. **Only zero in $L$ lifts through 25.**

Two dimensions of $X_{24}$ remain on page four and one supports a [fourth differential](../prime2-dec20/transfer29.md). Since $d_4^2=0$, the entire incoming fourth image there has dimension at most one. At least two independent directions of $L$ therefore pass the fourth differential. On their space the fifth differential is injective by the preceding obstruction. This argument also rules out any loss of independence from earlier incoming boundaries at the source, since such boundaries have representatives lifting along the whole tail. At $X_{25}$ the three original directions have already lost one to an outgoing third differential, giving the matching upper bound of two.

## Why the sphere tests use the same $u$

Use the common diagram of ideals and the sphere evaluation of the [six-grade calculation](../27-prime2-fifth/README.md). In the [finite stable replacement](../23-prime2-compression/compression.md) one can take $15\le s\le35$ and $D_s=235-(s-15)$, starting with $T^{36}=0$. The same cover and truncation bounds work. The checked cells have grades 17 through 33 and stems 182 through 212, in the interior for the primary basis change and cancellation. Use the order there as refined in the six-grade calculation. A direct comparison is one with no intervening cell. We retain the comparison across two grades if there is a two-primary path or the normalized secondary entry has possible support. We retain every comparison across three grades with stem drop at most one, and all comparisons across larger gaps.

Take the support of $x$ and $Z_{21}[1]$. Include $Z_{21}[2]$ also if it is incomparable with the support. The resulting cells form an antichain since no primary arrow from the support reaches $Z_{21}[1]$. In the relative tower starting at grade 20, null the projection outside their upward closure through grade 21. In the initial grade the removed coordinates are zero, and at grade 21 every stem-201 cell is retained or above the support. All other factors have zero $\pi_{201}$. Projection to the antichain now gives $u$. Enlarge the antichain by every cell of $Z_{22}$ incomparable with the chosen cells, extending the null outside its upward closure through grade 22 by the same argument. The coordinate $u$ is unchanged under this extension.

For each test project to the downward closure of its output and restrict this relative choice. No further removed layer in that downward closure has nonzero $\pi_{201}$. Indeed there is no primary arrow lowering the stem, and the two-grade entries from $Z_{23}$ to the two selected outputs in $X_{25}$ vanish. Thus the null can be extended to the rest of the complement of the upward closure, through the grade before the test. This gives a lift on the required interval with the same coordinates on all selected inputs below the output.

The checker verifies that the individual input-to-output intervals have no chain of length three. Their middle cells form an antichain. All the intervals from $Z_{21}$ or $Z_{22}$ to the tested outputs are direct when comparable, so the corresponding entries are independent of placement. The scalar entries from $Z_{21}[2]$ and every cell of $Z_{22}$ to these outputs vanish. This deals with their possible coordinates in the enlarged antichain.

For a middle cell to have operations of nonnegative degree on both sides it must have stem 200 or 201. The interval checks leave only $Z_{21}[2]$ and cells of $Z_{22}$ as possibilities. Their scalar last entries vanish as just verified. Hence the choice of middle null contributes zero. The section and carry terms also vanish, since each possible middle product has an individually zero factor. The sphere obstruction is exactly the sum of the scalar pair entries on the selected coordinates, as used in the tables.

## Signed equations and coordinates

Use the secondary normalizations of the [filtration-24 calculation](../25-prime2-filtration24/README.md). The verifier checks independence of the prescribed coordinates of $\delta K+K\delta$, first for the ordinary secondary entries and then with $K$ restricted to nonzero adjacent arrows for the shifted differences. It keeps three independent copies of the homogeneous system.

We choose two further zero coordinates on $D_3$. In this paragraph use zero-based cell indices. Put
$$
 x=(205,23,2),\quad w=(200,23,0),\quad
 r=(205,24,4),\quad t=(205,24,0),\quad y=(205,26,3).
$$
Neither $r\to y$ nor $t\to y$ has a two-primary path. On each such direct two-grade entry the comparison to its binary representative can be changed by a loop of degree zero. For an omitted zero entry this means changing its chosen null before completing the diagram of ideals. Use the same choice on zero entries in all placements. This leaves the secondary operations unchanged. In a three-grade interval the loop on the last direct entry pastes against the primary first arrow, changing the pair operation by the loop times that arrow.

The primary from $x$ to $r$ is $Sq^1$ and the primary from $x$ to $t$ vanishes. For $w$ the coefficient of Milnor basis index 2 in degree 6 is one on the arrow to $t$ and zero on the arrow to $r$. The two changes therefore act independently. We set to zero the degree-one coefficient on $D_3(x,y)$ and the coefficient of index 2 on $D_3(w,y)$. The verifier checks these primary entries and the path conditions. No normalization of $D_4$ or $D_5$ is needed.

For each signed row the checker rules out a chain of length four before using the four-level pasting identity. Through a cell $k$ grades after the input, the second factor starts $k-1$ levels early when the first factor is direct. If the second factor is direct the shift does not affect it. The section is applied after summing the lifted products for each fixed last arrow, retaining the binary carries. Differences of two placements have equal section terms, since all three-step chains are direct. The third-page chart rows retain the coefficients of earlier boundaries, also for the differences of placements.

## Replay

Run **python3 -B verify.py ARCHIVE** in this directory with the extracted [archive/pre-simplify](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify) tag as the argument. The verifier uses the [extended primary columns](../33-secondary/primary214.py), archived Milnor arithmetic, and the ordinary second and third charts.

The [certificate](rows.json.gz) supplies row selections. The five lists under `six` use 8, 11, 3, 28 and 17 six-grade rows respectively, in the order of the second table read across the rows. An entry $(n,s,d,i,j,k)$ selects Milnor index $k$ of the identity from $(n,s,i)$ to $(n+d-2,s+6,j)$. The analogous shorter rows have their own grade gaps. After adding the selected sums, the verifier substitutes in individual factors, adding sums of signed equations first to the four-grade entries and then to the three-grade entries. Each change adds an identity which vanishes on actual choices.

One further multiple is used for the fourth test. Its factor is the degree-three Milnor coefficient of index 0 on the pair from $(197,21,0)$ to $(199,24,1)$. The other factor is a sum of seven four-grade and spherical rows. All identities then cancel as Boolean polynomials. The checker also verifies each lower scalar entry used by the sphere tests and all three third-cycle assertions.
