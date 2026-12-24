# The exact rank test at filtration 15

Use the tower and finite-source assumptions of the [plane calculation](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/batch_20261215/transfer/plane16.md). Write $X=\pi_{200}(S^3)_{(2)}$, $X_s=U(200,s)$, $Y_s=U(199,s)$ and $Z_s=U(201,s)$. The notation $[d]u$ denotes the binary dot product of a chart vector with mask $d$. Let $M(n,s)$ be the **source** Moore chart in filtration $s$, with top cell in degree $n$. Low bits are on the top cell. Put $c_t=\dim\mathrm{gr}^t(2X)$, with the filtration induced from $X$.

Take $S$ to be the subspace of actual leading symbols at $X_{13}$ with bit 1 zero, including the zero symbol. Write $p_{1155},p_{1158}$ for bit 8 in the third images of the two units 1 and 2, respectively, at $U(185,12)$. Then

$$
c_{15}=\mathrm{rank}\left(\ell\big|_S\right),
 \qquad \ell(u)=p_{1158}[2]u+p_{1155}[8]u .
$$

Consequently $c_{15}\le\mathrm{rank}(p_{1158},p_{1155})\le c_{15}+z_{13}$, where $z_{13}$ counts extra outgoing losses in grade 13. In particular a nonzero coefficient alone does not prove that the jump occurs.

## Proof

A double vanishing through 14 can be represented by a half starting at 13. Subtract the actual involution with symbol 3 in grade 12 if necessary. The other direction there has nonzero double 68 in grade 14 whenever it occurs. In grade 13 the actual involution with symbol 1 removes the first bit. These are the same normalizations as in [no16](no16.md). There are no incoming boundaries in grade 13, so $S$ has codimension $z_{13}$ in the five-dimensional coordinate hyperplane.

For such a half $x$, work on the tail starting at 13. Its double vanishes through 14 since $h_0 X_{13}=0$. At 15 the only possibility is 256, by the original second Moore test at the cutoff, equivalently the one-dimensional grade-15 line in the [plane argument](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/source/batch_20261215/transfer/plane16.md). To see the line directly, the pinch of the double is an incoming Moore boundary on this cutoff. The second differential out of $M(201,13)$ is zero. Thus the symbol is in the kernel of the primary pinch, the image of $h_0 X_{14}=\langle256\rangle$. There are no ordinary incoming boundaries here, including from grade 12 by [protect](protect.md) and [lift201](lift201.md).

Write $d\in\mathbb F_2$ for this coefficient of 256. Add $d$ times a two-layer lift of $X_{14}[1]$ through 15 to the restriction of $x$. Its primary double is 256 and its second obstruction is $Y_{16}[256]$. The adjusted class therefore has zero double through 15 and extends over the Moore source through that stage. By restriction, the bottom of its obstruction at 16 is precisely $d\cdot256$, since the original half itself extends. There is no ambiguity from later choices of null, since the entire second image from $M(201,14)$ is top 4. This argument takes place before passing to the absolute tower.

The bottom test is bit 4096 in $M(200,16)$. In the original third equations, on an input with bottom $u$ and arbitrary top, the test reads

$$
p_{1158}[2]u+p_{1155}[8]u+
 (p_{2075}+p_{2178})([2]u+[32]u).
$$

The last summand vanishes by the [degree-198 comparison](projective/p2178.md). Hence $d=\ell(u)$, including for halves with zero initial symbol. Taking images proves the rank formula.

The [checker](https://github.com/3spm/pi200-s3/blob/archive/pre-simplify/bounds_20261220/proofs/jump15.py) eliminates the tested rows backwards and also reconstructs the forward matrix. It checks all 2,048 permitted Moore inputs with both coefficients symbolic.
