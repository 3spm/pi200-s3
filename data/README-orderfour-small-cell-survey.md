# Small-cell search for the degree-200 order-four detector

**754 candidate pairs remain.** This is a search for an alternative
to extending over the full real projective skeleton. It uses the
same detection criterion: an actual composite with leading mask
2 in \(U(200,12)\) would give an order-four element, excluding
all 54 pairs with \(b=0\).

Take a source with two or three distinct mod-two cells in degrees
102 through 200, and a cohomologically zero attachment of a
degree-201 cell. Enumerate the Steenrod operations on this cellular
module by specifying its power-of-two squares, reducing the
decomposable squares by Adem relations and checking all remaining
Adem relations. For each module check the primary filtration-11
cocycle equations on the source and evaluate the final attachment.

In both sizes **no configuration passes** once the stable Hopf
invariant one restriction is imposed on every consecutive pair
of cells, including the apex. Such a pair is itself a two-cell
subquotient. Its nonzero adjacent square must have index \(1,2,4\)
or \(8\), where index 1 is the degree-two Bockstein case.
With that condition removed, the two-cell sources have one
formal shape: cells 153 and 185 with apex 201, requiring both
\(Sq^{32}\) and \(Sq^{16}\) on consecutive pairs. This is not
realizable as that three-cell cone.

## A larger candidate and the actual lifting problem

A formal source with cells \(153,154,184,185,186\) and apex 201
does pass. Use the positive squares
\[
 153\to154,\quad185\to186,\quad153\to185,\quad154\to186,\quad
 153\to186,\quad185\to201,\quad153\to201,
\]
each indexed by the degree difference. The cochain supported at
degree 153 with decimal mask 6 is a primary cocycle and gives
exactly mask 2 after the attachment. **This does not establish
that the source or its apex attachment is realizable, or that
the cochain is a map to \(S^3\).**

There is a concrete partial geometric model. Start with the
Moore space \(P_{153}\), and let \(w:S^{184}\to P_{153}\) be a
stable Moore coextension of \(\theta_4\). Write \(i\) for bottom
inclusion. In
\[
 Q=P_{153}\cup_{i\theta_4}e^{184}
\]
the image of \(w\) is killed by two: the Moore identity gives
\(2w=i\eta\theta_4\), which factors through the killed attachment
after commuting the two stable factors. A map
\(P_{184}\to Q\) extending this image therefore exists. Its
cofiber has the five indicated source cell degrees and quotient
\(P_{185}\) after collapsing \(Q\). This constructs a partial
source model, not the required degree-201 attachment.

Indeed a proposed final attachment via a Moore coextension of
\(\sigma^2\) has a nontrivial Toda-bracket test after projection
to the original top sphere. Replacing \(\sigma^2\) with
\(\sigma^2+\kappa\) does not by itself prove the needed null:
[Isaksen–Wang–Xu, Lemma 6.10](https://par.nsf.gov/servlets/purl/10420005#page=62)
corrects the older strict-zero claim for
\(\langle\theta_4,2,\sigma^2+\kappa\rangle\).
The filtered left map and the actual apex are both still open.

One possible repair of the projection test adds a cell in degree
156 using a Moore coextension of \(\eta\) into \(P_{153}\).
Collapsing the bottom 153-cell then makes the old projection
extend to the \(\eta\)-cone on the 154-cell. This kills the
\(\eta\kappa^2\) alternative on that projection, if it is the
representative obtained, but it does not kill a residual lift in
the bottom or guarantee the required choices. The six-cell formal
pattern with the extra \(Sq^2:154\to156\) still accepts the same
bottom-mask-6 cochain. This is a next geometric check rather than
an assertion that the larger filtered lift exists.


From the [pinned checkout](https://github.com/3spm/pi200-s3/tree/13a79fb),
run the script in this folder with argument 2, 3, or --candidate.
The first two check the small-domain exclusions and the last
checks the explicit formal cochain.
