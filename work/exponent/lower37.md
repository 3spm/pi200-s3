# Outgoing differentials for the class at unstable filtration 37

Let \(U(n,s)\) use absolute stem \(n\) on \(S^3\), and let \(S(n,s),M(n,s)\) use stable stem \(n\) on the sphere and on the mod-two Moore spectrum. Masks are in the minimal-resolution coordinates used in the calculation and start with bit zero. Use [Baer’s Theorem 2.5](https://arxiv.org/pdf/2609.23984) and [the primary identification](../highvanish/omega2.md), giving
\[
 \nu_r: U_r(n,s)\longrightarrow M_r(n-4,s-1).
\]
The numerical inputs are the stable sphere chart and independent second-differential data under [the project conventions](../package/first.md), the [Moore second-differential equations](../baer/stable.py), and the [unstable equations](../differentials/tracks.md).

**Result.** Mask 32 at \(U_2(200,37)\) is in the raw final cycle subspace. Its Moore comparison is mask 128 at \(M_2(196,36)\). This still allows incoming boundaries. The argument alone gives no increase in a numerical lower bound.

## 1. A Moore product

The group \(S_2(194,35)\) has dimension two with a unique nonzero second-differential cycle \(Y\). This vector passes the outgoing tests through \(d_7\). For the checks beyond the second differential use the following stable sphere targets.

| page | target \((193,f)\) | dimension on the third page | test |
|---|---|---|---|
| 3 | 38 | 1 | The line survives to receive the explicit fourth differential from label 14827. |
| 4 | 39 | 1 | Its generator 15691 supports a nonzero fourth differential and cannot be a fourth-differential boundary. |
| 5 | 40 | 0 | Empty. |
| 6 | 41 | 2 | The third and fourth differentials from 15688 and 15448 exhaust this row. |
| 7 | 42 | 0 | Empty. |

Choose a coextension \(\widetilde\eta\in\pi_2 M\) pinching to \(\eta\in\pi_1 S\). This exists by \(2\eta=0\). It has Adams filtration one since \(H_2 M=0\) and its pinch has filtration one. Its symbol \(t\in M_2(2,1)\) is the unique nonzero vector there. The product \(tY\) is a raw cycle through the seventh differential by the sphere action on the Moore spectral sequence. If a factor is hit earlier, the product already represents zero on later pages. For every \(r\ge8\) its target is \(M_r(195,36+r)\). Those rows are already final at the fifth page, since \(195/5+5=44\), by [Chang’s Theorem 1](https://arxiv.org/pdf/2009.02834). Thus \(tY\) is a raw final cycle.

In the aligned Lin basis the two columns of multiplication by \(t\) from \(S_2(194,35)\) are \(132\) and either \(2\) or \(34\). None of these three individual masks is a Moore second-differential cycle. Both sums \(134,166\) are. Thus \(Y\) has Lin mask 3 and \(tY\) is congruent to mask 128 modulo the Moore second-differential boundaries \(\langle 6,32\rangle\). In particular 128 itself is a raw final cycle. The calculation also proves \(\nu_2(32)=128\) and that 32 is an unstable second-differential cycle.

## 2. Two missing directions are raw boundaries

The finite primary comparison is injective at \(U_2(199,s)\) for \(40\le s\le42\). At \(U_2(200,a)\), \(38\le a\le42\), its image contains all coordinate directions except possibly the following two.

* At \(a=39\) the omitted direction is mask 1 in \(M_2(196,38)\). The sphere third differential from 15679 hits \(g^8t_{\mathrm{sph}}\), label 16113, whose Lin mask is 1. Here \(t_{\mathrm{sph}}\) is the customary sphere class at \((36,6)\). Since \(h_0\) from \(S_2(196,37)\) is zero, the bottom inclusion sends that mask to 1 in the Moore basis. By naturality this is a raw boundary by the third differential.
* At \(a=40\) the omitted direction is mask 8 in \(M_2(196,39)\), a top-cell coordinate. The Moore second-differential cycle of mask 17 at \(M_2(197,36)\) pinches to Lin mask 1 at \(S_2(196,36)\), which is \(g^3 x_{136,24}\) or label 15683. Its sphere third differential hits \(g^8 m\), label 16118, Lin mask 1 at \(S_2(195,39)\). The coordinate of mask 1 on this sphere row is exactly the Moore coordinate of mask 8 after pinch. All ordinary second-differential boundaries there lift to Moore second-differential boundaries because \(h_0\) vanishes on \(S_2(196,37)\). These Moore boundaries have zero mask-8 coordinate. Thus the Moore third differential of mask 17 has a representative with that coordinate nonzero.

Only the indicated monomials need an identification between chart and resolution bases. Each of \(g,m,t_{\mathrm{sph}},x_{136,24}\) belongs to a one-dimensional sphere row. The program checks the iterated products in the Lin resolution by carrying all linear uncertainty at each step. For the cell maps the retained top coordinates of [q198.ids](../baer/q198.ids) are the displayed independent coordinates on the kernel of \(h_0\). This follows from [the minimization](../baer/moore.cc), where the inclusion of the dual cochain complex sends top coordinates into the kernel of the cancelled scalar block. On bottom-only classes the map is reduction modulo the image of the same block. The verifier checks the relevant kernels, projections and ranks explicitly.

For \(s,a\ge43\) the ordinary primary isomorphism range follows from [the Mahowald comparison inequalities](../highvanish/comparison.md). Consequently at every \(a\ge38\),
\[
 M_2(196,a-1)=\operatorname{im}\nu_2(200,a)+B^{M}_{\infty}(196,a-1).
\]

## 3. Injection on every possible outgoing target

For all \(r\ge2\), the map \(\nu_r(199,s)\) is injective for \(s\ge\max(40,37+r)\). The base case was verified above. Suppose it holds through \(r\) and take \(s\ge\max(40,38+r)\). A Moore incoming \(d_r\) there has shifted source \(a=s-r\ge38\). Choose a raw representative of that source and subtract a raw final boundary to obtain \(\nu_2(y)\). By induction at the targets \((199,a+i)\), for \(2\le i<r\), the class \(y\) passes all tests preceding \(d_r\). The subtracted raw boundary has zero outgoing differential on every page. Hence the given incoming Moore differential lies in the image of an incoming unstable differential. Injectivity persists on passage to the next page. This proves the claim.

For \(r\ge3\), the target of the unstable candidate is \((199,37+r)\), in the range just proved. Its Moore image has zero outgoing differential. Together with the direct second-differential test, this proves the result.

## Replay

From this directory execute [replay_lower.sh](replay_lower.sh). The required exports are [lin45.res](../lower/lin45.res), [lin45.ids](../lower/lin45.ids), the Moore files in [baer](../baer), the primary unstable resolution and secondary strips in [secondary](../secondary), and the chart used by [stable.py](../lower/stable.py). The check is [lower37.py](lower37.py), with a saved run in [lower37.log](lower37.log).

The ordinary stable product calculation uses the same free chain comparison equations as the primary calculation, without unstable excess restrictions. To multiply by the unique class of stem \(j\), filtration \(k\), shift the free resolution of the target back by \((j,k)\) and map to the sphere resolution, taking the unit coefficient on the corresponding generator to be one. This is the comparison formula for the Yoneda product. Generators shifted into negative stems have zero image for degree reasons. The two instances in the replay are \((j,k)=(20,4)\) for \(g\) and \((2,1)\) for \(\widetilde\eta\). The stable product tests use width 12 and the unstable comparison uses width 14. Dropping higher-degree equations only enlarges the family tested.
