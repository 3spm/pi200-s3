# Simultaneous lift selection

See [batch.py](driver/batch.py) for the executable version over \(\mathbb F_2\).
A column is an integer whose \(i\)th bit is its \(i\)th coordinate,
starting with zero. An affine entry uses bit zero for the constant
and bit \(i\ge1\) for parameter \(i\).

## Theorem

Let \(E\) be a finite-dimensional space of initial symbols with a
sequence of obstruction problems. At each step, on the combinations
retained so far, choose linear representatives in a space of partial
lifts. Write \(D\) for the matrix of their defects, \(K\) for the
defects obtained by admissible corrections preserving the earlier
choices, and \(B\) for earlier boundaries. Allow correction of
linear combinations, including combinations of different inputs.
Then the dimension lost at this step is
\[
 \operatorname{rank}[K\mid B\mid D]-\operatorname{rank}[K\mid B].
\]
If \(D\) is unknown, suppose its image lies in \(V\), a test \(H\)
sends it into \(P\), and \(C\) is a certified subspace of
\(\operatorname{im}[K\mid B]\). The loss is at most
\[
 \dim\Big((V\cap H^{-1}P+C)/C\Big).
\]
The bound still works if \(V,P\) are overestimates or \(C\) is an
underestimate. For several simultaneous obstructions stack them and
stack each *same* correction in all affected components. Treating one
correction as separately available in each component is invalid.

Proof. The kernel of the matrix \([K\mid B\mid D]\) projects onto
the correctable inputs. Quotienting by the kernel on the first two
blocks gives the rank formula by dimension subtraction. Elimination
with those two blocks first gives a basis of projected solutions and
their correction vectors in one pass. The induced defect maps into the
second displayed quotient before taking any further corrections.
Choose a section on the retained vector space and iterate.

## Passing to actual split summands

The abutment requirement is separate. One needs all remaining
obstructions controlled by a vanishing range or exact comparison,
survival modulo incoming boundaries, convergence and order-two
representatives. Allowing a new correction in a later stage requires
that it preserve earlier lifting conditions. A nonzero finite-page
column alone does not count.

For \(X=C_2^a\oplus C_4^b\), filter the image of \(X[2]\) in \(X/2X\).
It has dimension \(a\). Output tests in distinct filtrations of this
quotient give additive lower bounds. At any one filtration use rank
modulo the whole combined ambiguity. Unknown boundary sources shared
by multiple tests cost at most the minimum-cut value proved in
[PROOF.md](PROOF.md). For an initial tested rank \(r\), source
codimension at most \(u\), and obstruction losses bounded by \(d_i\),
at least \(r-u-\sum_i d_i\) dimensions remain before the boundary
cut. This follows by restricting a linear map to subspaces.

## Algorithms

* `exact_lift` returns input, correction and earlier boundary masks.
  `uniform_loss` uses the same elimination for the unknown-defect theorem.
* `min_joint_rank` minimizes a sum of affine matrix ranks with
  shared Boolean parameters. At each node impose the linear equations
  and compute the rank on all column combinations with constant output.
  This gives a lower bound. An actual assignment gives an upper bound.
  If there is a gap, a variable projected entry outside the constant
  image can be set to zero or one. Both branches increase the number
  of independent equations. This is exact and terminates, with worst-case
  exponential dependence on the parameter count.
* `cut` sends integral flow by shortest augmenting paths and
  checks equality with the capacity of the residual cut. The optional
  certificate records both sides.

The degree-61 obstruction gives \(V=\langle1,2\rangle\),
\(H=(1,0)\), \(P=0\), \(C=\langle2\rangle\).
The residual loss is zero. The degree-200 application computes all
20 bottom and top cases before making a single joint cut for the
three later Moore tests. The [joint driver](driver/split17.py)
finds \(a\ge10-I-J\). It would certify \(a\ge4\) given \(I+J\le6\),
or \(a\ge5\) given \(I+J\le5\). Those additional restrictions on
incoming losses are not known globally.
The full program includes 120 deterministic small examples per
algorithm compared against exhaustive enumeration.
