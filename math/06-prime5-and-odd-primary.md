# Odd-Primary Summary: $p = 5$ ($d=2$) and Historical $p = 3$

This note extracts the active odd-primary results from the archived 23 November 2026 dossier (`docs/pi200_S3_odd_primary_complete_research.md` in git tag `archive/pre-simplify`).

## Prime 5: $\pi_{200}(S^3)_{(5)} \cong (\mathbb{Z}/5)^2$

By Serre finiteness and the odd-primary exponent theorem for $S^3$, $\pi_{200}(S^3)_{(5)} \cong (\mathbb{Z}/5)^d$ is elementary abelian.

- **Key comparison:** The realized map $\Omega j_5 : \Omega^3 S^3 \to Q\Sigma^7 M(5)$ shifts bidegrees $(k,s) \mapsto (k-7, s-1)$. Harper–Miller metastability and Thompson's comparison (Minami Theorem 4.6) supply the ordinary mod-5 Adams comparison in the target positions, and Miller's localized $E_3$ calculation supplies the differentials.
- **Target diagonal:** Four one-dimensional slots in relative stem $197$ at Adams filtrations $s = 6, 11, 20, 22$.
- **Three transferred differentials:**
  $$
  (197,20) \to (196,22), \qquad
  (198,20) \to (197,22), \qquad
  (196,17) \to (195,19).
  $$
  The first two kill $s=20$ and $s=22$; the third (with the first) eliminates all relevant outgoing targets. All incoming sources for $s=6$ and $s=11$ vanish.
- **Conclusion:** Two permanent classes survive in filtrations $6$ and $11$, giving $d = 2$.
- **Verification status:** Recorded as a reproduced computer-assisted result (low-filtration mod-5 lambda ranks and $d^2 = 0$ checks re-verified in the Nov 23 targeted audit); not externally refereed.

## Prime 3: Superseded $c = 6$ → Current Conditional $c = 5$

The November 2026 dossier reduced $\pi_{200}(S^3)_{(3)} \cong (\mathbb{Z}/3)^c$ to $c = 6 - v$ with $v = \ell_3(\operatorname{im}\partial_G) \le 1$, and conditionally argued $c = 6$ under the assumption that $\partial_G = 0$.

On 19 December 2026, a finite Adams lift resolved this step conditionally in favor of **$v = 1$**, giving

$$
\pi_{200}(S^3)_{(3)} \cong (\mathbb{Z}/3)^5.
$$

See [`05-prime3-c5-proof.md`](05-prime3-c5-proof.md) for the complete current argument and [`../data/certificates/Pi200-c5-verification.zip`](../data/certificates/Pi200-c5-verification.zip) for the premise extracts and finite matrices.
