# Joint ranks for partial halves, 15 December 2026

Use the hypotheses of [partial lifts](longer.md) and [the jump calculation](jumps.md), including the actual filtered comparisons on finite sources, signed tracks, exponent, convergence and chart inputs. The new inequalities **without any additional later-page cap** are
\[
 J_3\le18,\qquad J_3+J_4\le24,\qquad b+D_5\le47,\qquad b+2D_5\le70.
\]
Previously the respective caps were 20, 25, 48 and 71. The last new one follows by adding \(D_5\le23\). Here \(m_{s,t}\) counts independent actual doubles with initial and final filtrations \(s,t\), \(D_d=\sum_{t-s\ge d}m_{s,t}\), \(J_d=D_d-D_{d+1}\) and \(c_t=\sum_s m_{s,t}\). The absolute ceiling on \(b\) remains 25.

## The remaining ranks

Use \(X_s=U(200,s),Y_s=U(199,s),Z_s=U(201,s)\). In \(X_t\) let \(B_t\) be the final boundaries and \(C_t\) the raw preimage of the actual double symbols. For the Moore source let \(Q_{t,r}\) be the boundaries through \(d_r\) and \(j\) the pinch. Put
\[
 e_{d,t}=\dim\frac{jC_t+Q_{t,d-1}}{jB_t+Q_{t,d-1}},\qquad
 p_t=c_t-e_{4,t},\quad q_t=c_t-e_{5,t}.
\]
These quotient ranks satisfy \(0\le e_{5,t}\le e_{4,t}\le c_t\). Define
\[
 {\cal E}=\sum_{t\in\{16,17,19,20,21,25,29,32,33,34,37\}}e_{4,t}
             +\sum_{t\in\{18,22,26,30\}}e_{5,t}.
\]
Then \({\cal E}\le E_4\) and
\[
 \boxed{b\le16+{\cal E}},\quad 3b\le66+{\cal E},\quad
 3b-a\le61+{\cal E},\qquad
 (D_3,D_4,D_5,D_6,D_7,D_8)\le(14,12,10,7,5,4)+{\cal E}
\]
componentwise. Also \(a+3b\le77+\sum e_{d,t}\) using only the eight terms of \({\cal E}\) at \(19,20,25,29,30,32,34,37\). At 32 and 33 one can replace \(e_{4,32}+e_{4,33}\) by \(1+e_{5,33}\) in the first boxed estimate. No rank in these sums has been set to zero. The [table](../../outputs/Pi200-rankcuts.csv) intersects the displayed and other certified mixed inequalities with the previous integer region for each hypothetical upper bound on \({\cal E}\).

For a smaller test let \(P\) consist of the seven terms of \({\cal E}\) at \(19,20,25,29,30,34,37\). Then \(3b\le70+\sum P\). A sum of at most two on this set suffices for \(b\le24\). The [global rank table](../../outputs/Pi200-rankcuts-global.csv) uses no estimate for this sum.

Here is a direct count for the 16. Targets 14 and 15 contribute at most two together. After removing the indicated quotient ranks, 16 through 20 contribute at most \(2+2+3+2+1\), the pair 21 and 22 at most one, 23 at most one and 24 plus 26 at most two. All remaining targets contribute zero. The claims at 16,25,32,34,37 are the [previous Moore calculation](jumps.md). At 18 the [cutoff at 14](../fiber/v14.md) applies even to \(q_{18}\).

## The interval rule

Write \(P[i,t]\) for the layers from \(i\) through \(t\). For a class counted by \(c_t-e_{d,t}\), subtract an ordinary final boundary so its pinch lies in \(Q_{t,d-1}\). The terminal class has zero pinch on \(P[t-d+1,t]\), hence is twice a class there by Moore exactness. Call such a class a partial half. It need only exist through \(t\). Conversely, when an interval double is zero below \(t\) in that interval, its terminal symbol pinches to a boundary from that cutoff. We may change its terminal symbol by ordinary final boundaries when passing to absolute classes. A double zero only after absolute projection might have a nonzero earlier relative symbol. The proof below either charges that symbol or removes it.

Use \(H_s,T_s\) for primary and first hidden doubling. For \(t=17,19,21,22,23,26\) a half beginning at \(s=t-3\) has relative double zero through \(t-1\). This follows from \(H_s,H_{s+1}\) and \(T_s\) on the second cycles. For 17 use [the cutoff computation](../fiber/v14.md), and at \(s=18\) the only exceptional unit 4 fails \(d_2\). At 33 first remove bit 16 at 30 by subtracting the ordinary third connecting representative from \(Z_{27}[8]\), zero absolutely. Its remaining bits avoid 8, whose second differential is nonzero. On the remaining second cycles \(T_{30}=0\) and \(H_{30}=H_{31}=0\). Thus for these seven targets
\[
               e_{4,t}\le\sum_{s\le t-4}m_{s,t}.
\]
Indeed the subspace coming from halves starting at or after \(t-3\) is in the kernel defining \(p_t\). The same leading-boundary removal works for a partial half whenever only its absolute double has to be preserved. First boundaries are removed by exponent-two connecting images.

## Two pairs of adjacent targets

The [matrix check](cutentries.py) uses Moore masks with the top in the low bits. The additional comparison equations in [blocks.py](blocks.py) are filtered naturality on the cofibers of \(2,\eta,\nu,\sigma\). The primary comparison acts on each cell by its scalar matrix and from bottom to top by the coefficient dual to the attaching \(Sq^k\), for \(k=1,2,4,8\). The routine restricts to common cycles where the nonconstant source matrices vanish. It tests only functionals killing the enlarged target ambiguities and the nonconstant target images. Thus the equations hold uniformly over the parameter family.

**19 and 20.** The [filtration-20 calculation](four20.md) gives \(p_{19}\le2,\ p_{20}\le y_{20}\) as well as the fourth-page estimates used in the program. In its notation \(y_{20}\le1\). In particular \(m_{17,20}\le i_{19}+y_{20}\). For an actual half starting at 17 with double zero absolutely before 20, the relative symbol at 19 is in \(\langle4,8\rangle\) and projects to zero, costing at most \(i_{19}\). In its kernel the relative terminal class contributes at most \(p_{20}\).

A second bound is
\[
                   m_{17,19}+m_{17,20}\le2.
\]
Take actual halves starting at 17, counting their absolute doubles through 20. The relative symbol at 19 belongs to \(\langle4,8\rangle\) by the Moore second kernel. Pass to the kernel of its bit 4 at cost at most one. If a remaining symbol is 8, subtract a correction starting with \(X_{18}[4]\) **only through 19**, where it exists and has primary double 8. This permits a Moore extension through 19. Its obstruction at 20 has bottom bit 1 (Moore bit 16) since \(d_2X_{18}[4]=1\) and the original half extends. There are no Moore second boundaries at 20. Of the third columns from 17 only column 8 can supply that bit. If this happens, every pure hit at 20 must omit column 8. The other columns are an ordinary top boundary and a possible bottom 64, so the kernel of the relative 8 contributes no further absolute double. If no relative 8 occurs, the same single column gives at most one pure direction modulo ordinary boundaries. This proves the bound in both cases without extending the correction past 19.

**21 and 22.** The only possible nonzero Moore third column at 18 is mask 512, with bottom 2, and the second boundary space at 21 is zero. Thus \(p_{21}\le1\). We claim
\[
                p_{21}+q_{22}\le1,\qquad m_{18,21}+m_{18,22}\le1 .
\]
If \(i_{22}>0\), the entire row at 22 is lost. Otherwise the three inputs \(1,4,8\) of \(Z_{18}\) last through 22. Their second and third differentials vanish, and the paid incoming at 22 is already a third from \(Z_{19}[1]\) with value 4. The \(R\)-images at 18 are \(17,24,16\), spanning \(1,8,16\). By [equation (1)](longer.md) their absolute doubles through 22 lie in \(RZ_{22}=\langle4\rangle\), hence vanish. A residual half starting at 19 has zero relative double through 21 and can contribute at 22 only to \(p_{22}=0\) if its absolute image is an actual double. Since the second cycles at 18 span \(1,2,8,16\), this leaves at most one direction for the second estimate. If \(p_{21}=1\), column 512 is nonzero, so a partial half counted by \(q_{22}\), extending over the Moore source through 21, has zero bit 2 at 18. The three normalizations remove its entire initial symbol. This gives \(q_{22}=0\). If \(p_{21}=0\) use \(c_{22}\le1\).

## The other intervals

* At 17 the Moore columns and second boundaries in [cutentries.py](cutentries.py) have pure span contained in \(\langle10,4,34,64\rangle\). The two paid ordinary lines lie in this space, giving \(p_{17}\le2\). The separate [obstruction test](early17.md) supplies the stronger simultaneous charges used for \(b+D_5\). [The two-branch check](cut17check.py) uses just the original third system, the filtered \(R\) comparison and three Moore operations. For the third operation extend the [lift \(\alpha:S^{15}\to M\)](../hsigma/early.md) across \(\Sigma^{15}M\), possible since \(2\,1_M=i\eta p\) and \(\eta\sigma^2=0\) as in [the stable calculation](../../lower_20261215/literature/keta.md). Its restriction is \(\alpha\), and its projection is an extension of \(\sigma^2\), with the same filtration-one detection as the dual lift. Thus both diagonal coefficients are dual to \(\xi_1^{16}\). The cross coefficient has reduced coproduct \(\xi_1\otimes\xi_1^{16}+\xi_1^{16}\otimes\xi_1\), forced by the two \(Sq^1\) cell attachments. This gives \(\xi_1^{17}\) since there is no primitive in degree 17.
* At 26, 29 and 30 use the [partial Moore lifts](band26.md). They give \(q_{26}\le1,\ p_{29}=q_{30}=0\) and \(m_{26,29}+m_{26,30}\le1\). The possible line for \(q_{26}\) is 4. If \(z_{24}=0\), the [linked cycle](../../bockstein_20261214/nonlinear_agent/linked.md) realizes that line as a double from 24 if it is nonzero modulo boundaries. No later half can reach it. Thus \(q_{26}\le m_{24,26}+z_{24}\) and \(c_{24}+q_{26}\le2\).
* At 33 the [third obstruction argument](tail33.md) gives \(p_{33}=0\). The following extension handles the next page.

## Sharing one place between 32 and 33

We claim \(q_{33}\le i_{32}\), hence \(c_{32}+q_{33}\le1\). It suffices to consider \(i_{32}=0,\ c_{33}>0\). A partial half for \(q_{33}\) starts at 29, and its relative double is zero through 32. The possible third cycles are \(4,8,16\), since 2 supports a nonzero third. Primary doubling excludes 4 and the ordinary second boundary removes 8.

The input \(Z_{28}[2]\) is a second and third cycle. Its second boundary space is the line 3, so it has the same third class as 1. It lifts through 33. An outgoing fourth would cost an extra place at 32, and an outgoing fifth would cost the last place at 33, whose paid ranks are already second and fourth. Its primary \(R\) is zero. The [four signed rows](cut33hidden.json) give its next \(R\) value 16 modulo \(1,8\). The [check](cut33hidden.py) uses the [signed mixed formula](../../bockstein_20261214/R_secondary.md) with the ungauged primary export extended through these rows. Each test kills the full next primary, the input is a unit and there is no carry. Bit 1 is excluded by the second differential and 8 is an ordinary boundary. Thus \(R\) provides the needed partial representative at 29.

Subtract this representative after removing initial first boundaries. By equation (1) its absolute double through 33 is terminal in \(RZ_{33}=\langle4,64\rangle\). Normalize the residual at 30 as above, obtaining a relative terminal double \(v\) at 33 whose pinch lies in \(Q_{33,3}\). This \(v\) need not be a final cycle. However every second boundary and every third column there has Moore bit 256 zero, and \(j\) reads ordinary bit 4 on that bit. Thus \(v\) has bit 4 zero. The actual terminal symbol and every ordinary boundary have bit 4 zero as well by \(d_2\). Consequently the terminal correction from \(R\) can only be 64 modulo ordinary boundaries, itself a second boundary. Now \(v\) represents the original actual symbol modulo boundaries and \(p_{33}=0\) applies.

## Computation

[rankcuts.py](rankcuts.py) combines these inequalities with [the previous rows](longer.py) and [the interval inequalities](jumpflow.py). [The saved certificates](rankcuts.json) are nonnegative integer combinations. The program subtracts the requested objective times its denominator, verifies every residual coefficient is nonnegative and rounds down only at the end. In particular the exact integer numerators give \(J_3\le18,\ 3(J_3+J_4)\le74,\ 3(b+D_5)\le143\). The separate class above 37 adds one to \(a\) in the mixed objectives. Run the following commands from this directory.

~~~sh
python3 -B rankcuts.py
python3 -B cutentries.py
python3 -B cut17check.py 0
python3 -B cut17check.py 1
python3 -B early17.py
python3 -B band26base.py
python3 -B band26.py
python3 -B tail33check.py
python3 -B cut33hidden.py
~~~

The first command checks the rank certificates and table using standard Python. The matrix commands use the existing project inputs. Add the option --generate to rankcuts.py for the optional C++ search and to cut33hidden.py to find the signed rows again.
