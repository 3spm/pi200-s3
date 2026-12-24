# Two geometric obstructions for four-cell order-four detectors

The primary calculation gives an apex mask 2 from pure bottom mask 6
on source degrees $(153,154,185,186)$ or $(153,154,185,193)$
with apex 201. The necessary squares for the tests below are
$Sq^1:153\to154$, $Sq^{32}:153\to185$, and $Sq^{16}:185\to201$.
There is no stable realization on either of these exact cell shapes
with those squares. This does not rule out other cell shapes or
an order-four element in the group. The count remains 754.

Work in reduced mod-two cohomology and 2-locally in stable homotopy.
Write $P_n(m)=C(m:S^n\to S^n)$. The attaching degree of cell 154 is
$b\equiv2\bmod4$, detected by $Sq^1$, so the first pair is
$P_{153}(2)$ after changing by an odd unit. If $w:S^{184}\to P_{153}(2)$
attaches cell 185, its pinch $pw\in\pi_{30}^S$ must be $\theta_4$.
If $pw=0$, then $w=i\gamma$ for a sphere map $\gamma$, and
$C\gamma\to Cw$ induces cohomology isomorphisms in degrees 153 and
185. The nonzero $Sq^{32}$ would violate stable Hopf invariant one.
The Moore identity now gives $2w=i\eta\theta_4\ne0$: the class
$\eta\theta_4$ has filtration 3, with no surviving 2-primary class
below filtration 3 in the 31-stem, so it is not a double.

## The degree-186 shape

Let $m$ be the attaching degree from cell 186 to cell 185. Exactness
for the cofiber of $w$ gives $mw=0$, so $m$ is a multiple of four.
Collapse the bottom Moore pair; this preserves the mod-two classes
in degrees 185 and 201. The quotient is $C(c:S^{200}\to P_{185}(m))$.
The pinch $pc$ lies in the 2-primary 14-stem, which has exponent 2;
choose a coextension $c_2:S^{200}\to P_{185}(2)$ with $pc_2=pc$.

There is a map $f:P_{185}(2)\to P_{185}(m)$ of degree $m/2$ on the
bottom and degree one on the top, from the commutative square of
degree maps. This includes $m=0$. By exactness, $c-fc_2=i\beta$
for some $\beta:S^{200}\to S^{185}$. Then $(f,i)$ gives a map from
the cone of $(c_2,\beta):S^{200}\to P_{185}(2)\vee S^{185}$ to the
cone of $c$, of degree one on the apex. In degree 185 its pullback is
the second summand generator since $m/2$ is even. That generator is
itself pulled back along the map to $C\beta$ induced by projection
to $S^{185}$. But $Sq^{16}$ is zero on $C\beta$ by stable Hopf
invariant one. Naturality forces the required $Sq^{16}$ in $C(c)$
to be zero as well.

## The degree-193 shape

Here the formal pattern has $Sq^8:185\to193$ equal to zero
(regardless of the value of $Sq^8:193\to201$). The projected
degree-193 attachment is $m\sigma:S^{192}\to S^{185}$ for even
$m$, since the stable 2-primary 7-stem is cyclic and $Sq^8$
detects parity. Exactness gives $wm\sigma=0$.

In fact $2w\sigma=i\eta\sigma\theta_4\ne0$. The class $\sigma\theta_4$
is detected by $x$ in filtration 5 of the 37-stem, and its
$\eta$-multiple by the permanent $h_1x$ in filtration 6 of the
38-stem. This is not a double: the 2-primary 38-stem has exponent
4, and the other two graded generators in filtrations 4 and 5
are connected by $h_0$. A filtration-4 generator doubles to
filtration 5, where each class is that double up to filtration 6.
Every class in filtration 5 or higher therefore doubles to zero.
The Moore exact sequence gives the nonzero bottom inclusion, so
$m$ again must be divisible by four.

Put $A_m=C(m\sigma:S^{192}\to S^{185})$. After collapsing the
bottom Moore pair the apex attaches by $c:S^{200}\to A_m$.
Every possible pinch $pc\in\pi_7^S$ lifts into $A_2$, since
$2\sigma$ annihilates this cyclic group by $2\sigma^2=0$.
There is a map $A_2\to A_m$ of bottom degree $m/2$ and top
degree one. Using it in the same mapping-cone comparison as
above shows $Sq^{16}:185\to201$ vanishes.

Sources: [Xu, proof of Theorem 3.1 and Remark 4.2](https://arxiv.org/pdf/1410.6199#page=5)
and [Isaksen–Wang–Xu's stable-stem tables](https://pmihes.centre-mersenne.org/item/10.1007/s10240-023-00139-1.pdf).
Replay from the repository root: python data/replay-orderfour-four-cell.py.
