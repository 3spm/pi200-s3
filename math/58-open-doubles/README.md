# Audit of the remaining open double grades (86-pair checkpoint)

This note records the exact decomposition of the remaining $b \le 6$ bound in the **86-pair** model (`1192b14`) and two newly verified families of relations on the open doubling slots. It does **not** change [`data/allowed.csv`](../../data/allowed.csv) (still **86 pairs**).

## 1. Exact decomposition of `b <= 6`

In `1192b14`, grades `12–17`, `20`, `22–28`, `31`, `33`, and `35–37` are already forced to zero doubles (along with $c_{41} = 0$ from [`math/51-tail/`](../51-tail/)):

- **`c_{20} = 0` (already forced):** `cap[20] = 4`, `z_{20} >= 3` ([`math/42-two-obstructions/`](../42-two-obstructions/)), and `i_{20} >= 1` ([`math/20-prime2-degree177/`](../20-prime2-degree177/)) give the disjoint decomposition $X_{20} = \langle 2, 9, 4 \rangle \oplus \langle 8 \rangle$ with $\langle 8 \rangle = d_3 Z_{17}[2]$, so $c_{20} = \mathrm{starts}_{20} = a_{20} = 0$, $z_{20} = 3$, $i_{20} = 1$.
- **`c_{26} = 0` (already forced):** `cap[26] = 2` and `i_{26} >= 2` ([`math/44-doubling/`](../44-doubling/), `add_late`) force $c_{26} = a_{26} = z_{26} = 0$ and $i_{26} = 2$.
- **`c_{19} <= 1` (already forced):** `c_{19} + i_{19} <= 3` ([`math/44-doubling/sigma12.md`](../44-doubling/sigma12.md)) and `i_{19} >= 2` ([`math/31-prime2-degree73/`](../31-prime2-degree73/)) leave only the single line $X_{19}[8] \bmod \langle 2, 4 \rangle$.

In `data/duals.json['0,1']`, the six units accounting for $b \le 6$ sit on **7 grades**, each with at most one remaining line:
$$
b \le \underbrace{c_{18}}_{\le 1} + \underbrace{c_{19}}_{\le 1} + \underbrace{c_{21}}_{\le 1} + \underbrace{(c_{29} + c_{32})}_{\le 1} + \underbrace{c_{30}}_{\le 1} + \underbrace{c_{34}}_{\le 1}.
$$

## 2. Verified identities on the surviving grade-19 line `X_{19}[8]`

On any lift in $\pi_{200}[19, 27]$ with $x_{19,16} = 0$ (checked in the `math/44-doubling/through28` window, stems `183..211`, grades `18..34`, `widths=(19,18,16,14,12,10,8,6)`):

- Output antichain $T = \{Y_{23}[1], Y_{24}[4], Y_{24}[8], Y_{25}[2], Y_{25}[4], Y_{26}[1], Y_{27}[4]\}$ and predecessor antichain $S = \{X_{19}[1,8], X_{20}[1,2,4], X_{21}[1,2,4,16], X_{22}[2,8]\}$ have all intervals direct or empty (`order.height <= 1`).
- Summing $Y_{24}[4] + Y_{24}[8] + Y_{25}[2] + Y_{25}[4] + Y_{27}[4]$ yields $x_{19,8} + x_{20,4} = 0$, hence
  $$
  x_{20,4} = x_{19,8}.
  $$
- The same antichain gives $u_1 = x_{19,1}$, $u_2 = 0$, $w_2 = 0$, $v_2 + v_{16} = x_{19,8}$, and $v_1 + v_4 = x_{19,1} + x_{19,8}$.
- In the $\eta$-coextension `mC` ([`math/54-grade23/`](../54-grade23/), stems `185..209`, grades `11..28`), $Z_{21}[2]$ reads $W_{17}[1] + X_{20}[4]$ after $W_{15..16}$ normalization ($W_{17} \in \langle 3, 8, 16, 32 \rangle$), giving
  $$
  w_{17,1} = w_{17,2} = x_{20,4} = x_{19,8}.
  $$

Replay from the repository root:

```sh
python3 -B math/58-open-doubles/verify_x20_4.py
python3 -B math/58-open-doubles/check_w17_kill19.py
```

Note that proving $c_{19} + i_{19} \le 2$ (i.e. $c_{19} = 0$) would immediately lower `b <= 6` to `b <= 5` and `a + 3b <= 41` to `a + 3b <= 40` (**86 → 77 pairs**).

## 3. Verified incoming zero-ranges in grades `29–34`

Extending the `math/52-middle` window (`primary28.json.gz` + `ordinary28.txt`) to `max_gap = 7` (grades `24..34`, stems `184..210`, `widths=(18,17,15,13,11,9,7)`):

- **Grade 34 (`X_{34}[6] mod <1,12>`, functional `[2]`):** No incoming boundary from $Z_{26..32}$ (pages $2$–$8$) hits `X_{34}[6]`; hence any $i_{34} = 1$ boundary must originate at $s \le 25$ ($r \ge 9$).
- **Grade 32 (`X_{32}[1]`, functional `[5]`):** No incoming boundary from $Z_{26..30}$ (pages $2$–$6$) hits `X_{32}[1]`; hence any $i_{32} = 1$ boundary must originate at $s \le 25$ ($r \ge 7$).
- **Grades 29 and 30:** All $Z_{24..27}$ have zero height to `X_{29}[4]`, and all $Z_{24..28}$ have zero scalar on `X_{30}[1]`.

Replay from the repository root:

```sh
python3 -B math/58-open-doubles/verify_g29_34.py
```

## 4. Unverified lead (halted before completion)

Before stopping the grade-18 search, a partial dump of `late_dump.txt` (assuming $c_{18} = i_{18} = 0$, $W_{17}[1,2,4] = 0$, $X_{19}[16] = X_{20}[4] = X_{20}[2] = W_{18}[1] = 0$) surfaced a candidate four-output linear combination
$$
Y_{25}[2] + Z_{22}[16] + Z_{25}[8] + Q \cdot Z_{22}[2], \qquad Q = v_{44869} + v_{501973},
$$
that evaluates to `1` on $X_{19}[8]$ and `0` on the other 13 nonzero sources in `X_{19..24}` and `W_{17[8,16,32], 18..24}`. **This is not proved or claimed here:** the antichain, height, and stage-prerequisite verification (`T_stage1..3`, `S_used`, and whether $c_{18} + i_{18} = 0$ holds) was halted before completing.
