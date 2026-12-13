# Two consequences for interpreting the Fourier obstruction

This uses the actual rough supports of [the model](fourier-model.md), including the [strict-log variant](strict-log.md). The two arrays are never identified with primes. For normalization write \(F_i=S_i\), \(D_i=\int|F_i|^2\), \(C_i=\int |F_i(\alpha)|^2 e(-2\alpha)\,d\alpha\). In the matched version \(D_i=D\) exactly; in the strict version \(D_i=D+O(X^{-K+2})\).

## 1. Small sets, projections and the unpaid sign

For any measurable region E of the circle of measure \(\delta=o(1/(L\log L))\), and any linear contraction Q of \(L^2(E)\), one has
\[
 \int_E \big||QF_1|^2-|QF_0|^2\big|
 \le(\sqrt{D_1}+\sqrt{D_0})\sqrt\delta\,\|F_1-F_0\|_\infty=o(X).
\]
Here the inputs are restricted to E before applying Q. This includes the identity and projections on sets of characters in the reduced-numerator coordinates of disjoint arcs, because for each denominator and common offset they are orthogonal projections with counting measure. It applies to **both** arc families of [R2](../../route-fourier/round2.md), of volumes \(O(X^{-.0376})\) and \(O(L^{-308})\) away from the primary major arcs. This comparison by itself only compares the models to one another. The separate argument in [arc tests](arc-tests.md) establishes (5) for **each** model for the first family. It does not assert the separate (5) for the second family.

On the primary major arcs (total volume \(O(L^{768}/X)\), or any other fixed power of L divided by X), each \(F_i\) differs from the true S by \(O_A(XL^{-A})\) for every fixed A. Hence their signed integrals differ from that for the true primes by \(o(X)\), by the sup bound \(O(X)\) and sufficiently large A. By [R1](../../route-fourier/round1.md) these are \((\mathfrak S+o(1))X\). Therefore the unpaid combination in [R2 (6)](../../route-fourier/round2.md), including its division by X, tends to \(-\mathfrak S\) in one model and 0 in the other. This does not contradict (5) and does not supply (6) for primes.

## 2. The large single-modulus diagnostic

Use the primorial \(W\le L\) tending to infinity and q prime as in [R2 discrete (A1)](../../route-fourier/round2-discrete.md). Every supported n in both models is a unit modulo Wq. In fact if \(q\mid n\), then \(1<n/q<2W<X^{.265}\) for large X, impossible. Thus (A2), (A4) and the estimates through (A7) apply as written with weighted integers in place of primes: no wrapping, the same character normalization and no missing nonunit term. In the zero-frequency part (A3) the arithmetic progressions modulo W have main value \(X/\varphi(W)\) with any fixed log saving by (1) of the model. Hence with the same definitions for the two projected vectors
\[
               R_q^{(i)}=\mathfrak S X-C_i+o(X),\qquad
               \frac{R_q^{(0)}-R_q^{(1)}}X\longrightarrow\mathfrak S
\]
uniformly in q. In particular the non-principal off-diagonal block really can distinguish the two arrays on this scale. A test paying it by the universal matrix norm and the energy could not do so. These are necessary distinctions for this route, not a proof that every real-prime argument needs precisely this block.
