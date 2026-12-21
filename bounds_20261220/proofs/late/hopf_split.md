# Recovering doubling from the degree-eight sphere stage

Work at two, under the ordinary tower and degree-support hypotheses of **moore_layers.md**. Use the stage EHP comparison of the archived **work/higher/lower/stage.md**, §§1,4,7,10, and the identities in the new **work/power/power.md** and **commute.md**. Write
\[
 X=\pi_{200}S^3=C_2^a\oplus C_4^b,\quad
 S^m_i=P_{2^i}I(S^m),\qquad
 T_i=P_{2^i}W(S^1).
\]
Here \(S^m(i)\) denotes a sphere layer spectrum, and \(T_i\) is a stage. The comparison identifies \(X\) with \(\pi_{197}T_5\). Let \(H:X\to\pi_{200}S^5\) be the second James–Hopf map. We use
\[
 2H=0,\qquad 2x=\eta_3^2 Hx
\]
for actual homotopy. The superscript on \(\eta_3\) means composition of \(\eta_3:S^4\to S^3\) with \(\eta_4:S^5\to S^4\).

## A zero map on the fourth layers

The stable homomorphism
\[
 \pi_{200} S^5(4)\xrightarrow{(\eta_3^2)_*}\pi_{200}S^3(4)
\]
is zero. In these degrees the source is elementary of rank two entirely in stable Adams filtration three and the target elementary of rank three entirely in filtration four. These are the rows called \(H_{198}\) and \(G_{200}\) respectively in the archived stage computation. They have the same absolute homotopy degree.

Indeed the homogeneous map of arity 16 factors through the corresponding arity-16 spectrum for \(S^4\). Each factor is null after smashing with \(H\mathbb F_2\). To see this, use the homogeneous formula
\[
 (\partial_{16}I\wedge (\Sigma^\infty S^m)^{\wedge16})_{h\Sigma_{16}}.
\]
Extension of scalars to \(H\mathbb F_2\)-modules is symmetric monoidal and preserves homotopy orbits. The Hopf factor of sphere spectra becomes zero by degree over the field. Taking its 16-fold tensor power with permutation symmetry preserves the nullhomotopy, by applying the tensor-power functor to that path of maps. Smashing with the derivative and forming homotopy orbits gives the assertion. Both factors raise Adams filtration by at least one. Thus the image would have to lie in filtration at least five. The intermediate calculation uses only the homogeneous functor at arity 16, without any assumption about missing layers for even spheres.

Write \(Y=\pi_{200}S^5_3\), \(u:\pi_{200}S^5\to Y\) and \(Y_0=\operatorname{im}u\). The comparisons to stage four on the two actual spheres are isomorphisms in this degree by **stage.md**, §§7,9. Therefore \(\ker u\) is the image of \(\pi_{200}S^5(4)\), elementary of dimension at most two. The zero homomorphism just proved and naturality imply that there is a unique map
\[
                   \lambda:Y_0\longrightarrow X,\qquad
                   \lambda u=(\eta_3^2)_* .
\]
It can be evaluated by taking any lift to \(\pi_{200}S^5_4\) and applying the stage-four map. No knowledge of the projection of that lift to a chosen fourth-layer basis is required.

## Actual order and split summands from one stage

Let \(V=\pi_{197}T_4\). The natural stage EHP sequence gives
\[
  \pi_{201}S^5_3\longrightarrow \pi_{199}S^3_3
  \longrightarrow V\xrightarrow{r}Y
  \longrightarrow \pi_{198}S^3_3 .
\]
The middle map is obtained from the two successive EHP fibers, fixing its choice as in **stage.md**, §10. With \(p:X\to V\) the stage projection, the composite \(r p\) is \(uH\) up to sign. Thus
\[
      h=rp,\qquad J=h(X),\qquad 2x=\lambda h(x).
\]
In particular every lift of every element of \(\ker r\) has order at most two. This works at every filtration and does not ask for a Moore extension in a stable Adams tower.

Use \(d\) for elementary dimension and \(\ell\) for binary log-order. Put
\[
 A=\ker r,\quad Z=\operatorname{im}r,\quad
 e=\ell\ker p,\quad \Delta=\ell(V/pX),\quad
 \Delta_A=\ell(A/(A\cap pX)).
\]
The stage-five exact sequence gives \(e,\Delta\le1\) and \(0\le\Delta_A\le\Delta\), by the order-two fifth layer in stems 197 and 196. The kernel of \(h\) is elementary and contains \(2X\), since \(2H=0\). Consequently
\[
  k=d\ker h=e+\ell A-\Delta_A,\qquad
  dJ=\ell Z-\Delta+\Delta_A .
\]
Moreover
\[
 \boxed{\quad
 b=d\lambda J,\qquad
 G=k+d\ker(\lambda|J),\qquad
 a=k-b+d\ker(\lambda|J).\quad}
\]
In fact \(h\) maps \(X[2]\) onto \(\ker(\lambda|J)\), with kernel \(\ker h\). Passing to \(X[2]/2X\) leaves the elementary exact sequence
\[
 0\longrightarrow \ker h/\lambda J
 \longrightarrow X[2]/2X
 \longrightarrow \ker(\lambda|J)\longrightarrow0 .
\]
This counts the two possible sources of split summands without an intersection error. The left term includes the kernel of the stage restriction \(p\) before quotienting by doubles. The right term comes from actual order-two classes detected by the degree-eight James–Hopf image.

## Eliminating the unknown fifth obstruction with at most one shared bit

Everything below uses stage groups and maps. Define
\[
 J_* = Z\cap u(\pi_{200}S^5[2]),\qquad
 \tau=\ell(Z/J_*),\quad q=d\ker(\lambda|J_*),\quad t=d\lambda J_*.
\]
The source of \(u\) here can equally be taken at stage four. A useful direct test for this image is first to require an element of \(Y[2]\) to lift to stage four, then to double any lift. The result lies in \(\ker u\) and is independent of the lift because \(\ker u\) is elementary. Vanishing is equivalent to an order-two lift.

One has
\[
 J\subseteq J_*\subseteq Z,\quad
 \tau\le\Delta-\Delta_A\le1 .
\]
In particular, if even one class of \(Z\) fails this order-two lift test, then \(J=J_*\), \(\Delta=1\) and \(\Delta_A=0\). In general write \(c=\Delta-\Delta_A-\tau\) and \(\rho=t-b\). Then
\[
 0\le\rho\le c,\quad \Delta_A+c\le1-\tau,
\]
and the simultaneous values are
\[
 \begin{aligned}
 b&=t-\rho,\\
 G&=e+\ell A+q-\Delta_A-c+\rho,\\
 a&=e+\ell A+q-t-\Delta_A-c+2\rho .
 \end{aligned}
\]
This follows by restricting \(\lambda\) to a subspace of codimension \(c\). In particular
\[
  b\ge t-(1-\tau),\qquad G\ge\ell A+q-(1-\tau),\qquad
  a\ge\ell A+q-t-(1-\tau).
\]
The same unknown codimension is used once. For instance, \(\ell A+q-t+\tau\ge9\) suffices for eight split summands. This is a test on stage groups and images. No raw count of stable second-page classes is inserted.

## A stronger pinch for simultaneous tests at all layers

A right Hopf preimage of every double may be required to have order at most two. Indeed the map \(T\) in the supplied **lower_20261215/comparison/scaleT.md** factors on homotopy through the projection of the fiber of doubling on \(S^5\), so \(2T=0\) and \(2x=(Tx)\eta\). Equivalently use \(R=qH\) and \(2q=0\) in **power.md**.

In the tests of **moore_layers.md** one can therefore replace \(Z_\eta\) by
\[
 Z_{\eta,2}=\operatorname{cofib}(i\eta:S^{196}\to P_{195}),
 \qquad i:S^{195}\to P_{195}.
\]
Its pinch to the top sphere is in degree 197. For any stage \(T_i\), the kernel of precomposition by this pinch on \(\pi_{197}T_i\) is
\[
                   (\pi_{196}T_i)[2]\,\eta .
\]
The cofiber sequence identifies the kernel with the image from \([P_{196},T_i]\) by precomposition with \(i\eta\) after suspension. Restricting these Moore maps to the bottom gives exactly the subgroup killed by two. Applying the full attaching quotient as in **moore_layers.md** thus tests the smaller intersection
\[
 U_i\cap2\pi_{197}T_i\cap(\pi_{196}T_i)[2]\,\eta .
\]
Finally, the image of the true doubles at that stage is \(p_i\lambda J\). If only \(J_*\) has been computed, a further safe intersection is \(p_i\lambda J_*\). Using this common image across the layers prevents a separate arbitrary choice of double in each layer.

## A common test with ordinary sphere inputs, without Moore extension costs

Put
\[
 V_*=\{v\in V:r(v)\in J_*,\quad 2v=p\lambda r(v)\},\qquad
 W_*=\ker(\lambda r:V_*\to X),\qquad
 \tau_*=\ell(V/V_*).
\]
Then \(pX\subseteq V_*\), so \(\tau\le\tau_*\le1\). If either defining condition fails even once, \(V_*=pX\). Also \(W_*\) is elementary because its elements double to zero, and
\[
 p(X[2])=W_*\cap pX,\qquad p(2X)=2pX\subseteq 2V_*\subseteq W_* .
\]
For the last inclusion use that \(J_*\) is killed by two and that \(V_*\) is a subgroup. For the first identity, if \(p x\in W_*\) then \(2x=\lambda rp x=0\) in the full group. Thus every ordinary lift of such an element has order at most two.

Take any subgroup \(F\) of the kernel of \(V\to\pi_{197}T_1\), and set
\[
 n(F)=d\big((F\cap W_*)/((F\cap W_*)\cap 2V_*)\big).
\]
The first-stage periodic split line, detected by the project's real K-theory map, is separate from classes projecting to zero in \(T_1\). The same first-stage test vanishes on all doubles. Therefore
\[
     a\ge 1+n(F)-(1-\tau_*).
\]
Indeed \(F\cap W_*\) meets \(pX\) with codimension at most \(1-\tau_*\), and passing to the indicated quotient does not increase this codimension. Lift representatives of an independent family in that intersection. A relation modulo doubles would project to a relation modulo \(2V_*\), which is excluded by construction.

If \(F\subseteq pX\), the inequality improves to \(a\ge 1+n(F)\). In this case one can replace \(W_*\) in the numerator by the simple condition \(\lambda r(v)=0\), and the denominator by the possibly larger \(2V\) for a weaker, still valid test. Thus **seven directions in this one quotient suffice for eight split summands**. One can take \(F\) generated by ordinary stage-four projections of lifts from the second, third and fourth layers in filtrations \(16,8,3\) of **moore_layers.md**. These are ordinary sphere lifts, without a separate order-two extension condition on any individual stable representative. The connecting quotient in the definition of the ordinary images still matters. Arbitrary choices of stage-four projection of such lifts are allowed. If an implementation uses only classes in \(\ker r\), the condition on \(\lambda\) disappears entirely.

The fifth direction, if present, vanishes in \(V\). It can be added independently when \(e=1\) and \(\ker p\cap\lambda J_*=0\). In fact the latter condition implies \(\ker p\cap2X=0\), so its order-two generator is split and independent of the above projected family. This last extra condition is sufficient and is not assumed.

### Numerical replay

Run **python3 -B hopf_check.py**. The four small input files under **stage_data** are copies from the supplied historical **work/higher** and **work/higher/lower** calculations. As in **replay_layers.py**, ignore the last row of the truncated ordinary resolution for the three-sphere and replace it by the complete relative-bar calculation. The replay checks the relevant support and the simultaneous dimension formulas. The geometric comparison is a separate hypothesis of the written argument.

## A sufficient test using only sphere incoming images

For an alternative test, let \(r_i:V_i\to\Sigma^{-3}S^5(i-1)\) denote the layer map induced by the iterated EHP comparison, where \(V_i\) again denotes the layer spectrum of **moore_layers.md**. For \(i=2,3,4,5\), set
\[
 B_i'=\operatorname{im}(\pi_{201}S^5_{i-2}\to \pi_{200}S^5(i-1)).
\]
Take any subgroup of \(\pi_{197}V_i\) whose classes admit order-two lifts through the full tower over that layer. One may in particular take the restrictions of the high Moore classes in **moore_layers.md**. Let \(m_i\) be the dimension of the image under \(r_i\) modulo \(B_i'\). Then
\[
                         a\ge1+\sum_{i=2}^5m_i .
\]
Indeed the chosen lifts map under \(H\) to elements projecting to zero in \(S^5_{i-2}\). Their projections at \(S^5_{i-1}\) have precisely the indicated images. Lift a basis at each layer. The resulting images under \(H\) are independent by projecting any relation to its first nonzero stage. All doubles are killed by \(H\), and the periodic class is separate by the first-stage test as above. This avoids a direct determination of the larger incoming images in the double-suspension-fiber tower.

For example, the branch called \(k=0\) in the archived **stage.md**, §4, has a nonzero map from the fifth stable layer to the two-dimensional group \(\pi_{200}S^5(4)\). Whenever that stable value avoids \(B_5'\), the fifth-layer class is a split summand, since its actual James–Hopf image is nonzero. Its independence from other known directions beyond the first-stage periodic line must still be checked.
