# Vanishing of the extra Moore term

Write $S(n,s),M(n,s)$ for the stable mod-two Adams entries of the sphere and the Moore spectrum $M=S/2$, indexed by stem and filtration. Use the project's stable chart and coordinate hypotheses, including the Lin–Wang–Xu sphere and Moore tables. Let $i:S\to M$ be bottom inclusion. We show
$$
 d_3 M(199,13)[8]=0 .
$$
This kills $p_{6065},p_{6066},p_{6067}$ individually. In particular the test of mask 39 vanishes.

On the second page $i_*$ takes a sphere class to its bottom copy modulo incoming $h_0$, by the cohomology exact sequence of the Moore spectrum. In the archived Moore coordinates the surviving bottom generators count the rank of this map. A single retained lower label gives the same lower coordinate under inclusion. Indeed the diagonal tensor resolution has scalar differential on cochains from the upper copy to the lower copy by $h_0$. The unit cancellations in `work/baer/moore.cc` discard matched bottom labels and express eliminated top labels, modulo positive operations, in terms of other top labels. Thus a cochain on a retained bottom generator is unchanged when pulled back from the minimized quotient. The sphere basis field `repr` gives these Lin resolution labels after subtracting $s\,2^{19}$. Below $e_j$ denotes **zero-based table index** $j$, whereas brackets denote decimal masks in the archived Moore resolution.

In $S(184,12)$ take
$$
 x=e_1=g_{1118},\qquad y=e_2=g_1g_{72}g_{324},
$$
where $g_i$ denotes generator number $i$ in the sphere database. The full $M(184,12)$ is a second cycle space in the fixed Moore chart. Therefore $d_2 x,d_2y$ both lie in the kernel of $i_*$ at $(183,14)$. This kernel is one-dimensional, since the sphere dimension is six and five bottom labels survive. The sphere table gives $d_2 y=e_5\ne0$. Consequently
$$
 x'=x+\epsilon y\quad\text{is a second cycle for some }\epsilon\in\mathbb F_2.
$$
No unknown sphere differential has been assigned a value.

In $S(183,15)$ the second page has dimension four. There is a second boundary $e_1$, and $d_2 e_3=e_3$, $d_2 e_2=e_2+e_4$ in $S(182,17)$. The third page has dimension at most one. The sphere table gives the nonzero third differential on $e_0+e_3$ to $e_1$ at $(182,18)$. Hence the outgoing third differential is injective, and $d_3^2=0$ forces $d_3 x'=0$.

Now $g_7=h_4$ and $g_0=h_0$. The class $i_* h_4$ is permanent in $M(15,1)$, the single entry there of level 9000. Multiply it by $x'$ using the stable Adams module action of the sphere on the Moore spectrum. The Leibniz rule gives zero third differential on the product. Its second-page representative is $i_*(h_4 x')$. The two choices agree because the sphere relation at $(72,12)$ is
$$
 g_1g_7g_{72}=g_0^2g_8g_{68},
$$
so $h_4 y$ is divisible by $h_0$. Finally $h_4 x=g_7g_{1118}$ is table index 2 at $(199,13)$, with the single resolution label 421. This is retained bottom coordinate 3 in the Moore resolution, giving mask 8. There are no incoming second boundaries in $M(198,16)$. The symbolic column in that target on masks $(1,2,4,8,16,32)$ is
$$
 (0,p_{6065},0,0,p_{6066},p_{6067}),
$$
which proves the assertion.

Run `python3 -B sphere.py PATH` with the unpacked project archive as PATH. This reads the relevant second-page basis, relation, and differential rows from `lower_20261215/inputs/kervaire_database.zip`, the Moore labels in `work/lower/m200.ids` and the symbolic Moore chart from `batch_20261215/fiber/v17_data.zip`.
