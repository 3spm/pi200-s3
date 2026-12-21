# Why the Moore class at (196,36) can be hit

Use the notation and assumptions of [the filtration-37 cycle test](lower37.md). The extra hypothesis here is the sphere third differential from the [cofiber-of-η calculation](../lower/check_eta.py). In detail, at \(S_2(196,33)\) Lin mask 5 survives \(d_2\), and its third differential in \(S_3(195,36)\) has mask-16 coordinate one. The argument below uses the hypothesis only in the first incoming test.

**Conclusion under this hypothesis.** \(M_5(196,36)=0\). Thus the stable Moore comparison does not certify a positive lower bound from unstable mask 32. This conclusion does not decide whether that unstable class is hit.

## Two independent incoming differentials

1. At \(M_2(197,33)\) mask 164 is a second-differential cycle pinching to mask 5 on the sphere. By naturality a third differential from it has nonzero pinch. The target mask-16 coordinate is well defined on the sphere third page since all the second-differential boundaries have zero there.
2. Sphere label 14819 at \((196,32)\) supports the explicit fourth differential to label 15442 at \((195,36)\). Its \(h_0\) is zero. This also follows from \(14819=g\cdot10361\), since the four independent images of multiplication by \(g\) from \((176,28)\) are all in the kernel of \(h_0\). All top vectors in that kernel admit second-differential-cycle lifts to \(M_2(197,32)\). Indeed the Moore differential has columns \((0,8,2,0,8,0,0,2)\), and its first four columns, from the bottom cell, already have full image.

Take such a lift of 14819. Its third differential is in the kernel of
\[
 q:M_3(196,35)\longrightarrow S_3(195,35).
\]
This map has one-dimensional kernel. In fact the Moore group has basis 4 and 64 modulo the second-differential boundaries \(\langle2,32\rangle\). The former vector is bottom and the latter pinches nontrivially, since the pinched incoming second differential already spans the sphere second-differential boundary there. The bottom line equals the image of the one-dimensional \(S_3(196,35)\), which receives the explicit third differential from label 15034 to label 15439. Hence we can add the bottom inclusion of a third-differential preimage to make our lift a third-differential cycle. Its pinch on the fourth page is still label 14819. The fourth differential is nonzero by naturality. The incoming third and fourth differentials give two independent losses.

## Two independent outgoing tests

The group \(M_3(196,36)\) has dimension four. Projection to \(S_3(195,36)\) has rank three, as checked from the second-differential kernels and images. The kernel consists of the bottom line represented by mask 1. This bottom class is the image of label 15683, with sphere third differential to 16118. Its target \(g^8m\) has Lin mask 1, whose bottom inclusion is nonzero modulo the Moore second-differential boundaries at \((195,39)\). Here \(h_0\) from \((195,38)\) has image \(\langle32\rangle\). Thus the Moore kernel line fails the third-differential cycle test.

On the sphere the fourth differential from 15444 to 16125 is nonzero. The subspace of the sphere third page passing outgoing tests through the fourth differential therefore has dimension at most two. The corresponding Moore subspace injects into it because the kernel line failed the third-differential test. This gives two outgoing losses. Together with the two incoming losses it exhausts all four dimensions.

## Additional check on the possible sphere fourth differential

Under the staircase conventions of [Lin, Wang and Xu, Notation 3.5](https://arxiv.org/pdf/2412.10876#page=13), label 10362 at \((176,28)\) has level 9996 and therefore passes the tests preceding the fourth differential. Its product by \(g\) is 14820 since \(h_0^6g=0\). The indicated sphere row at \((20,10)\) is empty. At \((175,32)\) the third page has dimension two. Of these two lines one receives the explicit fourth differential from 10361 and the other supports the explicit fourth differential from 10891. Thus \(d_4(10362)\) is zero or the value of \(d_4(10361)\). Multiplication by the permanent cycle \(g\) shows that any fourth differential from 14820 is zero or duplicates the direction from 14819. No extra incoming rank is assumed here.

## Checks

Run [lower37.py](lower37.py) and then [pre33.py](pre33.py). The latter records the Moore calculations in [pre33.log](pre33.log). For the additional sphere calculation the labels are extracted in [gtarget.log](gtarget.log) by [gtarget.py](gtarget.py). The separate cofiber-of-η argument is required to use the first incoming test.
