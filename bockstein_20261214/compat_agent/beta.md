# Stable Moore Bockstein and the bit p3607

Let M denote the stable Moore target in the inherited joint third-differential chart. Form β as the pinch onto the top sphere followed by the suspended bottom inclusion. On Adams symbols this preserves filtration and lowers the displayed stem by one. This calculation assumes the chart and stable filtered naturality. It uses no unknown first-lift coefficient of β.

At (n,s), let E be the sphere space in (n−1,s). The scalar part of the Moore tensor differential on cochains sends the top-cell copy of E to the bottom-cell copy in the next filtration by the sphere h₀ matrix. This follows from the Sq¹ action on the bottom cohomology generator. The primary resolution in `work/baer/moore.cc` cancels unit pairs, discarding bottom generators and solving for matched tops. In these coordinates the pinch of a top basis vector is the unique h₀-cycle with the prescribed coordinates on the surviving top labels. Bottom vectors pinch to zero. The bottom inclusion takes the class modulo incoming h₀. The replay verifies that the incoming image is the entire coordinate subspace of discarded bottom labels for every matrix used here. Thus restricting the cycle to the surviving bottom coordinates gives the β column.

In the two bidegrees needed for the linked estimate the matrices, recorded by columns in decimal binary masks, are

    M(175,17) → M(174,17)      0,5,2,0,8,0
    M(174,20) → M(173,20)      0,0,2,4,0.

In particular β takes mask 2 to 5, and the transpose on the target takes test 2 to 4. Both inputs are second cycles and both tests annihilate the chart's full upper spaces of second boundaries. Naturality therefore gives

    p3607 = [4] d₃ M(175,17)[2] = [2] d₃ M(174,17)[5] = 1.

The last equality is the constant entry in the archived symbolic Moore chart. This is zero-based row 72 of `../swarm/beta.json`.

Run `python3 -B beta_replay.py` from this directory. The self-contained replay reads `beta_inputs.json.gz`, `beta_inputs.sha256` and `../swarm/beta.json`. It independently reconstructs the scalar operation and verifies both cycle expansions, both quotient tests and the full symbolic XOR for each of 559 rows. To rebuild the compressed input from the work-log archive and existing sphere and Moore labels, run `python3 -B beta_replay.py --rebuild ~/Downloads/Pi200-work-log.zip --lin ../../work/lower`. The check matches the accompanying Moore resolution with the archived resolution. The endpoint result uses only row 72.
