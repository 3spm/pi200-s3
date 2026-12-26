# An eleven-cell calculation in degree 116

Under the finite-source, signed secondary and comparison hypotheses of [grade 26](../prime2-dec20/grade26.md) and the supplied stable Adams data, we get

$$
\boxed{p_{727}=1},\qquad p_{2226}+p_{2229}=1+p_{1316}.
$$

The second identity uses the [five-cell comparison](../18-prime2-five-cells/). Thus the two ranks controlled by this sum depend on just one remaining coefficient. This result alone leaves the pair count unchanged.

## A wedge version of the relative test

Use base degree $n$ for a complex, so its cell $u$ carries $U(n+u,s)$. Here $D=d_2$, masks are decimal, and $[m]z$ is the parity of the intersection of masks $m,z$. Zero entries in cochains are omitted.

Suppose $Z$ is a subcomplex of $W$ which is a wedge of spheres, and $V=W/Z$. Assume the cofibration splits on graded mod-two cohomology. Let $w$ be a second-page class on $W$ with $D(w|_Z)=0$. Lift $Dw$ to $v$ on $V$ by exactness. With $\delta$ the first connecting map, [the relative test](../prime2-dec20/grade26.md#1-a-general-test-on-three-consecutive-pages) gives

$$
Dv=\delta d_3(w|_Z) \pmod{\delta D Z(n,s+1)}.
$$

The proof works on the direct sum of the sphere complexes because the ordinary first differential is zero on each. If a functional $H$ on $V(n-2,s+4)$ kills the modulus, we can compute $H\delta d_3$ using only $HD$ on $V$ and $Dw$ on a subcomplex. Specifically, if $HD$ reads a functional $F$ that descends on such a subcomplex, restriction gives $H Dv=F(Dw)$. This avoids solving for a particular lift $v$.

## The finite source

Take $Z=S^0\vee S^4\vee S^7$. Construct $W$ by four attachments, using the indicated bottom cells in $Z$ and disjoint new cells. Work stably at 2.

1. Attach 2 to 0 by $\eta$. Attach 6 by a lift of $\nu$ on 2 together with $\eta$ on 4.
2. Attach 8 by $(\nu,2)$ on $(4,7)$. Attach 10 by a lift of $\eta$ on 8.
3. Attach $11_a$ to 7 by $\nu$, then 13 by a lift of $\eta$ on $11_a$.
4. Include a free sphere $11_b$ and attach 12 by $(\sigma,2)$ on $(4,11_b)$.

The lifts exist by $\eta\nu=\nu\eta=2\eta=0$. On each branch the stated attachments give the only power-of-two squares, by restriction to subcomplexes and projection to the upper cells. The attachment to $11_b$ and the attachment to 4 in the fourth branch are read by collapsing the other sphere. The resulting quotient is

$$
V=\Sigma^2 C_\nu\vee\Sigma^8 C_\eta\vee
   \Sigma^{11}C_\eta\vee\Sigma^{11}M,\qquad M=S/2.
$$

At $(n,s)=(116,14)$ take the cochain
$$
w=(0:1,\ 4:16,\ 7:1,\ 11_a:7,\ 11_b:2).
$$
It is a primary cycle. Omitting $11_b$ gives exactly mask 8 on cell 12 in the first differential, canceled by $11_b$. The ordinary signed equations give $D(w|_Z)=0$.

On $V(114,18)$ use
$$
H(z)=[3]z_6+[2]z_{10}+[4]z_{13}+[1]z_{12}.
$$
Pairing this with every primary boundary on $W$ gives zero except on the column of weight 2 on cell 0 at $(115,17)$. Hence $H$ descends on $V$, and $H\delta$ reads exactly the weight-2 coordinate on $U(115,17)$. Also $D U(116,15)=0$, so the ambiguity in the relative test vanishes after evaluation.

The signed equations on the four summands give the following complete dual evaluations for $v\in V(115,16)$.

| Cells | Reading on $Dv$ | Value |
|---|---|---|
| $2,6$ | $[3](Dv)_6$ | $[1]v_6$ |
| $8,10$ | $[2](Dv)_{10}$ | $[1]v_8$ |
| $11_a,13$ | $[4](Dv)_{13}$ | $0$ |
| $11_b,12$ | $[1](Dv)_{12}$ | $0$ |

In particular $F(z)=[1]z_6+[1]z_8$ suffices. It kills primary boundaries on the subcomplex with cells $0,2,4,6,7,8$. There the signed equations give $F(Dw)=1$. We conclude

$$
[2]d_3 U(116,14)[1]=1.
$$

## Transport by the Moore class

Use $M$ with bottom cell in degree 116 here. In filtration 14 both $x=(0:1)$ and $z=(1:1)$ are primary cycles. The Moore signed equations give
$$
Dz=(1:3),\qquad Dx\in\langle(1:3)\rangle .
$$
Thus some $x'=x+\lambda z$ is a second cycle restricting to the required class. Restriction of $d_3x'$ to the bottom sphere gives the result above.

Use the right stable class $P=i_M h_6$ of stem 63 and filtration 1, where $i_M$ includes the bottom cell. Its primary class is nonzero by the exact sequence in Ext, since the preceding sphere term in filtration zero at positive stem vanishes. In the [Lin–Wang–Xu data](https://zenodo.org/records/14875701) for $M$, the group at $(62,3)$ vanishes and the only generator at $(62,4)$ has nonzero $d_2$. Thus the targets of both $d_2P$ and $d_3P$ are zero on their respective pages. No later survival is needed.

Apply [the finite-range pairing](../prime2-dec20/pairing.md) with the Moore source in the intermediate position as in [grade 26](../prime2-dec20/grade26.md). For this range one can use the cover starting at 100 and upper truncation $195-i$ through $i=4$. The Freudenthal comparison through 197 suffices and the operation degree 64 is below the instability cutoff. On the second page associativity of the Yoneda product gives restriction to the bottom followed by right $h_6$. The latter reads the coefficient of the indecomposable $Sq^{64}$ in the ordinary resolution. Its columns are

$$
\begin{array}{c|c|c}
\text{input}&\text{output}&h_6\\\hline
U(116,14)&U(179,15)&(2,2)\\
U(115,17)&U(178,18)&(0,16,0).
\end{array}
$$

Hence $x'P=2$ and $d_3(x'P)=(d_3x')P=16$ modulo second boundaries. The unreduced chart gives $16p_{727}$ with boundary space $\langle4\rangle$, proving the claim.

## Finite checks

[rows.py](rows.py) checks the 37 scalar identities from the 810 saved triangular equations. [secondary.py](secondary.py) builds the primary presentations from the ordinary input, computes the connecting functional and writes the signed subsets to a separate output directory. [transfer.py](transfer.py) reads the stable Moore targets, the two degree-64 blocks and the final affine column. Use an unpacked copy of [the archive](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify).

~~~sh
python3 -B rows.py
python3 -B secondary.py ARCHIVE OUTPUT_DIRECTORY
python3 -B transfer.py ARCHIVE
~~~
