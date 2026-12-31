# The terminal coefficient vanishes for every start at 17

Use the indexed full unshifted signed computation of Step 4, in precisely the coordinates of the grade-17 normalization. Write $N_i$ for the normalized input on $W_{17}[i]$ and $x_i$ for its coefficient on $W_{20}[1]$, for $i=2,4,8$. Let $M$ be the stored unshifted entry, extended by the scalar dot product on these normalized columns. Use
$$
 Q=Z_{26}[2],\qquad T=Z_{33}[1],\qquad
 q_i=M(N_i,Q),\qquad d_i=M(N_i,T).
$$

The earlier checks give a lift through 25 for each $N_i$. For $Q$ and $T$ the only strictly intermediate cells on contributing paths are $Z_{22}[2]$ and $Z_{22}[8]$. Their incoming rows are equal and both outgoing $Sq^1$ entries are one at each output. Thus both carries cancel in pairs, and no stem-202 input from grade 22 or later reaches either output. The obstruction at 26 is the initial symbol of a connecting class on the tail. The grade-26 tests in `math/75-h/h30r26.md` therefore give $q_i=0$ for all three inputs. This use of the grade-26 row does not require knowing the value at 33.

For a composite pivot label $j$, write $\delta_j$ for the sum of its defining polynomial and the signed pivot with $j$ removed, expanding each constituent by signed pivots first. Every $\delta_j$ vanishes on a signed solution. Write $e_j$ for an unpivoted primitive in this particular tape. Put
$$
 G=M(W_{21}[1],T),\qquad L=1+e_{1881}+e_{1884}+e_{1980}+e_{14888},
 \qquad H=\delta_{2411667}.
$$
The exact square-free polynomial identities are
$$
\begin{aligned}
 d_2&=Gq_2+(1+x_2)H+GL\delta_{1601741}+\delta_{3124323}+\delta_{711937},\\
 d_4&=Gq_4+x_4H+GL\delta_{1601745}+\delta_{1025232},\\
 d_8&=Gq_8+x_8H.
\end{aligned}
$$
For example, $\delta_{1601741}$ is the two-term $Sq^1$ sum from $W_{17}[2]$ to $W_{24}[2]$ and $W_{24}[4]$, and $\delta_{1601745}$ is the corresponding sum for $W_{17}[4]$. The verifier checks the entire identities, as well as the paired carries. Thus all three terminal coefficients vanish. With the vanishing on starts at 18 and the generating reduction through 17, the terminal functional is zero on all starts from grade 17. This calculation leaves the other coordinate in the relative plane open.

Run `python3 -B certd17.py /path/to/hu17.bin` with the verified Step 4 indexes adjacent to the tape. The script imports `full_access.py` and `step4.py` from `joint22`. Numeric labels belong to this specific replay.

## Verification logs

The first check expands the polynomials. The second uses descending substitutions on the two new cases. Both use the same signed computation.

```text
PASS paired carries at both outputs, |G|=19, |L|=5, |H|=129
PASS N 8 |d| |q| |r| |y| 4385 224 129 0 entire polynomial identity
PASS N 4 |d| |q| |r| |y| 24616 1082 4514 3998 entire polynomial identity
PASS N 2 |d| |q| |r| |y| 293388 15092 13794 10873 entire polynomial identity
PASS all three terminal rows vanish on signed solutions with the Z26[2] row zero
case 4 raw terms 18408
substitutions 264 peak 67431 residual 0
PASS d_4 + G times the normalized Z26[2] row is zero on the signed equations
case 2 raw terms 61237
substitutions 356 peak 1163771 residual 0
PASS d_2 + G times the normalized Z26[2] row is zero on the signed equations
```
