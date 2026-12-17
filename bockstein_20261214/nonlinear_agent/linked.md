# Linked third-differential losses in filtrations 21–27

This argument starts after the revised filtration-31 outgoing, filtration-17 incoming and second filtration-23 incoming credits. It retains the hypotheses of the ordinary chart and its archived ledger, the compatible filtered comparisons and the relevant Hopf cofiber and stable Moore operations. The strengthened branch also uses filtered realization of \(R=\lambda_1H_3\), including its coefficient action. A further branch obtains one of those costs directly from the Hopf cofibers, without R.

Run `python3 -B nonlinear_agent/linked.py` from the parent folder. The script reads the shared 6,382-dimensional chart and produces `linked.json`, with zero-based input indices. In the table, \((n,s)\) denotes an ordinary source at mask 1. Each indicated test takes value one on the third differential and kills its entire target second-boundary space.

| Source | Target test mask | Chart bit | New cost | Hypotheses |
|---|---:|---:|---|---|
| (201,21) | 4 | 2458 | Incoming at 24 | Base |
| (200,23) | 4 | 923 | Outgoing at 23 | Base |
| (201,23) | 1 | 950 | Incoming at 26 | Base |
| (200,21) | 8 | 2343 | Outgoing at 21 | Also R |
| (200,24) | 16 | 2364 | Outgoing at 24 | Direct cofiber test or R |
| (201,24) | 4 | 2472 | Second incoming direction at 27 | Also R |

## Three proofs independent of R

* \(p_{2458}=1\) follows by summing `compatibility_joint[0]`, `fiber_wide[30]`, `fiber_wide[112]` and `fiber_sigma[80]`. The equalities pass through \(p_{583},p_{456},p_{820}\). See also `audit_agent/credit2458.py`.
* \(p_{950}=1\) follows by summing `hidden_right[723]`, `beta[72]` and `mixed196[0]`. These give \(p_{950}=p_{2017}=p_{3607}=1\). The exact incoming column at 26 is mask 1.
* The sphere chart has the explicit third arrow 11197 to 11598. Its bottom inclusion has source \(1+q_{1110}\cdot 2+q_{1111}\cdot 4\) at the stable Moore target (189,20), in the local orientation notation. Its target is mask 1 at (188,23). The incoming second boundaries there span 4. The only potentially nonzero Moore third column is on mask 1, with quotient coordinates \((p_{4690},p_{4691})\). Naturality gives \(p_{4690}=1\), independent of the two orientation parameters. Then `mixed196[1]` and `hidden_right[601,502]` give \(p_{4690}=p_{1661}=p_{687}=p_{923}\).

## Fourth proof without R

The [direct cofiber argument](../right_agent/direct694.md) gives \(p_{694}=1\) using finite-source extensions of η and σ across ν. Sum `direct694[0]` and `hidden_right[635]` for \(p_{2364}=1\). This adds the outgoing at 24 without assuming filtered R. The script records this separate branch under `with_direct694`.

## Additional proofs with R

* \(p_{2343}=p_{2458}\) by `r_join[621]`.
* \(p_{2364}=p_{694}=p_{583}=1\) by `hidden_right[635]`, `fiber_left[22]` and `compatibility_joint[0]`.
* \(p_{2472}=p_{2364}\) by `r_join[626]`. The same test on masks 4 and 8 of this source is zero, using promoted relation 324 on mask 4. The archived Q2 argument gives an odd image on that plane. Tests 1 and 4 kill \(B_2=\langle 32,8\rangle\). Hence the incoming third rank at filtration 27 is at least two. One was paid. The sum of the two earlier incoming second ranks, the two third ranks and the three outgoing losses from `work/differentials/n27.md` exhausts the seven raw dimensions.

## Joint accounting

Write \(N_f\) for the codimension of raw final cycles, \(B_f\) for the raw boundary space and \(C_f\) for the subspace of final cycles representing doubles, including \(B_f\). The length cost is \(N_f+\dim B_f\), while generator cost is \(N_f+\dim C_f\). Incoming and outgoing costs at one filtration are independent because all boundaries are raw cycles.

The original generator ledger uses \(N_{24}+\dim C_{26}\ge2\). Put \(r=0\) in the original base branch and \(r=1\) with either the direct cofiber proof or R. The new joint inequality is
\[
N_{24}+\dim C_{26}\ge3+r.
\]
Indeed, \(N_{24}\ge1+r\) since the second rank is one and with R the third rank is at least one. If \(N_{24}\ge2+r\), use the new incoming line at 26. Otherwise the final cycles have codimension exactly \(1+r\). For \(r=0\) they equal the second cycles and include mask 4. For \(r=1\) they equal the third cycles, and rank one with a nonzero image on mask 1 puts \(4+t\cdot1\) among these cycles for some \(t\in\mathbb F_2\).

In both cases the first hidden doubling has value 4 on that cycle. The uniform secondary columns are \((0,2,4,4,4,0)\), and primary doubling at 24 and 25 vanishes. Thus \(4\in C_{26}\) by the raw hidden doubling lemma, even if it is a boundary. It is independent of the new mask-1 incoming line. This proves the inequality.

The new incoming at 24 and outgoing at 23 add two more independent costs. With R, the new outgoing at 21 and incoming at 27 add two more. The old charges involving filtrations 21–23 use incoming at 21 or 22 and the combination of outgoing at 22 with cancellations at 23, so they do not consume these new costs.

Therefore the savings relative to the starting point of this note are three units of both statistics in the original base branch, four with the direct cofiber argument and six with R. In the length ledger those savings are the independent third ranks in the table. No claim is made here about permanent representatives.
