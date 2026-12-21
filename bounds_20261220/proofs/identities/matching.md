# Matching hidden extensions to differentials in a cofiber

Under the project's tower assumptions this gives simultaneous constraints on all filtrations and all page lengths. The argument uses exact sequences of finite abelian 2-groups. Only kernels and images of maps are needed. In particular the groups at intermediate stages need not have exponent two.

## The indexing

Let \(T_{<s}\) be the stage containing layers strictly below \(s\). Suppose the boundary of each stage is represented by a map into a product of mod-two Eilenberg–Mac Lane spaces as for the principal tower of the project. Use a finite tower, or impose convergence with actual images equal to the eventual images in each stage. Assume finite 2-groups in all displayed degrees, with trivial initial groups and finite support in the abutment. Use \(\ell G=\log_2|G|\). All mapping groups are in abelian degrees.

Use a highly suspended, mod-two cohomologically trivial map \(f:S^{n+d}\to S^n\), and its cofiber \(C_f\). The same proof works with highly suspended finite complexes in place of the spheres if the maps on layers vanish as required. For each target \(T\) use the exact sequence
\[
 Z(T)\longrightarrow E(T)\xrightarrow{p}X(T)\xrightarrow{f^*}Y(T),\qquad
 Z=\pi_{n+d+1},\quad E=[C_f,-],\quad X=\pi_n,\quad Y=\pi_{n+d}.
\]
Thus a subscript \(s\) denotes evaluation at \(T_{<s}\). The groups without a subscript mean the limiting ones. Define \(F^s X=\ker(X\to X_s)\), and similarly for the other groups. For \(V=X,Z,E\), let \(d_V(i,j)\) be the rank of the **outgoing** differential from layer \(i\) to layer \(j>i\) in the tower of \(V\), hence of page \(j-i\) in the layer convention. Include the first page in a nonminimal tower. In the Moore case the top degree in the project is \(n+1\).

The extension rank for \(f\) is
\[
 \rho(s,t)=\ell\big((f^*F^s X+F^tY)/F^tY\big).
\]
Write \(m(i,j)=\rho(i,j+1)-\rho(i,j)-\rho(i+1,j+1)+\rho(i+1,j)\). The map raises the filtration, so \(m\) is supported at \(i<j\). In the case \(f=2\), \(n=200\), the entries are the project's multiplicities of halves in filtration \(i\) with doubles in filtration \(j\). All of the following statements concern the given tower and actual group images, with no assumption about a splitting at finite stages.

## Theorem 1. Exact formula on relative intervals

Let \(T_{[a,b]}\) be the homotopy fiber of \(T_{<b+1}\to T_{<a}\), and let \(\tau(a,b)\) be the length of the image of \(f^*\) on this target. Then
\[
 \boxed{\tau(a,b)=\sum_{a\le i<j\le b} (d_E(i,j)-d_X(i,j)-d_Z(i,j)).}
\]
In particular the signed sum is nonnegative on every interval. Its individual summands can have either sign. Taking a whole convergent tower, with all sums finite, gives the total image length. For \(f=2\) this is exactly \(b_n\).

**Proof.** Build the relative interval one layer at a time. At a step \(j\), write \(c_V=\sum_{a\le i<j}d_V(i,j)\). This is the length of the image of the obstruction map on \(V\) of the preceding relative stage. Indeed filter the latter group by the first permitted layer \(i\). Obstructions of lifts supported at \(i\) modulo those supported at \(i+1\) give exactly the page-\((j-i)\) images at \(j\), by the definition of the exact couple. Kernels from projecting a relative lift into a larger window map to zero under the obstruction by naturality with identity on the terminal layer. This proves the assertion including at a truncated left endpoint.

Let \(h\) be the length of the kernel of projection on \(X\) in this step. The change in \(\ell X\) is \(h-c_X\). Every element of the kernel comes from the last layer, where \(f^*\) vanishes. Thus projection on \(\ker f^*\) also has kernel of length \(h\). Its cokernel has length \(c_E-c_Z\). Indeed, lift an element of the old kernel to an element of \(E\) by exactness. The obstruction to lifting this chosen element one more stage is well-defined modulo the obstructions of top-cell changes. The map from top-cell obstructions into the cofiber obstruction group is injective since the suspended attaching map induces zero on maps into the classifying GEM. The resulting quotient obstruction vanishes precisely when a lift can be chosen at the new stage, and every obstruction in that quotient occurs. Therefore the change in \(\ell\ker f^*\) is \(h-c_E+c_Z\). Subtract and sum over \(j\).

## Theorem 2. One distinct containing arrow per extension

There is an injection from the multiset of \(m(i,j)\) extension intervals \((i,j]\) to the multiset of \(d_E(p,q)\) differential intervals \((p,q]\), such that
\[
                      p\le i<j\le q .
\]
One matching works for *all* extension intervals simultaneously. No statement about canonical representatives is required.

For cuts \(s\le t\) put
\[
 D_V(s,t)=\sum_{p<s,\ q\ge t}d_V(p,q),\qquad
 B(s,t)=\sum_{i<s,\ j\ge t}m(i,j).
\]
Then
\[
 \boxed{0\le D_E(s,t)-B(s,t)\le D_Z(s,s)+D_X(t,t).}
\]
For any collection of intervals, its total multiplicity is bounded by the number of arrows in the **union** of their containing sets. This gives additional inequalities beyond one rectangle at a time.

**Proof.** For a family \(V\) define the inverse system
\[
      T_V(s)=V_s/\operatorname{im}(V\to V_s).
\]
Its elements are classes modulo those that extend to the limit. For any such inverse system \(W\), set \(r_W(s,t)=\ell\operatorname{im}(W(t)\to W(s))\) for \(s\le t\), and put
\[
 c_W(i,j)=r_W(i+1,j)-r_W(i,j)-r_W(i+1,j+1)+r_W(i,j+1).
\]
These integers are nonnegative. Indeed the first difference is the length of the kernel of the step down from \(i+1\) to \(i\) restricted to the image from \(j\), and that kernel decreases upon replacing \(j\) by \(j+1\). Telescoping recovers \(r_W\) from the intervals meeting both cuts, provided that the starting group and eventual images are zero.

For \(W=T_V\), that kernel is the space of leading symbols at \(i\) liftable through \(j-1\), modulo those liftable to the limit. In more detail, if a representative restricts to a limiting class at \(i\), subtract the projection of that class at \(j\). The resulting representative has zero projection at \(i\). Its value at \(i+1\) now comes from layer \(i\). Quotienting the choices eliminates earlier boundaries, which lift through every higher stage as boundary symbols. The difference in this kernel upon extending through \(j\) is precisely the outgoing differential of page \(j-i\). Equivalently one can apply the obstruction at \(j\) modulo the obstructions of classes supported at \(i+1\). Its kernel consists exactly of the leading values still liftable at \(j+1\). Thus \(c_{T_V}(i,j)=d_V(i,j)\) and \(r_{T_V}(s,t)=D_V(s,t)\).

Now apply the preceding construction to the exact sequence of mapping groups. The middle homology of
\[
          T_Z\longrightarrow T_E\longrightarrow T_X
\]
is canonically the inverse system
\[
 O(s)=\frac{f^*X\cap F^sY}{f^* F^s X}.
\]
To see this at cut \(s\), take a representative \(v\in E_s\) whose restriction in \(X_s\) comes from \(x\in X\). Associate the class of \(f^*x\). The choice of \(x\) changes the answer by \(f^*F^sX\). An element of \(E\) or a top-cell representative changes nothing. Every class is obtained this way by exactness at \(X_s\). If the answer is zero one can change \(x\) by an element of \(F^s X\) until its image vanishes in \(Y\). Subtract an actual lift from \(E\). The remainder comes from \(Z_s\), proving injectivity. The construction commutes with restriction.

Write \(P_s=f^* F^s X\) and \(Q_t=f^* X\cap F^tY\). Then \(r_O(s,t)=\ell Q_t-\ell(P_s\cap Q_t)\), as the restriction map is induced by inclusion. Taking differences gives \(c_O(i,j)=m(i,j)\), without choosing bases.

Put \(U=\operatorname{im}(T_Z\to T_E)\), \(K=T_E/U\), \(V=\operatorname{im}(T_E\to T_X)\). We have a surjection \(T_E\to K\), an injection \(O\to K\), and \(K/O=V\). For an injection \(A\to B\) the restricted kernel in the preceding difference formula injects into the corresponding one in \(B\). Hence at each fixed left endpoint the number of intervals in \(A\) reaching at least \(t\) is bounded by the corresponding count in \(B\). Match in decreasing order of right endpoint. For a surjection \(B\to C\), the image from \(j\) at \(s\) modulo the image from \(j+1\) surjects onto the corresponding quotient for \(C\). Thus at each fixed right endpoint one may match intervals of \(C\) to intervals of \(B\) starting no later, in increasing order of left endpoint. Composing the two matchings proves the assertion. This proof uses only finite lengths and exactness. It is related to the [induced matching theorem of Bauer and Lesnick](https://arxiv.org/abs/1311.3681).

Finally passing from \(T_E\) to \(K\) loses at most \(\ell U(s)\) from the image between the two cuts. Passing from \(K\) to \(O\) loses at most \(\ell V(t)\) by taking a quotient at the domain. These are bounded by \(\ell T_Z(s)\) and \(\ell T_X(t)\). This proves the second displayed inequality.

## Consequences and limits

For all integers \(h\ge1\), the number of jumps of length at least \(h\) is at most the sum of the outgoing cofiber ranks on pages \(h\) and later. The same bound holds for nonnegative, inclusion-increasing weights on intervals. For a cutoff with no ordinary incoming or outgoing crossing the cut, the Moore count across the cut gives the exact number of doubles crossing it.

The proof never identifies a mixed class on a given page with a permanent element. Missing long arrows outside a computed rectangle must be allowed. In particular, known lower bounds on Moore differential ranks cannot serve as upper bounds in the matching. The supplied chart contains unresolved ranks and the theorem alone changes no numerical bound.
