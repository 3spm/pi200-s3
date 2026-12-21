# Partial Hugging Face results for π₂₀₀(S³)

[Download the replay files](Pi200-Targets-partial-checks.zip). Extract the archive and run the checks inside `Pi200-Targets-partial-checks/`.

**787 pairs remain. No changes to a or b.** This snapshot supplies eight distinct marked primary modules. Under the inherited finite-source and secondary comparison assumptions, each fails a necessary second-differential test for every input with its specified marks. The tests are algebraic obstructions to the proposed proofs. They give no value for either p2099 or p2294.

The file partial.zip is a frozen copy of Pi200-targets-return.zip. Its SHA-256 is `50ea69597816035dfac23dc2313ed312536a0d8dd1acbaf60bf32bbc1cae67b9`. Its six inner result archives match the supplied input digest. The original primary certificate computation was replayed for each saved candidate, including both the best and smallest records when they differed.

| Profile | Trials | Primary hits | Saved cells / restriction kernel dimension | Status at collection |
|---|---:|---:|---|---|
| sigma12 | 10,000 | 525 | 25 / 46 | Complete |
| sigma12deep | 7,327 | 564 | 34 / 55 | Checkpoint |
| hopf15 | 48 | 48 | 941 / 1,259 and 901 / 1,438 | Checkpoint |
| hopf15deep | 65 | 65 | 29 / 60 and 25 / 61 | Checkpoint |
| hopf14 | 17 | 16 | 75 / 173 | Checkpoint |
| hopf14deep | 7 | 7 | 1,222 / 1,363 | Checkpoint |

The 17,464 trials include 1,225 hits, counting repeats. Each worker only saved its best and smallest witnesses. The fixed-module result covers the eight distinct retained witnesses. The archive cannot be used to replay all the discarded hits. No later checkpoints are included. Kernel dimension is an upper space for an obstruction. A positive dimension alone would decide nothing.

## Replay

Use Python 3.10 or later from this directory. No network, Hugging Face login or extra packages are needed.

```bash
python3 -B check.py
python3 -B projection.py
```

The first command checks archive integrity, charts and the XOR contradictions in certs.json against the primary equations. The file allowed.csv is the unchanged inherited feasible set. The second command verifies two formal primary separation identities conditional on the secondary relations in projection.py. Both calculations use the supplied sphere resolution, chart and comparison conventions. They do not certify the underlying tower model.

## Why these tests are necessary

Write X(m,j) for the degree m cohomology class assigned to generator j at filtration s. Generator indices start at zero. A primary cycle satisfies the equation obtained from each resolution row at filtration s+1 by applying the row's Steenrod operations to X. At a marked degree, restriction to cell 0 fixes the generator coefficients to the supplied mask. All arithmetic is over F₂.

For a second-cycle lift, the mixed secondary comparison equation must hold on the augmented source. In the notation of the project's R_secondary.md, the mixed correction term from the next lift is the primary differential applied to a correction one degree lower. Fix an output row at (m−1,s+2,j). When each of its primary arrows lands below the bottom degree, the correction vanishes. The first comparison lift at those destinations can be chosen zero since the primary path is zero there. The second comparison lift on this row can likewise be chosen zero. Thus the source secondary choices and section corrections on the row disappear. What remains is the ordinary secondary row evaluated on X. If the output is at most two degrees above the bottom, the only operations that can contribute are the identity, Sq¹ and Sq². Their coefficients are read on the sphere, the Moore cofiber and the η cofiber respectively, where the row misses incoming primary boundaries. The checker verifies the relevant chart masks and row support. This argument uses the same underlying secondary lifts in the different tests.

The following are necessary zero expressions. The output cell coordinate is selected in each certificate.

* For sigma12 and the returned sigma12deep, the actual bottom is 184. At (185,14,2) the expression is Sq² X(184,1). The η chart sends input 32 to 4. All the other contributing bits vanish. The marked value at 184 and the outgoing square in each module force the expression to have a nonzero coordinate.
* For hopf15, at (176,17,2) the expression is X(177,0) + Sq¹ X(176,1) + Sq² X(175,0).
* For hopf14, at (169,16,2) the expression is X(170,0) + X(170,2) + X(170,3).
* For hopf14deep use the preceding expression plus Sq¹(X(169,1) + X(169,3)) + Sq² X(168,4) + u Sq² X(168,0). The two unmeasured coefficients combine into one free bit u because the primary row (169,15,3) equates Sq¹ X(169,0) with Sq² X(168,0). The certificate checks both choices. The bottom row (167,16,3) also requires X(168,1) to vanish.
* For hopf15deep project to cell 0 in degree 181. All incoming positive squares on this coordinate vanish. The only relevant primary arrow from (180,17,0) lands at (174,16,0), whose own primary differential misses the source range. Its first comparison lift can be zero, and its remaining correction has positive degree and misses the chosen coordinate. The resulting test is X(181,1) on that cell, fixed by the ordinary chart.

For each saved module the checker allows **all** generator assignments compatible with the primary cycle and the marks. Each certificate specifies primary rows, marked coordinates and one required secondary row. Their XOR cancels all input variables and leaves the constant 1. This refutes a lift even if the submitted input is replaced. It leaves open different modules or different marks.

## Consequence for search design

For sigma12 the primary universal module has no cells below degree 184. The 16 terms in sigma12-separator.json give an explicit cochain Y in the third-image degree. Each term lists output cell degree, output slot, input degree, input slot and Milnor basis index. Using the primary equations on X and the necessary equation Sq² X(184,1) = 0, the checker verifies that Y is a primary cycle through degree 204 and evaluates to 1 on the marked sum. The proposed detector requires that sum to vanish on every primary cycle, a contradiction. Thus the whole sigma12 quotient search with these marks and width fails this criterion. A deeper source with nonzero lower cells need not satisfy the same equation.

The hopf15 file is a second conditional separation identity. Its extra degree-179 relation is the sum of X(179,0), Milnor operation (1,1) on X(175,0), and Milnor operation (0,1) on X(176,1). The independent derivation of that secondary premise was stopped before completion. The hopf15 family-wide claim is left open. The fixed-module contradictions use only the earlier chart rows. Neither separation identity eliminates a group from the pair list.
