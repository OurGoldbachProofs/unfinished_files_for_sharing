# A test on the signed angular distribution, and a sharp flat obstruction

**Paper candidate.** This is a sufficient criterion and a negative test for shortcuts, not an estimate of the true moment. Use [the same normalizations and arcs](quarter-arcs.md), on the average of \(h=2,-2\). It also makes sense with exactly the older [R84b](../../round84/lead/quotients.md) rows and the **corresponding** older complement. Do not mix the two partitions. Fix one order-cut parameter \(0<\delta_0<1\), distinct from the marker parameter. Work with the true lists \(P,f'\) of [R85a](../../round85/lead/phases.md).

## 1. An actual statistic other than the scalar coefficient

For each complete nonmajor row and each \(|\beta|\le b_q\) let \(Z_{q,\beta}(u)\) be the sum of the **retained** numerator-character products of \(S_P\overline{S_{f'}}\), including the nonunit corrections, before the additive multiplier. Use the individual thresholds, simultaneous conductor cuts and local order cut of R82b–R84b, and even quotient. Drop the \(\beta\) displacement from the cosine multiplier only, at \(o(X)\) cost by R84b §2; do **not** drop it from either transform.

Make the real signed measure
\[
 \nu=\frac{1}{\mathfrak S_2 X}\sum_{q,u}^*
 \Re\!\left(\int_{-b_q}^{b_q} Z_{q,\beta}(u)\,d\beta\right)\delta_{u/q}.
\]
All rows with a nonempty retained product have \(q>X^{.31}\) on the P side. Equal characters would give \(q/\operatorname{cond}(\chi\bar\xi)=q\), above the R83 cutoff; the R84b prime exception explicitly drops equality. Hence \(\nu([0,1])=0\) **exactly**, by orthogonality, not by approximate centering. The atoms are away from the endpoints and symmetric under \(t\mapsto1-t\) by even quotient. Define
\[
 A(t)=\nu([0,t]),\quad
 V=\int_0^1 A(t)^2dt,\qquad
 C=\frac{\Re}{\mathfrak S_2 X}\int_{\rm actual\ complement}
        \cos(4\pi\alpha)S_P(\alpha)\overline{S_{f'}(\alpha)}\,d\alpha .
\]
For the remaining full-row scalar \(Q=\int\cos(4\pi t)d\nu(t)\) we have
\[
 V=\sum_{v,w}\nu(\{v\})\nu(\{w\})(1-\max(v,w)),\qquad
 Q=4\pi\int_0^1 A(t)\sin(4\pi t)\,dt,\qquad
 |Q|\le2\sqrt2\pi\sqrt V .                                   \tag{1}
\]
The double sum includes cross-denominator terms with their signs. Its kernel is also \(-|v-w|/2\) after summing, by zero mass. For ordered bins one can compute V by updating a single cumulative sum at each atom, not by expanding quadratically. Same-X orientation-averaged \(\mathcal R=Q+C+o(1)\).

Two open statements that fit together are
\[
              \liminf_X V\le .004,\qquad \limsup_X C\le .152 .    \tag{2}
\]
Their **joint** conclusion would give \(\liminf\mathcal R\le.713986<.71457\), by (1) and \(2\sqrt2\pi\sqrt{.004}+.152=.71398517848\ldots\). Use [R85b (1)](../../round85/lead/upper.md) to obtain \(\limsup B>.00039\). No sum of unrelated liminfs is taken. Individual observations on a few q, or dropping bad m of vanishing length from C, do not establish (2). A scale-independent variant replaces the two prices by \(v,c\) with \(2\sqrt2\pi\sqrt v+c\le.71457\). A weaker but directional route would make a one-sided joint estimate for C and a signed sum of octave increments of A, retaining their covariance.

## 2. A finite optimization question with a non-spike witness

At a large odd prime p let \(\Pi\) be the orthogonal projection on characters of \(U_p\) that are even and have order \(>p^{1-\delta_0}\). On the rows of (real parts of) products \(a\bar b\) of two complex numerator vectors impose Hermitian symmetry \(a(-u)=\overline{a(u)}\) and likewise for b, no principal character in either vector, and require **every** quotient of characters with nonzero coefficients between the two supports to lie in \(\Pi\). Define
\[
 \nu_p=\frac1{p-1}\sum_{u\in U_p}\Re(a(u)\overline{b(u)})\,\delta_{u/p}.
\]
What is the limit as p tends to infinity of the optimal constant in (1) over these vectors? Is the answer unchanged imposing \(\|a\|_\infty,\|b\|_\infty\le1\) and both normalized \(L^2\) norms at least \(1/2\), **when** \(1/2<\delta_0<1\)?

Both answers are \(2\sqrt2\pi\). The upper bound follows by (1). Take the quadratic character \(\chi\), times 1 if even or i if odd, as a. Put \(g(u)=\cos(4\pi u/p)\) and \(b=a\Pi g\). Projection preserves reality and evenness by conjugation symmetry and parity. The constant coefficient on b is absent since the order-two character is not admitted, for fixed \(\delta_0<1\) and large p. All relative orders exceed the cutoff by construction. The density of \(\nu_p\) on the reduced points is exactly \(\Pi g\). By the elementary Gauss sum bound each normalized multiplicative coefficient of g has modulus at most \(\sqrt p/(p-1)\), including the trivial one. Odd coefficients vanish. At most \(\tau(p-1)p^{1-\delta_0}\) even ones are removed, so the normalized squared error is \(O(p^{-\delta_0+o(1)})\). Cauchy gives a uniform cumulative error \(o(1)\); Riemann summation now gives
\[
   A_p(t)=\frac{\sin(4\pi t)}{4\pi}+o(1),\qquad
   Q_p\longrightarrow1/2,\qquad V_p\longrightarrow 1/(32\pi^2).
\]
For \(\delta_0>1/2\) the sum of omitted coefficient moduli is \(o(1)\), hence \(\|\Pi g\|_\infty\le1+o(1)\); rescale b by \(\max(1,\|b\|_\infty)^{-1}\). Its normalized norm tends to \(1/\sqrt2\), preserving the claimed ratio. Reversing b reverses the sign of Q. This is a spread-out example on the exact surviving character supports, unlike a point-mass witness. It is **not** a prime transform, does not realize all rows at once, and does not disprove (2).

## 3. Why not square each denominator separately?

If two signed contributions are opposite, their individual variances remain positive while the total can vanish. Cauchy over denominators brings a factor equal to their number. Even an argument proving a uniform bound for \(V\) must still deliver a numerical small constant or a compatible complement estimate. A useful intermediate task is to control the signs of cross-denominator terms after sorting the rationals by Farey adjacency, not to replace them by positive energies. For a tail check independent of Farey sorting, the Fourier coefficients of A at nonzero frequencies satisfy \(2\pi i k\widehat A(k)=\widehat\nu(k)\) and \(\widehat A(0)=0\) by symmetry and zero mass. Thus a cutoff K leaves at most \(\|\nu\|_{\rm TV}^2/(2\pi^2 K)\) in V. This identity does not by itself provide a small total-variation norm after the pair masks.
