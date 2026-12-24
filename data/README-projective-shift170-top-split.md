# A two-cell test for a permanent source in degree 201

**754 candidate pairs remain.** This test concerns the degree-201 source
of possible differentials into degree 200. It is separate from the
order-four test on the 169-fold suspension.

Work 2-locally. Let \(X=\Sigma^{170}(\mathbb CP^{15}/\mathbb CP^{12})\).
Its cells have degrees 196, 198, and 200. The two bottom cells form
\(B=S^{196}\cup_\eta e^{198}\): \(Sq^2\) on the bottom has coefficient
\(\binom{13}{1}=1\bmod 2\). The 200-cell splits off, relative to \(B\).

To prove the splitting, desuspend by 196 and write the last attaching
map as \(\alpha:S^3\to C\eta\). The stable cofiber sequence gives
\(\pi_3(C\eta)=\mathbb Z/4\), represented by bottom inclusion of
\(k\nu\). Indeed postcomposition with \(\eta\) sends \(\eta^2\) to
\(4\nu\), and the next map \(\pi_1^S\to\pi_2^S\) sends \(\eta\)
to \(\eta^2\) and is injective at two. Thus \(\alpha=i\,k\nu\).
There is a map from the cone on \(k\nu\) to the desuspended \(X\),
of degree one on the bottom and top cells.

The stunted complex projective space is the Thom space of thirteen
copies of the tautological line (or its dual, with sign conventions)
over \(\mathbb CP^2\). Put \(t=c_1(L)\). After the even suspension,
the complex Thom class has normalized Chern character
\[
 u\left(\frac{1-e^{-t}}{t}\right)^{13}
   = u\left(1-\frac{13}{2}t+\frac{65}{3}t^2\right).
\]
In particular its top coefficient is 2-locally integral. Pull it back
to \(C(k\nu)\). On \(C(\nu)\), the reduced quaternionic tautological
line has normalized character \(v+v^2/12\), up to orientation signs.
The map \(C(k\nu)\to C(\nu)\) multiplies the top coefficient by \(k\).
These two classes on \(C(k\nu)\) have the same bottom degree, so their
top coefficients differ by a 2-local integer: the difference comes
from the top sphere in complex K-theory. Hence \(k/12\) is 2-locally
integral, giving \(k=0\bmod 4\). Freudenthal puts the original attachment
in the stable range, proving the splitting for the suspended spaces.

## What a map on the two-cell complex would prove

Suppose there is an actual filtration-11 map \(B\to S^3_{(2)}\)
with nonzero bottom symbol \(U(196,11)[1]\). The splitting extends it
to \(X\), without changing the bottom symbol. Take the attachment
of the next complex projective cell (degree 202) in
\(\Sigma^{170}(\mathbb CP^{16}/\mathbb CP^{12})\). In the project's
filtered comparison, composition with this attachment has symbol 2
in \(U(201,12)\). The primary test is exactly the 196 coordinate;
it is independent of the possible filtration-11 symbol on the
200-cell. There are no incoming sources into this row from earlier
filtrations. Consequently that symbol would be permanent, forcing
both displayed third coefficients \(p_{2384},p_{2388}\) to vanish
(they land on independent masks 40 and 256 in the third-page target).

This does **not** produce the required map on \(B\). In particular,
a zero primary \(\eta\)-product on the bottom symbol is not an actual
nullhomotopy or an Adams-filtration-preserving extension.

Run `python3 -B /absolute/path/to/replay-projective-shift170-top-split.py` from the [pinned full-source tree](https://github.com/3spm/pi200-s3/tree/13a79fb).
The replay checks the rational arithmetic, the primary attachment
functional, and the ordinary third-page coefficient test.
