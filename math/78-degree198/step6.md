# Two forced fifth differentials and the source of the mask 12

Use the finite tower and signed hypotheses of the pinned checkout
`b2c61dcc28d97ffba56cc5770a38c1502d3af753`. All cutoffs are inclusive.
Write \(A_s,B_s,C_s,T_s,Y_s\) for ordinary layers in absolute degrees
\(177,178,179,198,199\), respectively. All masks here are original
coordinates. Write \(g\) for the primary action of the stable class
\(\bar\kappa\) of stem 20 and filtration four.

The following two raw tests hold for **every** lift through grade 28.
Each indicated symbol has such a lift.
\[
   [1]d_5(C_{24}[6])=1\quad\text{in }B_{29},\qquad
   [1]d_5(B_{24}[3])=1\quad\text{in }A_{29}.
\]
Here the notation denotes the indicated coordinate of the obstruction,
which vanishes on all shorter incoming images at the target. In particular
both are nonzero on page five. The second source admits a Moore extension
through 28 with bottom exactly \(B_{24}[3]\). No initial symbol in
\(B_{24}\) with primary \(g\)-product \(T_{28}[12]\) lifts through 29.

## The fifth differential in degree 179

The new signed check uses the common placement of
`A_28.md#a28translation`. For the initial units \(C_{24}[2,4]\) each
column vanishes through 27. Their sum has obstruction \(zB_{28}[3]\),
where \(z\) is the scalar from their sum to \(B_{28}[1]\).
The extra input \(C_{25}[1]\) gives precisely \(B_{28}[3]\) and
nothing earlier. Use it with coefficient \(z\). The input units and
reached outputs form separate antichains, and every cross interval is
direct or empty. This gives the lift in the upward closure as in
`math/60-incoming32/README.md`.

On an arbitrary lift with the same symbol, the joint tests on
\(B_{28}[1],B_{29}[1]\) have only those three possible predecessors
in the allowed input degrees, including all corrections from 25 through 28.
Each contributing input has no predecessor among these inputs. The first
row fixes the coefficient at \(C_{25}[1]\) to \(z\). Hence bit 1 of
the obstruction at 29 is unchanged. In particular for zero initial symbol
that bit vanishes.

The primary products on units in increasing bit order are
\[
\begin{array}{c|l}
 C_{24}\longrightarrow Y_{28}&1,2,4,0\\
 B_{29}\longrightarrow T_{33}&1,2,16,8,16\\
 B_{24}\longrightarrow T_{28}&4,8,0,0 .
\end{array}
\]
Apply the four-step connecting product rule of
`math/75-h/right.md#filtration-shift-and-the-last-obstruction` to a lift
of \(C_{24}[6]\) through 28. The product starts with \(Y_{28}[6]\)
and lifts through 32. Its obstruction at 33 is the \(g\)-product of the
original obstruction at 29 for the compatible lift. At each step pull
back the connecting class along the desuspended factor, using the same
null on the initial layer as in the extension by one grade. The iterated
primary action on the obstruction is therefore the one displayed above.
This uses sphere sources with zero first scalar differential. Hidden
higher entries of the product can change the chosen continuation, which
the next test already allows.

The final scalar test in `upper27` of `math/75-h/eta27.hpp`, explained in
`eta27.md#proof-at-the-top`, uses the basis change
\(Y_{28}[4]_{\rm new}=Y_{28}[6]_{\rm old}\). In this basis its column
to \(T_{33}[1]\) is exactly **one**, and every later input through 32
has column zero. Equivalently in original coordinates the row is
\((1+k)[2]+k[4]\), which is one on 6 for either value of \(k\).
The target unit is unchanged. Since the \(g\)-row on \(B_{29}\)
reads bit 1 alone, the first asserted differential follows. In the
lower diagram this proves the identity
\[
 D(C_{24}[6],B_{29}[1])+zD(C_{25}[1],B_{29}[1])=1,
\]
where \(D\) denotes the direct scalar extended linearly on masks.
Dropping the term with \(z\) would require a separate argument.

## Transfer to degree 178

Use the filtered comparison \(R\) of `math/55-joint21/power.md` and
`math/74-theory/power.md`. Its primary rows are
\[
\begin{array}{c|l}
 C_{24}\longrightarrow B_{24}&0,1,2,8\\
 B_{28}\longrightarrow A_{28}&4,4,0,8,0\\
 B_{29}\longrightarrow A_{29}&1,0,10,4,16 .
\end{array}
\]
On page two the bottom of the filtered Moore comparison is \(R\).
Applying the transfer of the Moore lift to \(C_{24}[6]\) through 28
gives a Moore lift through 28 with bottom symbol \(B_{24}[3]\).
There is no first scalar boundary changing that bottom. Passing to page
two and back uses only the image comparisons of §55. An input that
was hit on an earlier page would have a connecting lift over the
whole tail, also sufficient for this transfer.

For all degree-178 inputs in grades 24 through 28 only
\(B_{24}[1,2]\) can precede \(A_{28}[2]\) or \(A_{29}[1]\).
All these intervals are direct or empty, with incomparable inputs
and tests. Thus both tests are independent of all later corrections
and of bits 4 and 8 at grade 24. In particular the latter test
annihilates every shorter incoming image, as needed for naturality
on page five. Apply \(R\) to the degree-179 fifth differential. Its target
row reads precisely \([1]B_{29}\), so the degree-178 test
is also one. If the image of the initial symbol had been an earlier
boundary, it would have a zero obstruction on some lift, contradicting
this nonzero coordinate. This argument uses the morphism on pages and the
independence of the two tested coordinates. It does not identify
signed unknowns across windows.

In fact all of \(B_{24}\) lifts through 28. The initial masks 1 and 2
are the \(R\)-images of \(C_{24}[2,4]\), which separately lift through 27.
Their fourth obstructions have zero bit 2 by the displayed \(R\)-row
on \(B_{28}\) and naturality. For initial masks 4 and 8 that bit is
zero by the direct test. The only other possible obstruction units
through grade 28 in the direct construction are
\(A_{27}[8],A_{28}[8],A_{28}[4]\), cleared independently by
\(B_{25}[1],B_{25}[2],B_{26}[1]\), respectively.
Consequently the bit-1 test of the fifth differential on \(B_{24}\) reads one of the
individual bits 1 and 2. Its value on the sum of the two units is one. The full inverse
image of \(T_{28}[12]\) is \(3+\langle4,8\rangle\), so no element
of that inverse image lifts through 29.

## An explicit lower Moore test

For a direct check in the same lower diagram let \(M(y)\) be the sum of
entries to \(y\) from the two units of \(B_{24}[3]\). These use scalars in
degree 177 and \(Sq^1\) in degree 178. Set
\[
 u=M(A_{27}[8]),\quad v=M(B_{26}[4]),\quad
 f=M(B_{28}[1]),\quad r=M(A_{28}[2]).
\]
The checker uses bottom inputs
\(B_{24}[3]+vB_{24}[12]+uB_{25}[1]\) and top input
\((u+f)C_{25}[1]\). Through 28 its full obstruction table is
\(rA_{28}[2]\) on the bottom and \(rB_{28}[4]\) on top.
Here \(r=0\) by the preceding ordinary calculation. Also \(v=0\).
Indeed the exact-bottom Moore lift above forces bit 4 at \(B_{26}\)
to vanish. No bottom change at 25 has a primary \(Sq^1\) to this bit,
and every auxiliary input at 24 or 25 has zero scalar there. The first
claim follows from the primary \(Sq^1\) columns, and the second from the
ordinary chart at \(C_{24}\) and minimality. Thus this direct construction
also retains the prescribed bottom symbol 3.

## Scope and reproduction

This rules out obtaining a through-33 representative of the indicated
mask directly by shifting a lift from \(B_{24}\) through 29. It does
not rule out changing the shifted product in later layers, nor decide
\(A_{32}\) or \(i_{34}\). Separately, a degree-199 source starting at
16 or later through 27 cannot hit the same two bits of \(T_{28}\).
Its obstruction at 27 is zero, and equation (2) of `eta27.md` gives
\(p=k(p+q)\), impossible for \(p=q=1\). This includes the possible
initial mask \(Y_{18}[28]\).

From the checkout run `python3 -B /path/to/step6.py` with
`step6.hpp` next to it. The individual modes are `products`,
`comparison`, and `signed`. The upper test is the existing
`eta27.md` result, with its unknown \(k\) left symbolic.
The new signed projection uses stems 173 through 188, grades 20 through
34, primary limit 22 and widths 15, 14, 12, 10, 8, 6, 4. It also checks
an explicit Moore construction modulo the single ordinary fourth test.
