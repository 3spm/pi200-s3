# Two more ranks from a common five-cell source

Use the chart, finite-source and comparison hypotheses of [grade 26](../prime2-dec20/grade26.md). We prove
$$
p_{1316}=0,\qquad p_{2226}+p_{2229}=1.
$$
In particular $z_{17}\ge1$ and $i_{20}\ge1$. The resulting bounds remove 38 of the 670 remaining pairs. All masks below are decimal. The notation $[m]z$ means the parity of the common bits of $m$ and $z$. Put $D=d_2$.

## A vanishing test with a general subcomplex

Suppose $Z\to W\to V$ is a cofibration split on graded mod-two cohomology, with primary connecting map $\delta$. If $x\in Z(n,s)$ is a second cycle and $\delta x=0$, then
$$
             \delta d_3 x\in\operatorname{im} D_V.
$$
To see this directly, use the filtered connecting map on a representative through layer $s+2$. It is zero on single layers. On two layers it acts by the primary connecting map, modulo primary boundaries. The resulting class on $V$ starts at $s+1$. Since $\delta x=0$, remove the first symbol using a primary boundary from layer $s$ and lift off $s+1$. The remaining symbol at $s+2$ has first differential zero, because the obstruction to continuing is the connecting image of the obstruction of $x$ on layers $s+3,s+4$. That image starts at $s+4$ with symbol $\delta d_3x$ modulo first boundaries. Hence the second differential of the remaining symbol gives the claimed image. This is the interval argument of [the relative test](../prime2-dec20/grade26.md#1-a-general-test-on-three-consecutive-pages). No vanishing of the first differential on all of $Z$ is needed. In particular if $H D_V=0$, then $H\delta d_3x=0$ for every choice of representative, since $D\delta=\delta D$.

## Finding a second cycle

Use the complexes of [the attaching-map construction](geometry.md). Index a complex by base degree $n$, so the cell in degree $u$ contributes $U(n+u,s)$. Write cochains by cell and mask. Take
$$
 T=(0,2,6),\qquad K=(0,2,3,6,7),\qquad Z=K\vee\Sigma^{10}M .
$$
Use the following classes at $(n,s)=(177,16)$.
$$
 x_T=(0:1),\qquad x_K=(0:1,\ 7:2),\qquad
 x_Z=(0:1,\ 7:2,\ 10:4).
$$
These are primary cycles. The triangle calculation gives $Dx_T=0$. The five-cell calculation puts $Dx_K$ in the span of the two primary classes
$$
\begin{aligned}
 &(0:16,\ 2:6,\ 6:177,\ 7:1),\\
 &(0:16,\ 2:2,\ 6:145,\ 7:2).
\end{aligned}
$$
They restrict to independent classes on $T$, with projected masks 3761 and 2705. Since $x_K$ restricts to $x_T$, this proves $Dx_K=0$. The Moore component of $x_Z$ is the pure bottom $4$ of $M(188,16)$, which also has zero second differential.

The attaching-map construction gives a second cycle $x'$ on $Z'$ restricting to $x_Z$. Its primary connecting image for $Z'\to W'\to V\vee\Sigma^{14}M$ is zero. In detail, extend the displayed cochain on the original cells by zero. Its primary differential vanishes on both branches. The three extra cells $D,F,N$ in degrees $3,4,6$ can only receive contributions from 0. At 3 and 6 all corresponding operation columns on mask 1 vanish. At 4 the only contribution would read $Sq^4$ on 0, which is zero by construction. The auxiliary cone used in the construction has zero primary connecting contribution in either direction across these blocks. Thus the claim holds for the chosen lift, including any extra components on this cone.

## Reading the third image on the 6-cell

On the quotient in bidegree $(175,20)$ use
$$
                H(z)=[2]z_{13}+[6]z_{14}+[60]z_{15}.
$$
The seven-cell calculation gives $[2](Dv)_{13}=0$ on all 20 basis classes of $V(176,18)$. On the other summand the Moore columns at top degree 191 in filtration 18 are killed by the combined mask $(6\cdot 2^7)+60$. This functional descends since $h_0 U(190,19)=0$. Hence the vanishing test yields $H\delta d_3 x'=0$.

Here is the primary calculation identifying this reading. Evaluate $H$ on the first differential from $(176,19)$ and add the weight-16 reading of the boundary on cell 11. The extra reading is zero on every primary cycle of the subcomplex. The only nonzero raw entries of the sum are
$$
                   (6:32),\qquad(0:8),\qquad(0:32).
$$
No path to cells 11, 13, 14 or 15 passes through $D,F,N$. The auxiliary terms vanish by [the factorization through restriction](geometry.md#handling-the-last-obstruction-without-assuming-a-permanent-lift). A basis on $K$ in this bidegree consists of the four singleton masks $1,2,4,8$ on 7 and the four masks $1,4,16,32$ on 6. In this basis the reading is exactly the last coordinate. It vanishes on the entire Moore summand. Thus $d_3 x_K$ has a representative with zero weight-32 coordinate on 6.

## Transport and the two ranks

The map from $S^{13}$ to $T$ over $\sigma$ on 6 induces a one-step map of towers. Its cone has the three consecutive squares of gaps 2, 4 and 8. On $x_T$ the composite primary operation is the Milnor mask 256 in degree 14. Its value is 2 in $U(190,17)$. On the indicated representatives of the third image the only possible contribution comes from cell 6. The primary columns of $\sigma$ on $U(182,19)$ are
$$
                       (2,0,0,0,0,4).
$$
Restriction to $T$ and naturality show that $d_3 U(190,17)[2]$ misses weight 4. There is no second boundary there. The chart gives precisely $4p_{1316}$, proving $p_{1316}=0$.

By [the mixed tests](../14-prime2-mixed-tests/), [the five-cell comparison](../18-prime2-five-cells/) and [degree 116](../19-prime2-degree116/),
$$
p_{2225}=p_{2332}=0,\qquad p_{2226}+p_{2229}=p_{1316}+p_{727}=1.
$$
The two second cycles $X_{17}[16]$ and $Z_{17}[2]$ therefore have respective third images $4$ modulo $\langle1\rangle$ in $Y_{20}$ and $8$ without second ambiguity in $X_{20}$. Neither rank has been charged. In particular they impose two distinct losses $z_{17}\ge1$ and $i_{20}\ge1$ in the [grade model](../../data/bounds_current.py). The [intermediate certificates](../../data/duals_degree177.json) give
$$
 a+b\le53,\qquad a+2b\le54,\qquad a+3b\le71,\qquad 3b-a\le49.
$$
This leaves 632 pairs. [Using the actual incoming line](../21-prime2-line20.md) removes four more.

## Finite calculations

[rows.py](rows.py) checks 47 identities from 1,819 triangular equations. [secondary.py](secondary.py) constructs the primary presentations, checks the connecting functional and generates the three signed subsets in a separate directory. [wide.py](wide.py) supplies the necessary margin of ordinary columns. [columns.py](columns.py) checks the other entries, including those for the next argument. For the last two commands use the unpacked [archive](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify) and a C++17 compiler.

~~~sh
python3 -B rows.py
python3 -B secondary.py ARCHIVE OUTPUT_DIRECTORY
python3 -B columns.py ARCHIVE
~~~
