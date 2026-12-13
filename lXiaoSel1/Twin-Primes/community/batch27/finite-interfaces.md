# PFQ · Fourier discrepancy with exact cancellation in neighboring pairs

Let \(1\le n_1<\cdots<n_{2m}\le X\) be integers, \(m\ge1\). There are \(s\ge1\) prescribed lists of complex coefficients \(a_{kj}\), of modulus at most one. Put \(e(u)=\exp(2\pi i u)\). Prove that one can choose signs with
\[
 \epsilon_{2i-1}=-\epsilon_{2i}\quad(1\le i\le m),\qquad
 \max_{1\le k\le s}\ \sup_{\alpha\in\mathbb T}
 \left|\sum_{j=1}^{2m}\epsilon_j a_{kj} e(n_j\alpha)\right|
 \le 4096\sqrt{m\log(2sX/m)}.                                              \tag{1}
\]
For \(s=1,\ a_j=1\), give two infinite families with optimal orders \(\sqrt m\) and \(m\), respectively, with \(X=2m\) in the former and \(\log X=O(m)\) in the latter. Conclude that replacing the exponent \(1/2\) of the logarithm by any smaller fixed exponent, even with a new absolute constant, is impossible. No claim of sharp constants or an interpolation lower bound at all densities.

## 1. A real matrix lemma

Here is a short partial-coloring proof, to make the list length and constants explicit. It is an application of the entropy method, not a claim of priority for the method. There are d real rows with entries in \([-1,1]\) and \(u\le d\) still unassigned columns. Put \(x=2d/u\ge2,\ \Delta=8\sqrt{u\log x}\). For an independent uniform sign vector on these columns, let T be one row sum divided by \(\Delta\), rounded to the nearest integer with any deterministic tie convention. The exponential moment estimate \(\cosh t\le e^{t^2/2}\) gives, for integers \(k\ge1\),
\[
 {\Pr}(|T|\ge k)\le2x^{-8(2k-1)^2}\le2x^{-8k},
 \qquad {\mathbb E}|T|\le 2/(x^8-1).
\]
Compare its law with probabilities proportional to \(x^{-4|j|}\) on the integers. By nonnegative relative entropy, its entropy in bits is at most
\[
 \log_2\frac{1+x^{-4}}{1-x^{-4}}+\frac{8\log_2 x}{x^8-1}.
\]
This is \(<.22\cdot 2/x\). Indeed multiplying by \(x/2\), the first term decreases by the positive odd-power expansion of the logarithm, each power at most \(x^{-3}\). The second decreases since each \(x^{1-8k}\log x\) decreases for \(x\ge2,\ k\ge1\). At 2 the sum is \(\log_2(17/15)+8/255<.22\).

By subadditivity and the maximum-probability bound, one fiber of the full rounded vector contains at least \(2^{.78u}\) sign vectors. A Hamming ball of radius \(\lfloor u/5\rfloor\) contains at most \(2^{h_2(1/5)u}<2^{.73u}\) vectors by the binomial estimate, with \(h_2\) binary entropy. Two members thus differ on more than \(u/5\) positions. Half their difference assigns signs to these positions and costs at most \(\Delta/2\) in every row. Repeat on the remaining columns; this also works at \(u=1\).

Starting with m columns and \(A=2d/m\), at stage l we have \(t=u/m\le(.8)^l\). Since \(t\log(1/t)\le\sqrt t\) for \(0<t\le1\), the total row error is at most
\[
 \frac{4\sqrt m(\sqrt{\log A}+1)}{1-(.8)^{1/4}}
 <170\sqrt{m\log A}.                                                       \tag{2}
\]
No rescaling of already assigned entries is involved.

## 2. Circle, pairs and several amplitudes

Use a grid of \(32X\) equally spaced points. For every list and grid point use the real and imaginary parts of
\[
 (a_{k,2i-1}e(n_{2i-1}\alpha)-a_{k,2i}e(n_{2i}\alpha))/2
\]
as rows in (2), with \(d=64Xs\). Restoring the scale and combining real and imaginary parts costs \(2\sqrt2\). For a polynomial of degree at most X, its maximum in \(|z|\le1+1/X\) is at most \(\mathrm e\) times the maximum on the unit circle, by the maximum principle applied also to the reversed polynomial. Cauchy's derivative bound then bounds the derivative in \(\alpha\) by \(2\pi\mathrm e X\) times that maximum. The loss between the grid and circle is at most \(1/(1-2\pi\mathrm e/64)<1.4\). Finally \(\log(128Xs/m)\le4\log(2sX/m)\) as \(X\ge2m\). These factors give (1) with room.

The signs have partial sums of modulus at most one, including empty and complete sums zero. Thus for **any** list of numbers \(b_j\), not necessarily one of the s tested lists,
\[
 \left|\sum_j\epsilon_j b_j\right|\le \sum_{j<2m}|b_{j+1}-b_j|.
\]
In particular the cost at frequency zero for log weights on a dyad is at most \(\log 2\); for squared logs it is \(O(\log X)\). Consecutive pairs in the selected list need not be neighboring integers.

## 3. Two sharp regimes

For \(X=2m,\ n_j=j\), (1) supplies \(O(\sqrt m)\), while orthogonality gives \(\sqrt{2m}\) as a lower bound. For \(n_j=3^{j-1},\ X=3^{2m-1}\), use the nonnegative polynomial
\[
 \prod_{j=1}^{2m}\bigl(1+\epsilon_j\cos(2\pi n_j\alpha)\bigr).
\]
The signed ternary representations with digits \(-1,0,1\) are unique: the largest changed digit cannot be canceled since \(2(1+3+\cdots+3^{k-1})=3^k-1\). Thus its mean is one and its coefficient at \(-n_j\) is \(\epsilon_j/2\). Integrating the signed sum against it gives m, regardless of sign choices. The triangle bound gives \(2m\). This proves both endpoint assertions and the necessity of the logarithmic exponent.
