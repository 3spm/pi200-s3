# Grade 18 and the 22 candidate pairs

The current list still has **22 pairs**. The shortest test I would try next is whether the initial class \(U_3(186,12)[1]\) extends through grade 16 on the **relative** interval starting at 12. A yes would exclude six pairs, including \((25,4)\). This note gives a reduction and checks the earlier differential on two lifts. It leaves the decisive parity open.

Everything below assumes the hypotheses and mask conventions of [pi200-s3 at b2c61dc](https://github.com/3spm/pi200-s3/tree/b2c61dcc28d97ffba56cc5770a38c1502d3af753). All arithmetic on masks and coefficients is over the binary field. In ordinary groups a bracket is a mask in the indicated basis. In a test it selects one bit.

## Why this test

The repository's [eight incoming tests](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/B.md#1-decide-whether-the-line-at-18-is-hit) include \(A_2,A_3\) on \(Z_{14}[2],Z_{14}[4]\). The two representatives lift through 17. Their obstructions at 18 can only be on \(X_{18}[8]\). Thus the sum, on \(Z_{14}[6]\), reads \(A_2+A_3\). Define

\[
 \beta=1+A_2+A_3.
\]

If \(\beta=0\), at least one column is nonzero. The [incoming-rank formula](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/60-grade18/README.md#the-incoming-ranks) then gives \(i_{18}=1\). Filtering all 120 witnesses by this condition leaves 48 witnesses for 16 distinct pairs. The six removed pairs would be

\[
 (25,3),\quad(25,4),\quad(27,3),\quad(28,3),\quad(30,2),\quad(32,1).
\]

If \(\beta=1\), these two columns agree. They could both be zero or both be one. This test by itself removes no pair in that case.

## The calculation on five layers

Use the ordinary signed diagram of [a28T14.py](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/a28T14.py) with the same placements and basis changes. Abbreviate the groups in degrees 186 and 185 by \(C_s\) and \(L_s\). Start with \(C_{12}[a+2b+4c+8e]\), where \(a,b,c,e\) are bits. Write \(r,z\) for the coefficients on \(C_{13}[1],C_{13}[4]\). Put \(q=D(C_{12}[1],L_{15}[16])\) and \(g=1+A_3\).

The checker projects all possible ordinary inputs through grade 15 onto all obstruction cells through 16, with one removable output set aside. Its only potentially nonzero rows are

| Output | Reading |
|---|---|
| \(L_{15}[16]\) | \(qa+e+z\) |
| \(L_{16}[2]\) | \(\beta a+gb+r\) |
| \(L_{16}[4]\) | \(e+r\) |
| \(L_{16}[16]\) | \(qa+r+z\) |

The contributing inputs form an antichain, as do the reached outputs. All intervals between them are direct. By the [common projection argument](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/42-two-obstructions/README.md#why-the-tests-apply-to-a-lift), the same corrections apply in all four rows. The separate output \(L_{16}[8]\) can be cleared last by adding \(C_{14}[1]\), which has second image 8 and misses every other listed test. No scalar value is assigned to an interval that has intermediate cells.

The first and third rows force \(z=qa+e\) and \(r=e\). The last r
ow then vanishes. Consequently the exact condition for extension through 16 is

\[
 \boxed{\beta a+gb+e=0.}
\]

In particular mask 1 extends exactly when \(\beta=0\). Mask 2 extends exactly when \(g=0\), the individual fourth-differential test of [§73](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/73-doubles/README.md#an-earlier-conditional-exclusion). If \((25,4)\) occurs, its only witness has \(i_{18}=0\). This forces \(A_2=A_3=0\), and the possible initial masks on these five layers must be precisely \(0,3,4,7,9,10,13,14\).

## A concrete calculation to prioritize

In this specific normalized signed system the checker identifies \(\beta\) with the sum of six entries of the secondary matrix \(V\). The first two columns give source and target in the order (absolute degree, filtration, mask). The last column is the zero-based Milnor index in the indicated operation degree.

| Source | Target | Operation degree | Index |
|---|---|---:|---:|
| (200,11,1) | (200,13,1) | 1 | 0 |
| (196,11,1) | (200,13,1) | 5 | 0 |
| (196,13,1) | (201,15,2) | 6 | 2 |
| (199,14,32) | (204,16,16) | 6 | 2 |
| (190,13,2) | (197,15,4) | 8 | 2 |
| (190,13,2) | (198,15,1) | 9 | 1 |

In the saved computation the two reduced rows have 34 and 35 terms. They have 31 terms in common. Those cancel in pairs, leaving the constant one and six secondary terms in the sum of the original rows. This is why I would test their sum first. The six coordinates are still unresolved in the saved calculation. Their number is a measure of the size of the expression, not an estimate of the work needed to prove its value.

The next calculation should test the hypothesis that this sum is one. Add the hypothesis to the ordinary secondary equations, retain the original normalization on the overlap, and seek a contradiction from additional valid equations. Any claimed contradiction must also certify that the normalization extends. If both values remain possible, recheck the relative lift by an independent comparison. Free coefficient names from different runs cannot be identified. The [grade-30 alternative](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/75-h/z23short.md) would leave 12 pairs if its bit is one. The five formulations there all express the same unresolved value.

## Independent progress on the six-sphere

Both [primary preimages](https://github.com/3spm/pi200-s3/blob/b2c61dcc28d97ffba56cc5770a38c1502d3af753/math/76-grade18/six.md) in \(U_6(164,9)\), masks 4 and 28, reach page three. A signed calculation without any differential chart checks 669 primary columns and 9,724 arrows. It gives \(d_2[4]=0\) and \(d_2[24]\in\langle16,32\rangle\).

Set \(a'=U_6(149,8)[1]\), \(b'=U_6(133,8)[6]\). The primary products give \([24]=a'h_4+b'h_5\). Using the same desuspended composition rule and Adams formula as in §76,

\[
 d_2[24]=(d_2a')h_4+(d_2b')h_5+a'h_0h_3^2+b'h_0h_4^2.
\]

The last two terms give 0 and 64. The first two have columns \((896,0,512,0,576,64)\) and \((256,896,512,0,256,768)\). All terms lie in \(\langle64,128,256,512\rangle\), disjoint from the signed bound. Hence \(d_2[24]=0\), and linearity gives the result for \([28]=[4]+[24]\). A follow-up calculation through filtration 12 left unresolved entries in the third differential. Neither lift has been shown to reach page four.

## Reproduction

Use Python with assertions, a C++20 compiler and the linked repository checkout. From the unpacked checks directory run

```sh
python3 -B count.py /path/to/pi200-s3
python3 -B six/verify.py /path/to/pi200-s3
python3 -B check186.py /path/to/pi200-s3
```

The count reads the repository enumerator and independently checks the set against allowed.csv. The six-sphere check uses the bundled compact resolution. Its optional flag `--build /path/to/unpacked-archive` regenerates that resolution using §76, which is much slower. The last command regenerates the signed system from the repository and can take substantial time and memory. I verified the degree-186 assertions with the original C++ operations on the saved full-width system. The saved system is omitted from this small packet. I also ran the six-sphere verification with the original signed driver and checked the conditional counts.
