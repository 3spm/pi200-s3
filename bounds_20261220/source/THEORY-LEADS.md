# Where the discussion stopped

This is a record of the last research direction. It makes no new numerical claim.

## Established starting point under the project assumptions

In the [actual Moore exact couple](bockstein_20261214/beta2.md), \(b=\dim_{\mathbb F_2}(2X)\) is the rank of the second homotopy Bockstein. The 12-dimensional checkpoint was on a finite Adams page. The two quantities cannot be identified from that checkpoint.

The [joint-rank proof](batch_20261215/transfer/rankcuts.md) defines \(e_{d,t}\) as the rank of actual double symbols at filtration \(t\) whose pinches remain independent modulo ordinary boundaries and Moore boundaries through page \(d-1\). Set
\[
\mathcal E=\sum_{t=16,17,19,20,21,25,29,32,33,34,37}e_{4,t}
 +\sum_{t=18,22,26,30}e_{5,t}.
\]
The [filtration-16 calculation](batch_20261215/transfer/plane16.md) gives \(b\le15+\mathcal E\), \(3b\le64+\mathcal E\), and \(b\le24+\sum_{t=16}^{37}e_{5,t}\). Thus a uniform \(\mathcal E\le10\) would give \(b\le24\). A cap of 5 would give \(b\le20\). Even a cap of zero gives only 15 by these inequalities, so reaching single digits requires another idea. The actual later ranks remain open.

## A theorem to look for

Use \(A_n=\pi_n(S^3)_{(2)}\), right Hopf multiplication \(e\), and the degree-lowering James–Hopf composite \(R\). The [auxiliary comparison](batch_20261215/transfer/jumps.md#auxiliary-comparison) uses [Theriault, Lemma 3.3 and Proposition 3.4](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/A91D310265DC90779CC2A34CAFDED0F0/S0008439500021172a.pdf/2primary_exponent_bounds_for_lie_groups_of_low_rank.pdf#page=8) to write \(eR=2\phi\) for an automorphism \(\phi\). Its image and kernel are those of doubling. Preservation of each individual filtration jump by \(\phi\) is unproved.

The proposed approach is to compare paths through \(A_{199}[2]/2A_{199}\) and \(A_{201}[2]/2A_{201}\). Each path has to represent the same doubles. Determine what ranks are genuinely available after accounting for other order-two classes, incoming boundaries, lift corrections and the kernel of projection from a truncated tower. The aim is one shared dimension bound across many late targets. Separate counts on the two sides cannot simply be added.

An additional suggestion was to compare right \(e\) with left Hopf multiplication \(J(y)=\eta_3 E y\) on the same intermediate classes. The stronger proposed identity on the image of the extended Hopf map still needs a complete unstable proof. No bound in this handoff uses that proposal. The [early local note](batch_20261215/transfer/lock17.md) and [boundary note](batch_20261215/transfer/lock20boundary.md) also stop short of new global estimates.

The three split factors are documented in [LIFTS.md](lower_20261215/LIFTS.md). The [lift-selection argument](batch_20261215/ALGORITHM.md) explains how to count losses after allowing corrections to linear combinations.
