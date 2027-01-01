# How to decide $b$ in $\pi_{200}(S^3)$

**The decision is still open.** Of the [20 possible pairs](data/allowed.csv),
six have $b=0$, with $28\le a\le33$. One nonzero double in the actual
group eliminates those six. Proving zero requires exhausting every
possible double. This plan gives both stopping criteria and, if run to
the end, the exact pair $(a,b)$.

[First unfinished calculation](#1-decide-whether-the-line-at-18-is-hit) ·
[Sphere calculation](math/76-grade18/lift.md) ·
[Starting tables](math/77-decision/through17.json) ·
[How to compute each entry](math/77-decision/) ·
[Checker](math/77-decision/decision.py)

## What the calculation has to measure

Let $G=\pi_{200}(S^3)_{(2)}=C_2^a\oplus C_4^b$ and write $F^s$ for its
Adams filtration. Each cyclic group of order four contributes one
independent element to $2G$, so $b=\dim_{\mathbb F_2}2G$. The [high
rank $h$](H.md) counts certain **unused** directions and need not be known
first. We use the project's chart, signed model, tower comparison,
exponent and convergence hypotheses as in [§51](math/51-tail/),
[§73](math/73-doubles/) and [§74](math/74-global/).

Use **inclusive** stages $T_s=P_{<s+1}$ and set $A_s=\pi_{200}T_s$.
The [tail theorem](math/51-tail/#consequences) identifies

$$
 B=\operatorname{im}(A_{36}\longrightarrow A_{34})
   =G/F^{35}G\cong C_2^{a-1}\oplus C_4^b.
$$

The omitted tail is a split copy of $C_2$. In particular no nonzero
double is lost. A class through 34 can fail at 35 or 36. A class through
36 need only be retained **through 34**. A representative of the same
projection may be required to lift farther.

Write $B_j=\operatorname{im}(A_{36}\to A_j)$ for $j\le34$.
If $r_j=\dim 2B_j$, then $c_t=r_t-r_{t-1}$ measures a new independent
double whose first visible symbol is at $t$. Equivalently this is the
dimension of $(2G\cap F^t)/(2G\cap F^{t+1})$. The half, meaning an $x$
with double $2x$, can start much earlier. [§73](math/73-doubles/#candidate-list)
gives five candidate increments, each at most one. The
[marked fibre calculation](math/75-h/erjoint.md) gives $c_{21}=0$.
The [incoming calculation](math/75-h/in21.md) also gives $i_{21}=0$,
so the second letter in each five-letter state is fixed to S.

| $t$ | Representative in $X_t$ | Possible birth grades of a half | Maximum tests in step 4 |
|---:|---:|---|---:|
| 18 | 8 | 13–15 | 18 |
| 30 | 3 | 13–19 | 28 |
| 32 | 1 | 13–19, 21, 23 | 30 |
| 34 | 6 | 13–19, 21, 23 | 30 |

The last column allows redundant tests on low involutions. It bounds the
**last** calculation only. The work in getting the inputs can be much larger.

## How to read a lift

At stage $s$ the fibre of $T_s\to T_{s-1}$ is $K_s$. Use minimal
coordinates $Y_s=\pi_{199}K_s$, $X_s=\pi_{200}K_s$ and
$Z_s=\pi_{201}K_s$. A mask is a binary vector. For example, $65=1+64$
selects two basis vectors. All sums of masks in a vector space use XOR.

* A **sphere source** of degree 200 is a based map $S^{200}\to T_{s-1}$.
  It lifts if its connecting class in $Y_s$ vanishes. A choice of nullhomotopy
  gives a lift. Other lifts can change the later calculation by elements of $X_s$.
* An **incoming boundary** comes from a different sphere. A map
  $S^{201}\to T_{s-1}$ has a connecting class in $X_s$. Every such class
  represents zero in $A_s$. This is why seeing mask 8 in a calculation
  through 18 is insufficient by itself.
* A **Moore extension** tests whether the double of a map $x$ is null.
  The Moore space $S^{200}\cup_2 e^{201}$ attaches a cell by the degree-two
  map. Extending $x$ to this cell amounts to choosing a nullhomotopy of $2x$.
  The ambiguity is again a sphere of degree 201. This gives the quotient
  test in step 4.

The smaller spheres $S^4,S^7,S^9,\ldots$ below are comparison **targets**
that make a particular obstruction easier to study. They do not replace
the degree-200 and degree-201 sources.

## 1. Decide whether the line at 18 is hit

Start with the [tables through 17](math/77-decision/through17.json).
From the repository root run

    python3 -B math/77-decision/decision.py --next math/77-decision/through17.json --trace

The next row is $D_{18}:\pi_{201}T_{17}\to X_{18}$. There are 25 listed
generators. Seventeen entries already vanish. These are the eight
remaining tests from [§60](math/60-grade18/#the-incoming-ranks) and
[§73](math/73-doubles/#an-earlier-conditional-exclusion), **in file order**.
Here $\ell$ reads bit 2 in the uncorrected test at 17 from $Z_{12}[2]$.

| Zero-based index | Label | Chosen lift through 17 | Coefficient of 8 |
|---:|---|---|---|
| 1 | `12.1` | $Z_{12}[2]+Z_{14}[8]+(1+\ell)Z_{15}[1]$ | $A_8$ |
| 2 | `13.0` | $Z_{13}[1]+Z_{15}[1]$ | $A_4$ |
| 3 | `13.1` | $Z_{13}[2]$ | $A_5$ |
| 4 | `13.2` | $Z_{13}[4]$ | $A_6$ |
| 5 | `13.3` | $Z_{13}[8]+Z_{14}[8]+Z_{15}[1]$ | $A_7$, zero modulo $A_1,A_2,A_3$ |
| 8 | `14.0` | $Z_{14}[1]$ | $A_1$ |
| 9 | `14.1` | $Z_{14}[2]$ | $A_2$ |
| 10 | `14.2` | $Z_{14}[4]$ | $A_3=1+d$ |

First pursue index 10. In the notation $U_m(n,s)$ for the unstable
Adams second page of $S^m$, let $d$ be bit 2 of
$d_4 U_3(164,11)[4]$ in $U_3(163,15)$. The [new sphere calculation](math/76-grade18/lift.md)
gives a page-four source on $S^7$, its image on $S^9$ and an explicit
page-four class on $S^9$ detected by this bit. The lower factor on $S^3$
has a [nonzero second differential](math/76-grade18/), so a product
calculation on that factor alone cannot evaluate $d_4$.

The [primary lifts on $S^6$](math/76-grade18/six.md) are masks 4 and 28.
Their Hopf images 2 and 10 both pass the second test on $S^{11}$.
On $S^6$ check the [two remaining obstruction directions](math/76-grade18/six.md#the-two-remaining-obstruction-directions)
for each lift before taking third differentials.

1. Form the page-four suspension matrix from $U_6(164,9)$ to $U_7(165,9)$
   and solve for a preimage of mask 8 **modulo earlier boundaries**.
2. For a preimage $u$, calculate the Hopf image on $S^{11}$, its fourth
   differential and the pullback test on the entire target $U_6(163,13)$.
   Apply the [kernel criterion](math/76-grade18/lift.md#the-next-lift).
   Save a dual row proving the answer or an explicit obstruction to
   determining it by this comparison.
3. If this fails to force $d$, evaluate the *same* entry directly by the
   [relative lifting calculation](math/77-decision/#computing-a-column).
   It applies to all eight entries. Save the chosen corrections and the
   resulting masks $0$ or $8$ in a working copy of the table.

A single 8 gives $i_{18}=1$ and $c_{18}=0$. In particular $d=0$ does this.
If $d=1$, six further tests of vanishing remain before using
the dependence of $A_7$. Vanishing of the entire row gives $i_{18}=0$.
The [conditional counts](math/77-decision/decision.py) give 16 pairs for a hit, 19 for no hit and
14, all with $b>0$, for a proved actual double at 18. The first two
branches overlap after projection to pairs. Neither value of $d$ by
itself settles $b$. Complete the row for the later lifting steps, even
when its rank is already known.

If $i_{18}=0$, the [Moore comparison at 30](math/75-h/b30.md)
also gives $c_{30}=0$. The incoming test at 30 still matters.

## 2. Produce all the actual halves

The objective here is a generating list for $B$ with compatible maps down
the tower. The [technical procedure](math/77-decision/#the-two-lifting-tables)
specifies every input, output, basis change and stopping grade.

1. At each $s=18,\ldots,34$, complete $D_s$ first. Evaluate the connecting
   map $\pi_{201}T_{s-1}\to X_s$ on the current list of degree-201 sphere
   maps. Keep its image, the words realizing the boundaries and, until 33,
   chosen lifts of kernel generators. Append every vertical $Z_s$ unit.
   Redundancy here avoids a separate computation of $\pi_{202}$.
2. At each $s=18,\ldots,36$, compute $O_s:A_{s-1}\to Y_s$ on the current
   degree-200 list. Reduce its columns **from last to first**. For each
   dependent column add the later pivot columns expressing it. Lift the
   resulting sum by choosing a null of its obstruction. Append a basis of
   $X_s/\operatorname{im}D_s$ through 34. Record the representatives.
3. At 35 append all $X_{35}$ corrections. At 36 use only the kernel
   words and project them back to 34. The new vertical units at 36 would
   project to zero. Retain the words whose leading grade is at most 34.
   These generate $B$. The [suffix argument](math/77-decision/#why-the-compression-is-exact)
   proves that removing a pivot this way loses no hidden double.

At $s=20$ the list length must be $33-i_{18}$. After stage 27 its
projection through 20 must have length $28-i_{18}$. Here length means
$\log_2$ of the group order. The [finite calculation](math/74-outgoing/finite20.md)
gives the stronger checkpoint

$$
 J=\operatorname{im}(A_{27}\to A_{20})
   \cong C_2^{26+i_{18}}\oplus C_4^{1-i_{18}},\qquad
 A_{20}\cong J\oplus C_2^5.
$$

Thus even a confirmed $C_4$ in $J$ leaves a specific question. Does the
image of $A_{36}$ in $J$ contain an element outside $J[2]$, the subgroup
killed by two? This is precisely the grade-18 question on actual halves.

## 3. Track the first promising family during the lifts

At grade 15 mark the projection of each generator starting there by its
mask. Follow these masks through every kernel operation of step 2, using
XOR and marking later vertical generators by zero. Work in the subgroup
whose projection through 14 vanishes. Through 18 the seven independent
masks are $65,2,4,8,16,32,256$. They [all reach 27](math/57-moore/survival.md).
Exactly 64 combinations have bit 1 set. By [§58](math/58-grade15/),
each doubles to the representative $X_{18}[8]$.

For $s=28,\ldots,36$, let $p$ be bit 1 on that subgroup's current
generators and let $M$ be the corresponding columns of $O_s$.

* If $p$ lies in the row space of $M$, save $\lambda$ with $\lambda M=p$.
  This is the first failure of the whole family if it was live previously.
* Otherwise save a word $v$ with $Mv=0$ and $pv=1$. Carry the full kernel
  to the next stage, since a different choice of lift can matter later.

**First possible positive certificate.** If $i_{18}=0$ and bit 1 is still
attained at 36, the surviving word and the zero incoming row prove
$b>0$. The checker tracks the masks in `X15_projections`. If this family
dies, halves beginning at 13 or 14 can still contribute. Include them in
step 4. If $i_{18}=1$, keep all the halves for later targets even though
their doubles vanish through 18.

## 4. Evaluate the four quotients, in order

Use $t=18,30,32,34$. Maintain a basis of **combinations of halves**
whose doubles are zero through the previous target. Start with one unit
per generator born through 15. Add those born in 16–19 before 30 and
those born in 20–23 before 32. This uses
$2F^{16}\subset F^{30}$, $2F^{20}\subset F^{32}$ and $2F^{24}=0$.
The bounds in the first table give at most 106 residuals across all four
targets.

1. Reduce the listed target mask $u_t$ by $D_t$. If it is hit, record the
   boundary word and $c_t=0$. Keep the entire active list.
2. Otherwise, for each active word $v$, take the double of its actual
   representative and null it through $t-1$. At every skipped grade use
   a $D_s$ preimage to remove any incoming residue. Extend the null one
   step and read its obstruction $R_t(v)\in X_t$.
3. Solve $R_t(v)=D_t w+\epsilon u_t$ with $\epsilon=0$ or $1$. If neither
   works, stop and audit the coordinates and lifts. If all bits vanish,
   record $c_t=0$. If a bit is one, record $c_t=1$ and the first such word
   as pivot. A dual row annihilating $D_t$ and reading one on the residue
   certifies **$b>0$ immediately**.
4. For the exact answer, add that pivot to every other word reading one
   and remove the pivot. Continue with the resulting kernel, including
   words reading zero. When actually constructing the nulls, use the sums
   of the chosen representatives or recompute them. Labels can be reduced
   modulo two because $4B=0$.

For example, two independent halves may both double to 8 at 18. That is
one rank at 18. Their sum now doubles to zero there and could expose a
second rank at 30. Counting the two initial hits separately or dropping
both halves would each give an unreliable answer.

## 5. Read off the answer and audit the proof

$$
 \boxed{b=c_{18}+c_{30}+c_{32}+c_{34},\qquad
        a=1+\log_2|B|-2b.}
$$

Four zero ranks prove $b=0$. One nonzero rank decides positivity.
All four ranks decide the exact value. The length of $B$ comes from the
same lifting tables. Check the [length identity](math/77-decision/#audit)
and [allowed pairs](data/allowed.csv). Save the map representatives,
choices of nullhomotopies, basis changes, obstruction columns, incoming
preimages and separating rows together. The [checker](math/77-decision/decision.py)
audits the algebra conditional on these geometric inputs.

    python3 -B math/77-decision/decision.py --plan
    python3 -B math/77-decision/decision.py --next work.json --trace
    python3 -B math/77-decision/decision.py --check work.json --trace

Initialize `work.json` from [the starting file](math/77-decision/through17.json).
A `null` is unfinished. The last command must reject an incomplete file.

**What is finite and what is practical?** The compressed plan requires
compatible minimal-tower representatives. If a signed calculation leaves
several answers, the [simplicial construction](math/77-decision/#computing-a-column)
specifies the same obstruction by a finite extension problem. Without a
verified transfer to minimal coordinates one can [compute the image
directly](math/77-decision/#direct-finite-decision) in the uncompressed
tower. That gives a termination argument. Its size is prohibitive for a
naive enumeration. The 106 bound applies only to the last pass of the
compressed plan. None of these counts estimates the runtime of the
missing geometry.
