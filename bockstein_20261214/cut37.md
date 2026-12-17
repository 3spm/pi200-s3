# The last kernel line at filtration 37

Use the hypotheses of the archived notes `work/highvanish/cone.md`, `work/crosscheck/stable-target.md`, `work/higher/weak/{hidden34,missing37}.md` and `work/exponent/lower37.md`. They include the resolution comparison in [Baer, Theorem 2.5, Steps 1–2](https://arxiv.org/pdf/2609.23984#page=4), its primary algebraic model, the high primary strip and secondary track equations, the sphere chart and convergence. The cut uses a specific map of towers. Below \(M\) means the **stable target** and \(X=\pi_{200}(S^3)_{(2)}\).

Write \(U_i\to N_i\) for the double-suspension fiber tower and its stable comparison, and \(C_a=\operatorname{fib}(U_a\to N_{a-1})\). By the exactness argument of cone.md §1 the image of \(F^{37}X\) is covered by \(\pi_{197}U_{36}\). The kernel of projection of this last group to \(\pi_{197}N_{34}\) maps in \(X\) into the image from \(C_{35}\).

There is a natural map of towers \(\Omega N_{a-1}\to C_a\). Write its map at page \(r\) as
\[
 J_r:M_r(m,a-1)\longrightarrow C_r(m,a).
\]
In the primary cone the loop summand is a subcomplex with quotient the ordinary \(U\) complex. Its cohomology sequence therefore gives
\[
 \ker J_2=\operatorname{im}(\nu_2:U_2(m+4,a)\to M_2(m,a-1)),
\]
where \(U_2\) here uses absolute sphere indices. We use exactness only at this page.

* For \(m=197,\ a\ge35\), the cone dimensions start \(0,2,2,0,1\) and then vanish. The high strip computation in cone.md §§4–5 forces two incoming ranks at 36, one at 39 and one outgoing rank at 37. At most the single line \(C_3(197,37)\) remains.
* Take \(x=17\) at \(M_2(197,36)\), a second cycle pinching to sphere mask 1. The sphere chart has \(d_3(g^3 x_{136,24})=g^8m\), IDs 15683 to 16118. In the common Lin coordinates this says \(d_3^M[x]\) has bit 8 at \(M_2(196,39)\) modulo second boundaries. Every second boundary has bit 8 zero. These are the pinch and product tests of lower37.md.
* The **entire** primary comparison \(U_2(200,40)\to M_2(196,39)\) has bit 8 zero. The seven scalar zeros are singleton equations 50805–50811. Thus \(J_2\) sends any such representative of \(d_3^M[x]\) to a nonzero class. It is a second cycle by naturality and has no incoming second boundary since \(C_2(197,38)=0\).

Consequently \(d_3^C J_3[x]=J_3 d_3^M[x]\ne0\). This detects the source as well. **The cone contributes zero from 35 on.** The conclusion uses no identification of tertiary differentials on the cone with those on a homogeneous Goodwillie layer. By separatedness of the images in \(U_0\), vanishing from page four in this range makes the kernel image zero.

For clarity, the *actual projected image* in \(N_{34}\) has length at most two. The positive-gap comparison identifies its ambient image with the stable gap \(34,36\). The argument of missing37.md requires only the omitted leading pinch coordinate 256 at Moore stage 36, i.e. the zero bit 8 of \(U_2(200,37)\to M_2(196,36)\). This holds for the same comparison by singleton equations 50640–50645. Briefly the full gap has length at most three by hidden34.md. For the sphere connecting class \(z\) of chart arrow 14819 to 15442, either \(2z\ne0\) gives a new independent double at 38 and lowers this to two, or \(2z=0\) allows a Moore lift detecting the omitted coordinate, well defined on the gap image since the projection kernel pinches into the known boundary space. In the latter case the actual projected image has codimension at least one.

It follows that \(\ell F^{37}X\le2\). The prefix through filtration 36 contributes at most 74 to length and 71 to generator count, including the independent filtration-23 credit only once. Thus
\[
 a+2b\le76,\qquad a+b\le73,\qquad a\le73,\qquad b\le37
\]
using the known split \(C_2\). This replaces the earlier tail allowance of three by two.

The further consequence \(F^{38}X=C_2\) is explained in `next_agent/d4.md`, last paragraph. The unresolved sphere fourth differential in the rest of that note is unnecessary for these bounds.

Run `python3 first_cut.py` for the rank, comparison coordinate, product, chart and ledger checks. The proof uses the previously established gap estimate and high-strip vanishing as inputs.
