# The actual second Bockstein and the filtration

Use 2-local groups and additive notation. Write \(X_n=\pi_n S^3\), let \(P_n\) be the cofiber of 2 on \(S^n\), and set \(E_n=[P_n,S^3]\). The cofibration gives
\[
 0\longrightarrow X_{n+1}/2X_{n+1}\xrightarrow{j}E_n
   \xrightarrow{k}X_n[2]\longrightarrow 0.
\]
In formulas with unquotiented arguments, \(j\) includes reduction modulo 2. The first Bockstein is \(\beta_1=jk:E_n\to E_{n-1}\). Its image is \(j(X_n[2])\), of dimension \(a_n\) for a finite group with \(a_n\) direct factors of order 2.

Put \(H_n=\ker\beta_1/\operatorname{im}\beta_1\) at \(E_n\). Taking the preimage of \(2X_n\) under \(k\) and dividing by the incoming image gives
\[
 0\longrightarrow 2X_{n+1}/4X_{n+1}\longrightarrow H_n
 \xrightarrow{k}(2X_n)[2]\longrightarrow 0.
\]
On the left the identification sends the class of \(j(z)\) to \(2z\bmod4\). Its kernel before dividing is exactly \(j(X_{n+1}[2])\). This permits the extension in the first sequence to be nonsplit.

In this range \(H_n\) is a vector space. Indeed twice the identity on the Moore space restricts trivially on its bottom cell, so it factors through the pinch via a map \(S^{n+1}\to P_n\). Every such map has order dividing two, since in the stable range the long exact sequence identifies this group with a quotient of the first stable stem. This use of stabilization is only for the map into the high-dimensional Moore space. Hence \(2E_n\subseteq j(X_{n+1}[2])\).

For a first cycle choose \(z\in X_n\) with \(2z=kx\). Then
\[
 \beta_2[x]=[jz]\in H_{n-1}.
\]
Changing \(z\) adds an incoming first boundary. Changing \(x\) by a first boundary leaves \(kx\) fixed. Under the two exact sequences this is the projection to \((2X_n)[2]\) followed by the map into \(2X_n/4X_n\) and its inclusion. On each cyclic summand the rank is one precisely at order four. In particular
\[
 \operatorname{rank}(\beta_2:H_{200}\to H_{199})=b.
\]
At exponent four \(\dim H_{200}=b_{201}+b_{200}\). The 12-dimensional checkpoint instead uses the first Bockstein on a finite Adams-page window. Its dimension alone yields no numerical upper bound on either multiplicity. No hidden extension has been presumed trivial in passing between the two calculations.

## Counting with filtrations

At exponent four define
\[
  R(s,t)=\dim \operatorname{im}\big(2:F^s X\to X/F^t X\big).
\]
Here \(R(s,t)\) is an integer and is unrelated to the James–Hopf operation. This is the rank of the actual \(\beta_2\) image restricted to cycles with \(kx\in2F^s\), measured modulo \(2X\cap F^t\) in its identified target. In particular
\[
 m_{s,t}=R(s,t+1)-R(s,t)-R(s+1,t+1)+R(s+1,t)
  =\dim\frac{\operatorname{gr}^t(2F^s)}{\operatorname{gr}^t(2F^{s+1})}.
\]
The filtrations on the images here are induced from \(X\). All counts are nonnegative, vanish for \(t\le s\) when multiplication by two raises filtration, and sum to \(b\) by telescoping for the finite separated filtration. This is a way to include doubles with arbitrary filtration jump. It never identifies a finite-page rank with the final rank.

The additional bounds on \(b\) in the rank note use the complement: an operation annihilating doubles detects directions independent modulo \(2X\). Counting the loss of such tests when their targets acquire boundaries is essential. The separate inequality \(a\ge1\) uses the split top summand.
