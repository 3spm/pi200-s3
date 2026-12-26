# Third-page squares at (183,13)

These calculations address the [earlier proposed relation](../09-prime2-dec24-d3sq-and-f34.md) $p_{1011}=p_{1012}$. The location of a parameter in an affine chart need not be where a relation on that parameter is derived. The following local calculation shows what the square at this location actually imposes.

Use the raw ordinary `d3_joint_solution.json` under `bockstein_20261214/inputs/work/sub60/operations` in the archive. Masks denote sums of ambient basis vectors. At $(183,13)$ the three source cycles are $1,2,4$, with zero incoming second boundaries. The target at $(182,16)$ has second boundaries $\langle63,16\rangle$, and the ordered tests are $3,5,9,33,64$. For the $j$-th basis vector with $0\le j<3$, put
$$
 t=1011+3j,\qquad a=p_t+p_{t+1},\qquad b=p_t+p_{t+2}.
$$
The five chart entries are $a,a,a,b,0$. Since the tests of 1 are $1,1,1,1,0$ and those of 32 are $0,0,0,1,0$, the resulting vector is
$$
 a\cdot1+(a+b)\cdot32\quad\bmod\langle63,16\rangle.
$$
The next source-cycle list is $1,2,12,16,32,64$. There are no second boundaries at $(181,19)$. Only the weight-16 coordinates of the next columns on 1 and 32 occur. Hence the full square equals
$$
 \big(a p_{973}+(a+b)(p_{973}+p_{975}+p_{976})\big)\cdot16.
$$
In the ordinary chart after the project's linear relations all three coefficients $p_{973},p_{975},p_{976}$ vanish. Thus each of these squares is identically zero. The only incoming third column from $(184,10)$ is supported on 2 and 4, and both next columns are zero after the same linear relations.

For a distinct consistency check, take the five models in `bounds_20261220/proofs/chartcalc.py` and every pair of consecutive third columns available in its allocation. Require exact middle second boundaries. For an affine image, impose every source linear combination whose coefficients separately lie in the common middle second cycles. This is the kernel of the projections on the annihilator of those cycles, stacked over the parameter labels. Evaluate the next map on each such image and test by all functionals annihilating the final upper second-boundary space. These are necessary quadratic equations. In this allocation 1,884 nonempty tested equations, counting repetitions, admit a simultaneous solution with $p_{1011}+p_{1012}=p_{2330}=1$. This establishes consistency with this family of square equations only. It does not assert that every choice of the other parameters realized by the witness satisfies other comparison or differential conditions.

Run `python3 -B square.py ARCHIVE` for the local calculation, or `python3 -B mixed_square.py ARCHIVE` for the consistency witness. The latter uses the chart's own variable allocation with zero as the constant label. Neither script relies on a saved square closure.
