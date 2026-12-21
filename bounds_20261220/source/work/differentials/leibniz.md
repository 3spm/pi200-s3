# Right composition through the unstable third page

Write \(U_r(m,s)\) for the unstable Adams page of \(S^3\), with absolute stem \(m\) and filtration \(s\). Write \(S_r(w,j)\) for the stable sphere page in relative stem \(w\). The range used below is \(m\ge103\), \(0\le w\le63\), \(j\le46\), with \(m+w\le201\), with \(w\le20\) if \(m<137\). In this range right products give
\[
 d_3(xy)=(d_3x)y+x(d_3y),\qquad
 x\in U_3(m,s),\quad y\in S_3(w,j).
\]
The operations on the third page are induced by the primary comparison products on the second page. In particular \(d_3x\) may be unknown. Its contribution lies in the image of right multiplication by \(y\) on \(U_3(m-1,s+3)\). Throughout, the formula is an equality of third-page classes, so on raw vectors one must also quotient by the incoming second differential.

## The composition rule

[Baer, Proposition 2.2 and §3.3](https://arxiv.org/pdf/2609.23984#page=4) states the composition rule
\[
 d_r(\alpha\circ E\beta)=(d_r\alpha)\circ\beta+\alpha\circ d_r(E\beta).
\]
Here \(E\) is suspension. For an absolute stem \(m\) on the left the two right sphere dimensions are \(m-1\) and \(m\). By the lambda algebra description and stabilization, the right second pages are stable in all the relative stems needed here. Indeed a monomial in relative stem \(v\) has sum of indices \(v\), so for \(v<m-1\) its leading index satisfies the cut for \(\Lambda(m-1)\). The same applies to the neighboring stems used to compute second-page homology and the third page. Even \(w+4\le67\) is well inside the cut. Stabilization is a map of spectral sequences and the stable identifications commute with suspension. Thus \(y\) has the needed desuspension \(\beta\) on page three. The displayed rule gives the claimed formula. No assertion about multiplicativity of a truncated unstable tower is required here.

## Why the chain comparisons compute this action

Put \(h=m+s\) and \(l=w+j\). On the left second page \(x\) is a class in
\(\operatorname{Ext}_{\mathcal U}^s(\Sigma^3\mathbb F_2,\Sigma^h\mathbb F_2)\)
for unstable left modules. Baer's pairing uses concatenation on the right with the right lambda class suspended \(s\) times, hence based in degree \(h\). The following argument identifies that operation with Yoneda composition independently of any choice of basis for lambda homology.

For a finite type unstable left module \(N\) let \(M=N^\vee\) be its graded dual right module. By [Bousfield and Curtis, §3.2, Theorem 3.3 and proof in §3.6](https://math.mit.edu/~hrm/palestine/bousfield-curtis-spectral-sequence.pdf#page=5), the complex \(V(M)=M\widehat\otimes\Lambda\) in internal degree \(h\) computes
\(\operatorname{Ext}_{\mathcal U}^p(N,\Sigma^h\mathbb F_2)\).
We use the dual formulation of their right-module Ext. The input element \(a\in M_d\) admits words \(\lambda\in\Lambda(d)\) and the differential is
\[
 \delta(a\otimes\lambda)=
 a\otimes\partial\lambda+\sum_{i\ge1}aSq^i\otimes\lambda_{i-1}\lambda.
\]
Take a lambda cycle \(b\) representing \(y\) suspended to the sphere of dimension \(h\). Right multiplication \(a\otimes\lambda\mapsto a\otimes\lambda b\) defines a map from internal degree \(h\) to internal degree \(h+l\), increasing cochain degree by \(j\). For well-definedness, a word of internal degree \(u=h-d\) in \(\Lambda(d)\) multiplies \(\Lambda(d+u)\) into \(\Lambda(d)\). This is the usual lambda concatenation range. To check it directly impose at every letter the bound that its index is less than \(d\) plus the internal degree of the preceding letters. Admissible words with first index less than \(d\) satisfy these bounds, and the concatenation still satisfies them. In a straightening step on \(\lambda_i\lambda_{2i+1+q}\), with current bound \(D\), one has \(i<D\) and \(i+q<D\). The replacements have indices \(i+q-k,2i+1+k\) with \(2k\le q\). The first is below \(D\) and the second is below \(D+(i+q-k)+1\). Later bounds are unchanged. The zero relation when \(q=0\) causes no issue.

The formula for \(\delta\) and the derivation law for \(\partial\) give a cochain map. It commutes with connecting maps because \(V\) is termwise exact in \(M\), as is immediate from the graded truncation defining \(\widehat\otimes\). At \(p=0\) it takes the identity of \(\Sigma^h\mathbb F_2\) to \(b\), so by naturality it agrees with Yoneda composition on every degree-zero class. Agreement in all degrees follows by dimension shifting along free covers of \(N\). Both operations commute with connecting maps, and from each kernel of a free cover the source connecting map surjects onto positive Ext. One can use finite type covers throughout. This also explains why chain evaluations are unaffected by changing between a lambda resolution and a minimal one.

Yoneda composition is computed by lifting a representative of \(x\) to a comparison from the tail of the unstable resolution into a free resolution of \(\Sigma^h\mathbb F_2\), then evaluating the right class. Through degree \(h+l+2\) the latter resolution can be the shifted ordinary stable one. Its generators have degree at least \(h\), and operations through degree \(l+2\) (at most 111 if \(m\ge137\), at most 68 otherwise) on them have no instability relation. Equivalently truncate both resolutions to the indicated internal degrees and use the free unstable modules there. Exactness of the shifted target in those degrees is inherited from the stable resolution. On a source generator below degree \(h\) the comparison is zero, so omitting it from the lift is harmless. The same reasoning applies with \(m-1,s+3\) for \(d_3x\). In a numerical replay all primary operations used by the lift must actually be present in the source and target files.

## The \(Q_2\) application

If \(x\in U_3(143,22)\), \(Q_2\in S_3(57,7)\) and the stable input is \(d_3 Q_2=gt\) with \(t\in S_3(36,6)\), \(g\in S_3(20,4)\), the result in \(U_3(199,32)\) is
\[
 d_3(xQ_2)=(d_3x)Q_2+(xt)g .
\]
Associativity here follows from Yoneda composition on the second page. The stable sphere product is commutative at the prime two, so \(tg=gt\), and the stable stem 56 is still in the same suspension range. Therefore one can evaluate the second summand using two shorter comparisons. The product with a representative of the sphere target on the second page suffices even if one has only the factorization there. Its comparison to the displayed class requires equality modulo stable second-differential boundaries. The numerical nonvanishing, the sphere differential itself and the checks that both inputs are second-differential cycles are separate inputs to this argument.
