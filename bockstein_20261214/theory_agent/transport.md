# Rank transport in a system of filtered exact couples

This note gives a general result and a numerical application. It uses only linear algebra and exact couples once the filtered maps are supplied. The hypotheses for the application are those of [split_rank.md](split_rank.md), including the two possible levels of \(R\) comparison. The mod-two Moore source calculation and the filtered action of the Hopf coextension are needed in both branches. Run `python3 -B theory_agent/transport.py` in the parent directory. Under the primary hypotheses the resulting bound is **\(b\le30\)**. The signed mixed comparison gives **\(b\le29\)**.

## Theorem

Consider a family of exact couples over a field on pages \(q\) and higher. Allow finite length abutments over a local ring with residue field the given field. Assume convergence, so raw final cycles are symbols of actual lifts and raw final boundaries are precisely the symbols representing zero. Write \(V_s\) for source groups of possible incoming arrows to groups \(W_t\), all taken at page \(q\). The possible arrow from \(s\) to \(t\) is \(d_{t-s}\) for \(t-s\ge q\). Fix a finite set of targets \(t\), linear tests \(P_t:W_t\to T_t\), and candidate maps \(A_t:Y_t\to W_t\) at this same page induced by filtered maps. Require the candidate maps to take raw final cycles to raw final cycles and boundaries to boundaries. Write \(z_t\) for an upper bound on the loss of rank of \(P_tA_t\) when restricted to raw final cycles. One can take the total outgoing rank from \(Y_t\). Noncycles already distinguished in \(\ker(P_tA_t)\) can be subtracted.

Let \(B_{t,r-1}\subset W_t\) denote the raw boundaries at pages \(q,\ldots,r-1\). Exclude the edge \(s\to t\) whenever one can prove
\[
  P_t B_{t,r}=P_t B_{t,r-1},\qquad r=t-s.
\]
One sufficient certificate is a map of spectral sequences \(C\), with fixed shifts, killing all page-\(r\) source symbols. If the target test factors through \(C_q\) followed by functionals vanishing on the receiving boundaries through page \(r-1\), the edge is excluded by naturality. More generally one can use a matrix of maps and quotient out the images of their source differentials. A rank upper bound for the possible increment of \(\dim P_t B_{t,r}\) serves as an edge capacity.

Assign capacity \(c_s\) to each source, bounding its total outgoing rank through nonexcluded edges to these targets. In particular subtract the dimension of any known subspace of raw final cycles from \(\dim V_s\), then subtract earlier outgoing ranks elsewhere. Known raw final cycles can come from images of other candidate maps. Their dimension need only be bounded on the raw page, even when subsequently killed. Assign capacity \(\dim T_t\) to a target, or a better upper bound on the final tested boundary rank. Let \(H\) be the maximum flow from sources to targets with just these capacities and the permitted edges. Then
\[
 \sum_t \operatorname{rank}\big(Y_t^\infty\longrightarrow W_t^\infty\big)
 \ \ge\ \sum_t(\operatorname{rank} P_t A_t-z_t)-H .
\]
The arrows on the left are the maps induced on the associated graded groups. This also bounds the rank of the combined abutment map when the images have distinct target filtrations.

**Proof.** The actual dimensions
\[
 e_{st}=\dim P_tB_{t,t-s}-\dim P_tB_{t,t-s-1}
\]
give a feasible integral flow. At a fixed source the ranks of successive outgoing maps sum to the codimension of its raw final cycles, by telescoping the page kernels. At a fixed target the displayed increments telescope to precisely the final tested boundary rank. The loss when passing from the tested candidate image on raw final cycles to the final quotient is at most this rank, since the map to \(T_t/P_t B_{t,\infty}\) factors through the final quotient. The result follows by summation.

The theorem allows capacities and \(z_t\) to depend on the same uncomputed losses. One can keep these losses as unknowns throughout the inequalities. For multiple interacting actions one may use a stacked map, so a single restricted input costs at most one rank across all components. For a target test of dimension greater than one, splitting its coordinates into independent target vertices can count the same incoming symbol twice. Use the projected subspace dimension instead.

## The ordinary losses in the application

Use \(X=\pi_{200}S^3_{(2)}\), \(L=a+2b\), \(G=a+b\), and the length cap 67. Let \(I_s\) be the outgoing rank in the **ordinary 201-stem** at filtration \(s\), minus the following paid counts. For \(s=12,13,14,15,16\) they are \(0,0,2,1,0\). Put
\[
 I=I_{12}+I_{13}+I_{14}+I_{15}+I_{16},\qquad O=67-L-I .
\]
All \(I_s\) are nonnegative. The two at 14 are the second differential on mask 16 and the third differential on mask 8. The one at 15 is the second differential on mask 1. These give exactly the paid incoming dimensions at 16 and 17. Every other paid incoming rank in the ordinary length cap uses a source at filtration above 16. This includes the 21–22 allocation from 19, the third differential links and the short incoming tests at 27 through 36 in [split_rank.md](split_rank.md). The high-cut argument of that note applies verbatim to the endpoint \(U_{16}\) instead of \(U_{14}\), since the cone sources used there start at 32 or later. Hence every additional incoming arrow from these five source filtrations is charged once even if its target is at 37 or higher. Thus \(O\ge0\), and \(O\) includes all extra ordinary outgoing losses in the 200-stem and every extra prefix length loss other than the incoming arrows already counted in \(I\).

## Moore-source tests and the order-two rank

Let \(M(n,s)\) denote the Adams calculation with a mod-two Moore **source** of bottom dimension \(n\). Write \(j:U(n,s)\to M(n-1,s)\) for top-cell collapse on the source. On homotopy its kernel is the doubles. The Hopf coextension \(C:M(n,s)\to U(n+2,s+1)\) is induced by the stable coextension of \(\eta\) over the mod-two Moore source. Only naturality through \(d_3\) is used. Write \(V_s=M(200,s)\), \(W_t=M(199,t)\). The code verifies these facts in the common minimal coordinates.

* At filtration 15, \(R_{201,15}(2)=40\) and \(j(40)=10240\). Test with its bit of weight 2048. The entire incoming \(d_2\) from \(V_{13}\) vanishes.
* At filtration 16, \(R_{201,16}(1)=1\) and \(j(1)=128\). Test with the weight-4 coordinate of \(C\) on \(W_{16}\). On \(jU(200,16)\) this reads exactly the weight-1 input coordinate. The \(d_2\) image from \(V_{14}\) spans 512 and is killed by this test. The coextension on \(V_{13}\) is identically zero. On the target \(U(201,17)\) of the coextension there is no incoming \(d_2\) from \(U(202,15)\). Thus every \(d_3\) from \(V_{13}\) into \(W_{16}\) is killed by the same test, with no ambiguity from second boundaries.

* By the low vanishing assumptions \(V_s=0\) below filtration 11. The single generator at 11 is a noncycle by \(d_2\). The shared source \(V_{12}\) has dimension four. Its \(d_2\) has rank at least one by the row \((1,1,0,0)\). The top map \(j:U(201,12)\to V_{12}\) has columns 4 and 8 and hence is injective on raw symbols. Its images of raw final cycles have dimension \(2-I_{12}\), even if they are incoming boundaries. Consequently the remaining outgoing rank of \(V_{12}\) after page two is at most \(1+I_{12}\).

Apply the theorem with candidate maps \(jR_{201,t}\) at 15 and 16. The tested primary ranks are each one. Restricting to ordinary raw final cycles costs at most \(I_{15}+I_{16}\), since the chosen input 2 at 15 is a second cycle and the whole input at 16 consists of second cycles. The only nonexcluded edges for the two tests are \(d_3\) and \(d_4\) from the same \(V_{12}\). The permitted flow is at most \(1+I_{12}\). Therefore the combined map on the two associated graded groups has rank at least
\[
  2-I_{15}-I_{16}-(1+I_{12}).
\]
The actual \(R\)-images are killed by 2. A surviving test rules out membership of the \(R\)-image in \(2X+F^{t+1}X\), since the filtered map \(j\) kills \(2X\). This ensures independence after adjoining the four directions at 13–14 of [split_rank.md](split_rank.md) and the high split class. In particular
\[
 a=\dim X[2]/2X\ \ge\ 6-I .
\]

## A second use of the same cut for the generator rank

The prefix 12 through 16 has length allowance \(2+6+6+8+3=25\). Modulo \(F^{17}\), doubles contributed by the quotient \(X/F^{13}X\) add at most two dimensions beyond the doubles of \(F^{13}X\). The latter have no symbols below 15, and at 15 their symbols lie in the line 256 by the first hidden doubling from 13 and the primary doubling from 14.

Take \(x\in F^{13}X\) with \(2x\in F^{16}X\). Lift it to the tower starting at filtration 13. The double of this lift need not itself start at 16 in this truncated tower. To apply the test one must account for that discrepancy. A representative at 16 differs from the doubled lift at 13 by an element killed on projection from stage 13 to the initial group. A correction is needed if that difference has a leading symbol before 16. The next paragraph gives a count that avoids assuming such a relative lift.

Do the whole calculation of the latter doubles in \(A=\pi_{200}T_{13}/\operatorname{im}\pi_{200}T_{17}\), where \(T_s\) denotes the covering tower at absolute spherical filtration \(s\). This group maps onto \(F^{13}X/F^{17}X\), so it suffices to bound \(2A\). At the first retained filtration, the omitted primary boundaries give extra raw directions before minimalization. They are images of the preceding GEM in \(\pi_{200}T_{13}\), and hence have exponent two. More explicitly, a leading symbol at 13 can be represented by the chosen minimal cycle up to such a boundary, which can be removed by subtracting the corresponding connecting lift without changing the double. Thus the primary and first hidden calculations used at 13 and 14 bound the image of \(2A\) through 15 by the same single dimension. No actual lift representing a prescribed double of \(X\) in filtration 16 has been assumed.

Now each element **of \(2A\)** in filtration 16 has symbol \(v\) with \(jv\) a boundary in the Moore tower already starting at 13, since collapse kills a double on that stage itself. The only possible positive-page incoming boundaries on the minimal symbols are the second from 14 and third from 13. Equivalently use the exact-couple description of kernel symbols in [split_rank.md](split_rank.md) to avoid any ambiguity about the first truncated layer. Both are killed by the coextension test above. Thus \(v\) has weight-1 coordinate zero. Of the four coordinates in \(U(200,16)\) only three remain, and the paid ordinary second boundary 4 is already present at this cutoff and belongs to that three-space. There are at most two independent dimensions here. Hence
\[
 \ell(2A)\le 1+2,\qquad
 \ell\big(2(X/F^{17}X)\big)\le2+1+2=5 .
\]

The prefix therefore supplies at least 20 generators before extra losses. The [other generator tests](rank_bound.md) start at 17 and their accounting is unchanged. A prefix loss caused by \(I\) costs at most one, including a possible arrow from 12 into 14 or 15 and one from 13 into 16. All other extra losses cost at most two as before. This gives
\[
 G\ge G_0-I-2O,\qquad
 G_0=20+1+17-2=36
\]
with three further tests giving \(G_0=39\) for the signed mixed comparison.

Combining \(L=67-I-O\), \(a\ge6-I\), and \(G\ge G_0-I-2O\) yields
\[
 2b+O\le61,\qquad 3b=2L-G-a\le134-G_0-6.
\]
Thus the primary and mixed ceilings on \(b\) are respectively 30 and 29. The lower bound on \(a\) at the maximum length is six. There is no unconditional increase in its individual lower bound. See [transport.json](transport.json) for integer possibilities at the two ceilings.

