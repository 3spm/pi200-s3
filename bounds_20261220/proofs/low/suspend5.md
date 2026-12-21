# The degree-65 obstruction after two suspensions

Write \(U_n(m,f)\) for the ordinary unstable Adams second page of \(S^n\) in absolute degree \(m\), and \(U=U_3\). Use the same comparison, convergence and finite-source product hypotheses as the earlier project. In particular use the composition rule for a suspended right factor and the James splitting. The replay

```
python3 -B suspend5.py /path/to/full-project
```

rebuilds the selected sphere charts and suspension comparisons. It uses the unmodified comparison program from `lower_20261215/bockstein/suspend.cpp` and the generator of `work/src/compact.cpp` with the sphere dimension as a parameter.

**Claim.** The degree-62 class and its Moore extension \(A\) in `lift201.md` can be chosen such that
\[
               E^2(A\tilde\eta\eta)\in F^{12}\pi_{67}S^5 .
\]
Here \(\tilde\eta\) denotes the coextension of \(\eta\) across the mod-two Moore space. Consequently it suffices for the low input of `corrected201.md` to exclude incoming boundaries at mask 2 of \(U_5(67,11)\).

## Comparison with the degree-64 top symbol

As in `lift201.md`, the map
\[
     A\eta_M-x_{61}\nu p:P_{63}\to S^3
\]
starts at filtration 10 and has only a top symbol there. Here \(P_n=S^n\cup_2 e^{n+1}\), with pinch \(p\) and inclusion \(i\). Precompose by \(\tilde\eta:S^{65}\to P_{63}\). This raises filtration and gives \(A\tilde\eta\eta\), since \(\nu\eta=0\) and the two ways of composing with the sphere action agree by stable commutation, inside the Freudenthal range. The primary column on the top is right \(\eta\), with entries \([1,0]\) on \(U(64,10)\). Thus bit 1 of the top, if present, gives mask 1 in \(U(65,11)\). Two suspensions take this to mask 2 in \(U_5(67,11)\). It is an actual product symbol, so has no outgoing differential. If it is not an incoming boundary, it detects the double suspension in filtration exactly 11.

## A universal source

Let
\[
        B=(S^{28}\vee S^{27})\cup_{(2,-\eta)}e^{29},
        \qquad L=P_{32}\cup_{i\eta}e^{34},
        \qquad L'=L\cup_{[i,i]}e^{64}.
\]
Use inclusions \(j:S^{28}\to B\) and \(l:S^{27}\to B\). Choose \(k\in\pi_{28}S^3\) with symbol 1 at filtration 5 as in `lower_20261215/root/scale/order.md`, and \(t\in\pi_{27}S^3\) with \(t\eta=2k\) by the degree-lowering identity. Extend \((k,t)\) to \(b:B\to S^3\). It starts in filtration 5 by the absence of earlier terms on all three cells and the coefficient sequence. Since \(2j\nu=l\eta\nu=0\), extend \(j\nu\) to \(v:P_{31}\to B\).

The map \(\Sigma v\) extends over \(L'\) to \(V:L'\to\Sigma B\). The attachment \(i\eta\) dies by \(\nu\eta=0\). The Whitehead square maps through
\[
                 [\iota_{29},\iota_{29}]\nu^2=0
\]
by naturality and the smash rule for suspended arguments, as in `lower_20261215/geometry/order_full.md` using Golasiński–Mukai, Theorem 2.2. Choose both nulls through \(\Sigma j:S^{29}\to\Sigma B\) using these formulas.

Take the coextension \(w:S^{63}\to P_{32}\) of \(\theta_4\) from `lower_20261215/geometry/x61.md`. Its double differs from \(i\eta p w\) by a multiple of \([i,i]\), by the stable Moore identity, Freudenthal and the first James square of \(P_{32}\), as in `lower_20261215/geometry/anu.md`. Therefore \(w\) extends to \(f:P_{63}\to L'\). Put \(C=Vf\) and let \(A:P_{62}\to S^3\) be adjoint to \(b^\# C\), where \(b^\#:\Sigma B\to BS^3\) is the adjoint of \(b\). The bottom has the required symbol by the cited degree-62 construction, using \(bv\) as the extension of \(k\nu\).

## The composition and filtration conventions

For sphere inputs we use [Baer, Proposition 2.2](https://arxiv.org/pdf/2609.23984#page=4). A product of filtration \(u\) and a suspended right factor represented before suspension in filtration \(v\) starts at \(u+v\). Its primary product concatenates the first class with the right class suspended \(u+1\) times. The dimension-shifting argument in §2 of `work/differentials/leibniz.md` identifies this concatenation with Yoneda composition. For the two products below use the original unstable right resolution, with each operation evaluated before suspension, exactly as in `lower_20261215/bockstein/ehp.md`. In the comparison executable this means setting the shift to \(u\) and the extra suspension to one.

We will also use the following two finite-source observations.

* Precomposing a positive-filtration map by any map zero in reduced mod-two cohomology raises filtration by one, by pullback of the representative in the GEM layer.
* Suppose a map of finite complexes has stable filtration at least \(v\), source of dimension \(D\), and target with bottom cell \(d\), with \(D\le 2d-2\) and \(D+v-1\le 2d-1\). It can be represented by \(v\) cohomologically zero transitions preceded by an ordinary pullback. Indeed use the first \(v\) terms of the stable Adams resolution with successive skeleta of dimensions \(D+v-1,\ldots,D\), as in `lower_20261215/bockstein/detection.md`. Their bottom dimensions are at least \(d\). Each transition is zero on cohomology since the preceding skeleton contains the full cohomology in the needed degrees. Freudenthal surjectivity through dimension \(2d-1\) realizes each transition, and injectivity through dimension \(2d-2\) identifies the total composite. Stability of a smash with a fixed finite spectrum preserves this lower filtration bound by smashing the stable resolution, whose transitions are cohomologically zero.

## The quadratic term

Write \(\beta=C\tilde\eta:S^{65}\to\Sigma B\) and \(a=A\tilde\eta\in\pi_{64}S^3\). Then
\[
                   E^2(a\eta)=(E^2 b)(E\beta)\eta
                        \pmod {F^{12}}.
\]
Indeed \(a\) is the composite of the adjoint of \(\beta\) with \(Jb:JB\to JS^3\) and James multiplication into \(S^3\). Through degree 65 the natural James splitting of \(\Sigma JB\) has summands \(\Sigma B\) and \(\Sigma(B\wedge B)\). The two components of the suspended adjoint are \(\beta\) and a map \(h:S^{65}\to\Sigma(B\wedge B)\). They determine the class, since the first mixed Whitehead product has degree at least \(28+55-1\). Thus the error in \(E^2a\) is \(m\Sigma^2(b\wedge b)Eh\) with \(m:S^8\to S^5\) the suspension of the second component of James multiplication.

Factor the smash as
\[
 \Sigma^2(B\wedge B)\xrightarrow{\Sigma^2(1\wedge b)}
 \Sigma^5 B\xrightarrow{\Sigma^5 b} S^8 .
\]
The first map has stable filtration at least five. Use only four steps, with \(D=60,d=32\) and skeleta \(63,62,61,60\). The second map starts at five by suspension. Pullback by \(Eh\) adds one since the target has top dimension 60. This gives filtration at least ten in \(\pi_{66} S^8\). Postcomposition by \(m\) induces zero on the second page by naturality, since it is zero on reduced cohomology of spheres. Thus the image is in filtration at least eleven. Right \(\eta\) adds one more step.

## The summand from the square

Suspend \(L'\) once and use the standard null of a suspended Whitehead product to split the new sphere summand. Choose this null on the bottom sphere before mapping into \(P_{32}\). Since the null used in \(V\) across that square factors through \(\Sigma j\), the new component of \(\Sigma V\) factors through \(\Sigma^2j\). This follows by using the same splitting on \(S^{32}\cup_{[\iota,\iota]}e^{64}\) and mapping into \(L'\). Thus
\[
        \Sigma L'\simeq \Sigma L\vee S^{65},\qquad
        (EV)|_{S^{65}}=(\Sigma^2j)\zeta
\]
for some \(\zeta:S^{65}\to S^{30}\). The projection of \(Ef\) onto the 65-sphere factors through the pinch by dimension. Its contribution to the linear term is a multiple of \((E^2k)\zeta\eta^2\).

The James invariant \(H\zeta\in\pi_{65}S^{59}\) is a multiple of \(\nu^2\), hence \(H(\zeta\eta)=0\). Choose \(z:S^{65}\to S^{29}\) with \(Ez=\zeta\eta\). The replay gives vanishing through filtration 3 in degree 65 on \(S^{29}\), and the primary right \(\eta\) column in filtration 4 is zero. Thus \(z\eta\in F^6\). The filtration-5 class of \(E^2k\) is represented by mask 2 in \(U_5(30,5)\). The primary composition
\[
   U_{29}(66,6)\xrightarrow{(E^2 k)\circ E(-)}U_5(67,11)
\]
has columns \(0,0\). Hence this contribution is in \(F^{12}\).

## Commuting the Hopf action

Put \(L_{33}=\Sigma L\), \(V_0=EV|_{L_{33}}\), \(D=(E^2b)V_0=\Sigma d\), where \(d=(Eb)V|_L:L\to S^4\). Write \(g:S^{66}\to L_{33}\) for the projection of \((Ef)\tilde\eta\). This projection and the preceding sphere summand suffice, since any mixed product starts in degree \(33+65-1\).

The map \(g\) is a suspension. In fact write \(g=u\tilde\eta\) with \(u:P_{64}\to L_{33}\). The James invariant of \(u\) takes values in \(\Sigma(L\wedge L)\), whose bottom degree is 65. It therefore factors through the top pinch of \(P_{64}\) and the bottom sphere of that smash suspension. The James invariant commutes with suspended precomposition by \(\tilde\eta\). The resulting bottom \(\eta\) is zero by the attaching map \(i\eta\) in \(L\). James exactness in this range gives the desuspension. Here and below one can use the second James stage and Blakers–Massey as in `lower_20261215/geometry/anu.md`.

It follows that \(Eg\) is a double suspension. Naturality of the smash action of \(\eta_2\) gives
\[
                  E(g\eta-\eta_{L_{33}}Eg)=0 .
\]
The first James kernel factors through the generalized Whitehead map \([1,1]:\Sigma(L\wedge L)\to\Sigma L\). Indeed the second James stage of \(\Sigma L\) attaches the cone on this map, and the relative homotopy groups in this dimension are identified with the homotopy groups of the quotient. The argument into \(\Sigma(L\wedge L)\) desuspends from the quotient by Freudenthal. After composing with \(D\), the map \([1,1]\) becomes \([\iota_5,\iota_5]\Sigma(d\wedge d)\).

The map \(d\) has filtration at least six since \(V|_L\) is zero on cohomology by dimension. Restrict \(\Sigma(1\wedge d)\) to the 67-skeleton, sufficient here, with target \(\Sigma^5 L\) of bottom degree 37. Its stable filtration is at least six, so the six transitions above apply with skeleta \(72,\ldots,67\). The remaining factor \(\Sigma^5 d\) has filtration at least six. Postcomposition by the Whitehead square preserves filtration, proving
\[
              Dg\eta \equiv D\eta_{L_{33}}Eg \pmod{F^{12}} .
\]

## The other linear term

The map \(V_0\eta_{L_{33}}\) kills the bottom because \(\nu\eta=0\). It therefore factors through the quotient \(S^{35}\vee S^{36}\) of \(\Sigma L_{33}\) by its bottom. Its component on \(S^{36}\) may be taken to be a multiple of \((\Sigma^2 j)\nu^2\). In fact on the subcomplex of \(L_{33}\) with cells 33 and 35 the map \(V_0\) extends \((\Sigma^2 j)\nu\) through \(\Sigma^2j\). On this suspension of \(C\eta\), the Hopf action factors through the top pinch then the bottom sphere by a multiple of \(\nu\). Indeed its bottom restriction vanishes by the attachment, and every resulting map from the sphere in stem three lifts from the bottom because \(\eta:\pi_1^S\to\pi_2^S\) is injective. Choose the null on the common bottom from this factorization. The remaining component belongs to \(\pi_{35}\Sigma^2B\), generated by \((\Sigma^2 l)\nu^2\) by the stable cofiber sequence of \(B\) and the sphere groups in stems 4, 5, 6.

The projection of \(Eg\) onto \(S^{36}\) is a product with \(\eta\). Indeed the projection of \(u:P_{64}\to L_{33}\) onto the 35-cell restricts on the bottom to zero, since \(f|_{S^{63}}\) factors through \(P_{32}\). It therefore factors through the pinch of \(P_{64}\). The resulting \(\eta\) commutes across the remaining map into \(S^{36}\) by stable range, so \(\nu\eta=0\) kills this component.

It remains to treat \((E^2t)\nu^2\alpha\) with \(\alpha:S^{67}\to S^{35}\) the other projection of \(Eg\). As \(g\) is suspended and the projection is a suspension, write \(\alpha=E^2\alpha_0\) with \(\alpha_0:S^{65}\to S^{33}\). The replay gives \(U_{33}(65,1)=0\) and
\[
    U_{33}(65,2)\xrightarrow{\nu_{31}\circ E(-)}U_{31}(66,3)
\]
with columns \(0,0\). Also \(U_{31}(66,4)=0\). Thus \(\nu_{31}E\alpha_0\) has filtration at least five. The remaining left factor \((E^2t)\nu=E^2(t\nu)\) starts at seven since \(t\in F^5\) and \(E^2\) is zero on \(U(30,6)\). The composition with the suspension of \(\nu_{31}E\alpha_0\) consequently starts at twelve. This proves the claim.

