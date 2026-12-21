# The product by σ out of degree 63

At two, for every **actual** \(\zeta\in\pi_{63}S^3\), we have
\[
 \zeta\sigma\in F^{17}\pi_{70}S^3,\qquad
 q(\zeta\sigma)\in F^{32}\pi_{66}M,\qquad M=S/2.
\]
[Baer's Moore map, Theorem 2.5](https://arxiv.org/pdf/2609.23984#page=5) comes from a space map \(\Omega^3 S^3\to Q\mathbb{RP}^2\). Thus \(q(\zeta\sigma)=q(\zeta)\sigma\) by a triple desuspension of \(\sigma_{63}\), and its filtration shift is \(-1\).

Run **sh zeta.sh** from this folder with optional path to [Lin's kervaire_database.zip](https://zenodo.org/records/14875701), defaulting to Downloads. It reproduces [zeta.json](zeta.json) from the project unstable resolution, Moore resolution work/baer/q110.res and its ids, and [Lin's Adams and cofiber records](https://arxiv.org/pdf/2412.10876#page=13). We take the resolution files and recorded differential and extension data as inputs, with the conventions in [rp104](../permanent/rp104.md).

## Finite comparisons

Write \(U(n,f)\) for the unstable sphere second page in absolute degree \(n\), and \(M(w,s)\) for the stable Moore second page. The only nonzero lines in \(U(70,f)\) through 16 are \(f=10,13,16\), of dimensions \(1,1,2\). The [secondary system](../../work/differentials/tracks.md) on degrees 37–90, filtrations 1–20, operation bound 28, forces \(d_2:U(71,8)\to U(70,10)\) onto. Thus \(\pi_{70}S^3=F^{13}\).

The [Moore chain comparison](../../work/highvanish/omega2.md) gives column 4 on \(U(70,13)\to M(66,12)\) and columns 1, 2 on \(U(70,16)\to M(66,15)\), as binary masks. The replay uses comparison degree 16, unstable cutoff 78 and filtration 17, with no gauge elimination. The [minimization](../../work/crosscheck/moore-audit.md) gives cell lists \((0,1,1)\) and \((0,1)\) on these targets. In each case the image of bottom inclusion \(i:S^0\to M\) spans the first coordinate. Indeed the surviving bottom generators project to their original sphere generators under the chain projection to the bottom quotient, while top generators project to zero. Dually the remaining bottom coordinates span the bottom image.

In Lin's \(M(66,12)\) basis the only incoming line is the bottom \(i(g\cdot\Delta h_2c_1)\), with the other two symbols surviving. In \(M(66,15)\) the bottom \(i(d_0e_0m)\) survives and the complementary symbol supports \(d_2\). There are no unresolved incoming sources in stem 67. Therefore any nonzero actual unstable symbol at 13 or 16 maps to a nonboundary permanent symbol. At 13 use the nonzero top projection, and at 16 use injectivity and the one-dimensional Moore second-cycle space. No identification between the two bases of top coordinates is needed.

## The stable product

The surviving symbols of \(\pi^S_{59}\) are singletons at \(10,13,29,30,31\). All five are hit by pinch \(C\sigma\to S^8\) in the cofiber extension records. Explicitly, the rows for object 2 have base 0, differential 0 **as a basis index**, and level 0. Lifting the successive leading symbols gives surjectivity of \(\pi_{67}C\sigma\to\pi^S_{59}\). Thus \(\sigma\pi^S_{59}=0\).

The surviving symbols of \(\pi_{59}M\) are singletons at \(8,10,13,29,30\). The filtration-8 symbol is \(Q_2\) times the generator of Lin index 1. Its \(h_3\)-product is literally the surviving basis element of index 1 in \(M(66,9)\). As \(\zeta\sigma\in F^{13}\), its Moore image is in \(F^{12}\), so \(q(\zeta)\) cannot have filtration 8. By the extension records for \(S^0\to M\to S^1\), the symbols at 10, 13 and 29 are hit by bottom inclusions. Successively subtract actual bottom images at those filtrations whenever present. They have zero \(\sigma\)-product by the sphere calculation. The remainder has filtration at least 30, so its product has filtration at least 31 and hence at least 32 by the Moore chart gap.

This excludes both possible initial unstable symbols at 13 and 16 by the comparisons above, proving the assertion.

## Separate test at filtration 16

If \(j(\zeta\sigma)\) vanishes at level \(B_{15}\) of the original unstable tower, where \(j\) precomposes with \(P_{69}\to S^{70}\), exactness gives \(\zeta\sigma=2z\) at \(B_{15}\). Every \(z\in\pi_{70}B_{15}\) projects trivially at \(B_{12}\), since the only earlier symbol is the indicated incoming \(d_2\) at 10. The first-cycle argument applies through level 12, and the second boundary vanishes at level 10. Thus \(z\) at \(B_{13}\) comes from a GEM and \(2z\) vanishes there. The actual product lifts further, and the gaps at 14 and 15 give \(\zeta\sigma\in F^{16}\).

The only possible nonzero image then has symbol \(i(d_0e_0m)\) in \(M(66,15)\). By [the tmf calculation in rp104](../permanent/rp104.md), a bottom lift has nonzero image at filtration 16 in \(tmf\wedge M\). Any other representative differs by filtration at least 32 in \(M\), so it cannot cancel that image. But \(q(\zeta)\sigma\) maps to zero there since \(\pi_7tmf=0\). This also gives the filtration-17 bound, independently of the degree-59 product argument. For this alternative run **python3 -B ../permanent/rp104.py** as well and use its stated sphere input.
