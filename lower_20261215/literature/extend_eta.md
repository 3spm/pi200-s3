# The degree-65 solution can also be annihilated by η

In [the degree-65 lifting argument](nu65.md) one can arrange
\[
 y=\nu\theta+\epsilon z,\qquad \nu y=\eta\gamma,
 \qquad \eta y=0,\qquad \gamma\in F^5\pi_{67}S.
\]
The freedom to choose the correction \(z\) suffices. All groups are stable and at two.

Take \(C\eta=S^0\cup_\eta e^2\) and pinch \(p:C\eta\to S^2\). In [Lin’s stable data](https://zenodo.org/records/14875701), the Adams class in \(C\eta\) in stem 67 and filtration 12 with basis index zero is the monomial **18,1,22**. Generator 22 has cell 2 and cell coefficient **40,1**, so this class pinches to **18,1,40,1** on the sphere in stem 65 and filtration 12, namely \(h_5 Pj\). Both classes have level 9000 and no possible unresolved incoming differentials, using [the database conventions](https://arxiv.org/pdf/2412.10876#page=13). Thus there is an actual lift \(\widehat z\in\pi_{67} C\eta\) whose pinch \(z=p\widehat z\) is detected by \(h_5 Pj\). The exact cofiber sequence gives \(\eta z=0\).

This choice still corrects the original discrepancy. For clarity, the three relations in the sphere data are
\[
 h_2 Pj=h_0 d_0 i,\qquad
 d_0 i h_5=h_0 h_2 Mg+h_0^4 x_{68,8},\qquad
 h_0^2 h_2 Mg=0 .
\]
Consequently \(h_2 h_5 Pj=h_0^5 x_{68,8}\), the unique surviving generator from filtration 13 onward in the 68-stem. This also agrees with [Wang’s classical table](https://github.com/pouiyter/morestablestems/blob/280a6c0d9b9d20dabbbf5b32ab807943cb64b123/Adams-classical-Einfty.csv#L235-L258). Hence replacing the former \(z\) by this pinch preserves \(\nu z\) exactly. Finally \(\eta\nu=0\) gives \(\eta y=0\) for either value of \(\epsilon\). In particular, adding the correction leaves the filtration-three symbol unchanged.

Run **python3 -B extend_eta.py** with the included input archive or pass the complete database zip as its argument. The [saved check](extend_eta.json) verifies the pinch, levels, absence of unresolved incoming differentials and the product identities.
