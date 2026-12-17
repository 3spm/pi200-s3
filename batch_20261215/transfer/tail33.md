# The third Moore differential cannot account for a double at 33

Use the hypotheses and notation of [longer.md](longer.md) and [jumps.md](jumps.md), including the Baer comparison and the stable sphere chart used in [the paid incoming calculation](../../work/thirdpage/m33.md). Write \(X_s=U(200,s)\), \(Y_s=U(199,s)\). Then
\[
                       c_{33}-e_{4,33}=0.
\]
All masks are decimal. [The verifier](tail33check.py) checks the matrices below using the project inputs.

Suppose a raw final cycle \(x\) at 33 has pinch in the Moore boundaries through page three. This suffices since we may first subtract an ordinary final boundary. By the interval exactness argument of [jumps.md](jumps.md), on \(P[30,33]\) the terminal class \(x\) equals \(2u\) for a partial half \(u\) starting at 30. We prove \(x\) is an ordinary boundary. Throughout we may change the half by terms starting at 31 that extend through 33. Indeed \(H_{31}=H_{32}=0\), and the hidden doubling columns \(T_{31}=(32,64,32)\) land in \(B_2(X_{33})=\langle32,64\rangle\). Thus the difference of doubles vanishes in \(P[30,33]\). Initial first boundaries may be removed by connecting images from one layer, killed by two.

## The half extends one step further

At \(Y_{34}\) the second differential has columns \((0,16,0,0,0,0,0)\), with incoming space \(\langle1,4,72,64\rangle\). The [third differential from 31](../../bockstein_20261214/next_agent/credit31.md) adds 32. The remaining possible fourth target is 16.

The Baer comparison to \(M(195,33)\) followed by stable pinch to \(S(194,33)\) sends 16 to 4. On \(1,4,8,32,64\) its columns are \(0,2,0,\epsilon\,8,8\). Indeed the last four Moore coordinates are the four sphere coordinates since \(h_0=0\) on this row, as checked using the [minimized resolution](../../work/crosscheck/moore-audit.md). The comparison coefficients come from [the primary strip](../../work/baer/cmp200_36.txt). In Lin coordinates the sphere second differential has columns \((2,0,0,0)\), and the incoming columns are \((2,0,0,8)\) by [the stable secondary system](../../work/lower/check_eta.py) using lsub3.json. The sole third-page line therefore has mask 4. It supports the explicit [sphere chart](../../work/lower/stable.py) arrow \(d_4(14608)=15239\) from \((194,33)\) to \((193,37)\). In particular it cannot receive a fourth differential. Naturality excludes the remaining target for \(d_4 u\). We can adjust the lift above 30 and take \(u\) through 34, preserving \(2u=x\) through 33.

## If the ordinary third differential from 30 has rank one

The column on 2 is 2 modulo 8, hence the boundaries in \(Y_{33}\) through page three span \(2,8\). We show \(Rx\) belongs to this space.

Transport \(u\) in \(A(30,33)\) to the accelerated tower and choose a representative through 34. Its double through 33 is the prescribed terminal class in \(A(31,33)\), by restriction to \(A(30,32)\) and naturality of \(\Delta\). Inversion on \(A(30,33)\) gives \((1+\iota)u=\partial w\) on \(P[30,33]\), for \(w\) on layer 29 one stem higher. Restricting to layer 30 shows \(w\) is a first cycle. Thus
\[
                      2Ru=\partial Rw
\]
on this interval. The left side is supported at 33, so \(Rw\) lifts through 32. The comparison columns on \(U(201,29)\) are \((1+\delta\,8,8,8,0,0)\) for an arbitrary bit \(\delta\). On \(X_{29}\) the second differential is \((8,0,0,0,0)\) and 8 is a second boundary. Hence the second cycle \(Rw\) is a raw final cycle. Its connecting image vanishes through 33. This proves \(Rx=0\) in \(A(31,33)\), whose terminal ambiguity is exactly the incoming boundaries through page three.

The second cycles in \(X_{33}\) span \(2,8,128,32,64\), with \(R\)-columns \(7,0,32,8,0\). Modulo \(2,8\) in \(Y_{33}\) the kernel has dimension three. It contains the second boundaries and the [paid incoming fourth differential](../../work/thirdpage/m33.md). Indeed the third-page source at \(U(201,29)\) has basis \(2,8\), with third columns \(5,0\), and 5 has nonzero Moore comparison on page three by [the incoming calculation at 32](../../work/rankopt/m30.md). Thus the separate paid source gives a fourth differential from 8, whose \(R\)-column vanishes. By naturality the three paid dimensions exhaust the kernel.

## If the ordinary third differential from 30 has rank at least two

Modulo second boundaries, \(X_{30}\) has basis \(1,2,4,16,32\). Two incoming thirds from \(U(201,27)\) have independent coordinates 32 and 16 on the last two bits. Also \(4=R(4)\) from \(U(201,30)\), whose source passes the third differential. These three independent classes exhaust the kernel. Subtract the appropriate actual connecting representatives of the incoming boundaries, which vanish after projection to the base, then subtract \(Rv\) if needed for a lift \(v\) of 4 through 33. The remaining half starts at 31 and has zero double through 33 as above.

By equation (1) of [longer.md](longer.md) with \(i=30,j=33\), the double of \(Rv\) through 33 modulo connecting images is terminal in \(R U(201,33)\). The columns there are \((68,4,0,64,0,0)\). Consequently \(x\) differs by an ordinary boundary from an element of \(\langle4,64\rangle\). Since \(x\) is a raw final cycle and \(d_2(4)=2\), the only possibility is a multiple of 64, itself a second boundary. This finishes both cases.

Run `python3 -B tail33check.py` from this directory.
