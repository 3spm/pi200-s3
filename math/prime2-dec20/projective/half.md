# A Moore comparison for the possible half

Use \(A_n,B_n,H,\phi,J,e,R,q\) as in power.md, and \(u=E^2\). Write \(P_m=S^m\cup_2 e^{m+1}\) with pinch \(p\) and bottom \(i\). A coextension \(\tilde\eta_m:S^{m+2}\to P_m\) with \(p\tilde\eta_m=\eta_{m+1}\) exists stably since \(2\eta=0\). Work in high dimensions and choose the coextensions by suspension.

Let \(\beta\in A_n\) be arbitrary, \(x=H\beta\), \(z=R\beta\). There exists an extension \(\bar x:P_n\to S^5\) of \(x\) such that
\[
                    \phi\bar x=z p:P_{n-2}\longrightarrow S^3 .
\]
Here \(\phi\) and \(q\) on suspended complexes are defined by adjunction as in the two EHP and bundle sequences. Put \(r=q\bar x:P_{n-1}\to S^3\), so \(ri=z\). Then
\[
                    J^2\beta\equiv J(r\tilde\eta_{n-1})\pmod {2A_{n+2}}.
\]

For the extension claim use the EHP fiber row \(\Omega^2 S^3\to\Omega^2 S^5\xrightarrow{\phi} S^3\) in the indicated high range, with preceding arrow \(\Omega S^3\to\Omega^2 S^3\) inducing \(J\). Connected covers give the same groups. The identity \(Jz=2\beta\) is the commutation formula. In the path model for the fiber of \(\phi\), a representative of \(\beta\) consists of the adjoint of \(x\) together with a contracting path for its composite with \(\phi\). Homotope its precomposition with degree two on \(S^{n-2}\) to the fiber inclusion of \(z:S^{n-2}\to\Omega S^3\). The first component of this homotopy contracts twice the adjoint of \(x\), furnishing the desired Moore extension. To compute \(\phi\) of the extension, contract its restriction to the bottom using the original contracting path. The second component of the homotopy identifies the resulting map on the top quotient with the adjoint of \(z\), up to the suspension sign. That sign is immaterial as \(2z=0\).

Now set \(v=\bar x\tilde\eta_n\). Naturality gives \(\phi v=z\eta=2\beta=\phi u\beta\). By EHP there is \(y\in A_{n+2}\) with \(Hy=u\beta-v\). Consequently
\[
             2y=J R y=Jq(u\beta-v)=J^2\beta-J(r\tilde\eta_{n-1}).
\]
This proves the congruence without assuming \(\beta\) has order two.

For \(n=198\) and \(\beta\) as in Hopf198.md it suffices to prove \(J(r\tilde\eta_{197})\in F^{16}A_{200}\) for one such extension. Then the exhibited \(2y\) has nonzero filtration-15 symbol and \(b\ge1\). In particular \(r\in F^{14}\) would suffice by the ordinary filtration-one comparisons for \(\tilde\eta\) and \(J\). The former follows from its zero map on mod-two cohomology. The bottom of \(r\) is already in filtration 14 if the leading \(R\) coefficient vanishes. These arguments do not establish the required filtration on the entire Moore source.
