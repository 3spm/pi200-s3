# Resolving a fourth-layer extension by multiplication by sigma

Let \(G_m=\pi_m S^3(4)\) and \(H_m=\pi_{m+2}S^5(4)\), as in §4 of the earlier **work/higher/lower/stage.md**. There is no extension between the positive-filtration classes in \(G_{199}\). In particular
\[
          H_{199}\cong F^1 G_{199}\cong(\mathbb Z/2)^2 .
\]
The possible filtration-zero class in \(G_{199}\) is separate.

Use the minimal resolution of the length-four module ending in indices at least four from [the attachment calculation](beta.md). At actual degree \(m\) of \(S^3(4)\) the word degree is \(m+5+s\). The complete ordinary second-page rows in the indicated degrees have these dimensions.

| Degree | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| 191 | 0 | 0 | 0 | 2 | 0 | 0 |
| 192 | 0 | 0 | 1 | 0 | 1 | 0 |
| 193 | 0 | 0 | 0 | 2 | 0 | 0 |
| 199 | 1 | 0 | 0 | 1 | 0 | 1 |

There are no resolution generators in index six through word degree 218. In each subsequent index the first possible degree rises by at least eight by the \(A(2)\)-free projected construction. This excludes all higher rows here.

The unique second-page class in degree 192 and filtration two survives because there is no possible incoming source in degree 193 or outgoing target in degree 191. Choose a representative \(x\). Multiplication by \(h_3\) from degree 192 to degree 199 has rank one from filtration two and rank zero from filtration four. The test in **gray199.py** reads the two \(Sq^8\) entries in the actual resolution, by exactly the primary product rule in **rel/transfer.md**. Thus \(x\sigma\) generates the filtration-three graded piece of \(G_{199}\), which survives by the earlier Gray calculation. The class \(2x\) is in filtration at least four since filtration three is empty. Therefore \(2(x\sigma)=(2x)\sigma\) lies in filtration at least six by the zero second product. That filtration vanishes. Along with the permanent filtration-five involution this proves the assertion on \(F^1G_{199}\). The earlier Gray exact sequence identifies the latter group with \(H_{199}\), since \(E_{198}=0\), the image of \(H_{199}\) is in positive filtration and both groups have order four.

This statement is about actual stable groups on the fourth layers. An image in the full unstable sphere group can still be removed by an incoming boundary.
