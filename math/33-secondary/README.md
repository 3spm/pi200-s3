# An obstruction at grade 13

Write $X_s=U(200,s)$ and $Y_s=U(199,s)$ under the project's chart and comparison hypotheses. Brackets on an input specify a vector in the primary basis. Brackets on an output specify a linear test by the binary dot product.

**The symbol $X_{13}[8]$ cannot lift through grade 18.** It is a second cycle. In the [grade accounting](../../data/baseline_787/transfer/jumps.py) this gives $z_{13}\ge 1$. Also every lift of this symbol through grade 16 has grade-17 obstruction zero on the tests $Y_{17}[1]$ and $Y_{17}[6]$.

The signed second calculation independently gives $q_6=0$, where $q_6$ denotes parameter 6 of the **second** chart. In particular,
$$
 [1024]\,d_2 U(199,14)[1]=[8]\,d_2 U(200,15)[128]=0.
$$
The parameter of the same number in the third chart is a separate variable throughout.

## The obstruction tests

Use the [stable diagram of ideals](../23-prime2-compression/compression.md), the [secondary normalizations](../25-prime2-filtration24/README.md), and the [six-grade relation and sphere test](../27-prime2-fifth/README.md). Take the input $x=X_{13}[8]$ and allow arbitrary corrections $u$ on $X_{14}$. Denote their coordinates by $u_i$, indexed by the powers of two. The verified tests are

| Grade | Test | Obstruction |
|---|---|---|
| 16 | 256 | $A=1+u_1+u_4+u_{64}$ |
| 17 | 1 | $0$ |
| 17 | 6 | $0$ |
| 18 | 16 | $1+q A$ |

Here $q$ is the scalar four-grade operation on $X_{14}[1]$ tested against $Y_{18}[16]$, with the input placed one level early. Its value need never be specified. A lift through grade 16 forces $A=0$, so a lift through grade 18 is impossible.

Here are details ensuring that the same corrections can be used throughout. The input and all cells of $X_{14}$ form an antichain. In the relative tower at grade 13, null the projection outside their upward closure through grade 14. This is possible since the other coordinates at grade 13 are prescribed zero and the other grade-14 layers have zero $\pi_{200}$. Project to the antichain to obtain $u$. In the last test enlarge the antichain by every cell of $X_{15}$ incomparable with the original inputs. Extend the chosen null through grade 15 outside the new upward closure. All stem-200 factors in that grade are now retained. This obtains arbitrary additional coordinates without changing $u$.

Project to the downward closure of the output under test and restrict the chosen relative null. No further removed layer in this downward closure has nonzero $\pi_{200}$. Indeed at grade 17 the selected outputs have no incoming two-grade comparison from $X_{15}$. At grade 18 the same holds from $X_{16}$. There is no adjacent primary arrow lowering the stem. In the last test each $X_{15}$ input added to the antichain has a direct three-grade interval to the output with zero scalar operation.

For every remaining input-to-output interval there is no chain of length three. Thus the middle cells together form an antichain. A middle cell contributing on both sides must have stem 199 or 200, by nonnegativity of the operation degrees. In the former case its scalar first entry is zero and the null on the sphere is unique. In the latter case its scalar last entry is zero, so even an arbitrary choice of null gives no contribution. The verifier checks these assertions for the individual output bits 1, 2 and 4 at grade 17, as well as for the two other tests. In particular the only possible effective middle cells for the bit 4 at grade 17 have zero scalar first entries. The signed two-null formula therefore has no carry or section contribution. Its value is the sum of the indicated scalar pair operations. The input at 13 is placed at its original level and the inputs at 14 one level earlier. This proves the table from the coefficient checks below.

Failure to lift costs an outgoing rank. An incoming boundary has a representative lifting through all subsequent grades, by its connecting construction. No second loss at grade 13 was subtracted for $x$, as its ordinary second column is zero, and the other deductions in the grade model have no paid outgoing loss at 13. This proves the stated inequality without needing to decide the first page of failure.

## Signed relations used in the computation

The stem window is 177 through 214 and the filtration window is 10 through 26. The stable replacement in the compression argument allows this band. In that construction $D_s=235-(s-8)$, so $D_{26}=217$, leaving room for the adjacent cancellations at the upper end. The lower end lies strictly above the cover. The chart and all scalar primary inputs use the ordered minimal basis.

Use the order of the six-grade argument. Keep nonzero adjacent primary arrows $\delta$, all two-grade comparisons forced by a primary path, and the direct two-grade comparisons with nonzero operation $V$. An entry outside the computed width is conservatively retained. Keep comparisons across three grades unless the stem drops by at least two. Keep all longer comparisons. Write $F_1,\ldots,F_5=\delta,V,W,Z,T$ for the operations on intervals with no chain of length three. Their degrees are $n_y-n_x+1$ for endpoints $x,y$. A superscript $p$ denotes placing the input $p$ levels earlier than its original grade. Direct entries are the same in every placement.

For endpoints $g+1$ grades apart having no chain of length four, use the signed relation with left side
$$
 \delta F_g^{(p)}+ F_g^{(p)}\delta+
 \sum_{a=2}^{g-1}F_{g+1-a}^{(p+a-1)}F_a^{(p)}.
$$
This is the four-level pasting identity applied to that interval. In a two-step term where the first factor is direct the second input starts $p+a-1$ levels early. If the first factor is nondirect the second factor is direct and its placement is immaterial. The right side is the sum of signed left corrections over three-step chains, grouped by last arrow. All three steps are direct, so this side agrees in every placement. Thus for $p>0$ one may add the $p=0$ row and solve for the placement difference, zero on direct intervals. This uses only the same shifted comparisons as the six-grade argument.

The ordinary secondary system uses operation degrees through 20 in its equations. The normalization chooses independent coordinates of $\delta K+K\delta$ in strictly positive degrees by elimination. For each difference of $V$ use a separate copy of the homogeneous system with loops $K$ restricted to nonzero adjacent arrows. The normalization cannot change a scalar second entry. The ordinary system by itself proves the two assertions on $q_6$. No higher operation is gauge normalized.

| Operation | Degree bound on signed rows | Placements |
|---|---:|---|
| $W$ | 15 | 0, 1, 2 |
| $Z$ | 11 | 0, 1 |
| $T$ | 6 | 0 |

For $W$ the additional spherical rows are the unshifted third chart, with independent coefficients of every listed earlier boundary for every input column. The weight-two carries through $Sq^1$ are included. All higher comparisons follow by elimination from these inputs and the signed rows. In a section the code retains the integer weight-two digit, including carries, and the $Y$-components of the lifted Milnor products before applying the final left correction. As in the earlier signed proofs, the weight-one sum of products in the section is zero on actual diagrams.

The search for a chain of length four across at most six grades needs steps spanning at most three grades. The same bound holds for a chain of length three across at most five. A direct comparison across four grades of negative operation degree cannot contribute to a product. Thus such direct edges can be ignored in the stored chain counts. The scalar test at grade 18 is unshifted on its five-grade interval, so there is no use of a direct-entry equality there. For products every nonzero step lowers stem by at most one and such a decrease uses at least two grades. Accordingly the equation windows leave a margin of one at both ends for spans three and four and two for spans five and six. In particular all primary entries used in chain tests or corrections lie in the stored width 21. A long primary entry on a prospective four-step chain could not be compensated by the available decreases.

## Replaying the proof

Use Python 3.11 or later, a C++20 compiler and the unpacked [archive/pre-simplify](https://github.com/3spm/pi200-s3/tree/archive/pre-simplify) tree as ARCHIVE. Run `python3 -B run.py ARCHIVE` from this directory. The script uses temporary files and leaves the input directory untouched.

* [run.py](run.py) builds the algebra and chart tables from the archive and includes the [additional primary columns](primary214.json.gz) through stem 214.
* [secondary.hpp](secondary.hpp) computes the two ordinary systems, checks the second parameter and both scalar coordinates, and constructs the order for the signed calculations.
* [test.cpp](test.cpp) implements the signed equations and tests the scalar identities coefficient by coefficient. It uses [tower.hpp](tower.hpp) for linear coboundaries and [linear.hpp](linear.hpp) for exact binary elimination. Boolean monomials are sets of variables. Products take unions, and the program verifies equality of all factors on any hash match. Linear combinations of the resulting polynomials and substitution of solved variables give necessary consequences of the signed relations. A size cutoff may discard a whole endpoint pair before insertion. The replay used here retained 35,558 nonempty six-grade rows and skipped one six-grade endpoint pair, with no omissions at smaller spans.
* [primary214.py](primary214.py) checks every new two-step primary composite in the retained width. The 1,240 added columns are translations of the binary generator files of the archived resolution algorithm run through stem 214 and filtration 37. The translation enumerates admissible words in the compact basis, expands them with the archived Milnor multiplication, and checks every overlapping entry for stems 160 through 204 and grades 8 through 37 against `full21.res`.

To regenerate the extra primary table and check the overlap from existing binary files, run `python3 -B primary214.py ARCHIVE --from-dg DIRECTORY`. The more expensive `python3 -B primary214.py ARCHIVE --recompute` first runs the archived `work/src/compact.cpp` algorithm, increasing the word and offset limits and alternating two intermediate stage files. The full resolution computation can take many hours and needs several gigabytes of temporary storage. The short proof replay uses the stored additional columns, just as it uses the original primary chart. Its two-step consistency checks alone do not establish exactness of the resolution.
