# Two finite spectra on actual rough integers with exactly the prime mass and energy

**Status.** Information test for [the direct Fourier route](../../route-fourier/round1.md), not a prime-count estimate. All weights below are ordinary deterministic numbers after an existence argument at each X. They are not the von Mangoldt function or supported only on primes. In addition to standard one-variable estimates we use just the numerical supply of double roughs from [R24 §3, (7)](../../round24/lead/rough-pairs.md), an internal paper input. The exact dependence on that input is given below.

## 1. Statement

Let X tend through integers, \(I=(X,2X]\), \(a=.265,\ L=\log X,\ \ell=\log L,\ \mathfrak S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=\mathfrak S X/L^2\). All functions vanish off I. Put
\[
 u(n)=1_{\mathbb P}(n)\log n,\quad
 S(\alpha)=\sum_n u(n)e(n\alpha),\quad
 T=S(0),\quad D=\sum_n u(n)^2,\quad e(t)=\exp(2\pi i t).
\]
PNT gives \(T\sim X,\ D\sim XL\). Write \(Y=\{n\in I:P^-(n)>X^a\}\) and \(N=\#\{n:n,n+2\in Y\}\). We need only \(N\ge3H\), weaker than (7); the two extreme endpoints cost at most two pairs. No lower bound for any prime-pair class is needed.

For each sufficiently large X there are two nonnegative real arrays \(u_0,u_1\) with supports inside **the actual Y**, of the same cardinality. A selected entry is \(\log n+O_A(L^{-A})\) for every fixed A. Write \(S_i\) for their ordinary finite Fourier sums. Then:

1. **Exact:** \(S_0(0)=S_1(0)=T\) and \(\int_{\mathbb T}|S_0|^2=\int_{\mathbb T}|S_1|^2=D\). Every Fourier coefficient of either squared modulus is real nonnegative. The number of supported gap-two pairs is zero in the first array and \(\lfloor H\rfloor\) in the second. In particular \(C_i=\sum_n u_i(n)u_i(n+2)\) satisfies \(C_0=0,\ C_1=(\mathfrak S+o(1))X\).
2. **Approximate:** for each fixed A, \(\max_i\|S_i-S\|_\infty\ll_A XL^{-A}\), and for a suitable \(B=B(A)\)
\[
 \sum_{d\le\sqrt X/L^B}\max_{(b,d)=1}\sup_{J\subset I}
 \left|\sum_{\substack{n\in J\\n\equiv b\pmod d}}u_i(n)-\frac{|J|}{\varphi(d)}\right|
 \ll_A XL^{-A}.                                                     \tag{1}
\]
Here J is any subinterval and \(|J|\) its length. At \(d\le L^A\) nonunit residue classes, too, have the same (zero) mass as the primes.
3. **Between the two models**, more sharply,
\[
 (\sqrt{2\mathfrak S}-o(1))\sqrt X\ \le\ \|S_1-S_0\|_\infty
 \ \ll\ \sqrt{X\ell}.                                               \tag{2}
\]
These are simultaneous properties, not just expectations. Nothing claims exact agreement on a nontrivial arc: equality of finite trigonometric sums there forces identical coefficients.

Without the R24 supply hypothesis the same construction works with \(\lfloor\min(H,N/3)\rfloor\) in place of \(\lfloor H\rfloor\), retaining (1) and the upper estimate in (2), but with the corresponding smaller gap count and lower norm. In that variant the construction alone does not promise a separation of order X in \(C_i\).

## 2. A smooth law for individual sites

For \(1\le s\le1+\log(2)/L\) define
\[
 m(s)=1+\log((s-a)/a)+\int_1^{s/a-2}\frac{\log t}{1+t}\,dt,\qquad
 \beta(n)=\frac{1_Y(n)}{m(\log n/L)},\quad w(n)=\beta(n)\log n .
\]
Eventually \( .45<\beta(n)<.49\) on Y. For instance \(2.11<m(1)<2.13\) by the [R76 §1](../../round76/lead/signed.md) three-factor price, and use continuity. On Y only one, two, or three prime factors occur. For any fixed A,B, uniformly for \(q\le L^B\), unit b and subinterval J,
\[
 \sum_{\substack{n\in J\\n\equiv b\pmod q}} w(n)
 = |J|/\varphi(q)+O_{A,B}(XL^{-A}).                                 \tag{3}
\]
Indeed, expand in ordered k-tuples of primes above \(X^a\), divided by \(k!\), ignoring repetitions here at cost \(O(LX^{1-a})\) from multiples of prime squares. With all other factors fixed, the last lies in an interval in a unit progression; apply Siegel–Walfisz and integrate with density \(dt/(\varphi(q)\log t)\). Replace the other primes in turn by \(dt/\log t\) using ordinary PNT. Each replacement, keeping all other variables fixed, costs \(O_{A',B}(XL^{-A'}/\prod p_j)\) with the product over the remaining variables, including continuous ones; the amplitude has sup plus total variation \(O(L)\), absorbed by increasing the log saving. This sums with at most fixed powers of L lost.

In the product variable \(v=X^s\), the continuous k-factor density without the progression is \(m_k(s)\,dv/\log v\), with \(m_k(s)=s(1_{t>a}/t)^{*k}(s)/k!\). This follows by the logarithmic change of variables on each factor, with convolution on the real line. By symmetry assign the numerator s to each factor in turn; then \(m_1=1\) on its support and \(m_{k+1}(s)=\int_{ka}^{s-a}m_k(t)\,dt/t\) for \(s>(k+1)a\). The first three terms sum to the m above, proving (3).

## 3. Two uniform tests for w

**Fourier.** For each fixed A take \(Q=L^{20A+300}\). By (3) and Abel summation the Fourier sums for w and u differ by \(O_A(XL^{-A})\) within \(Q/X\) of a reduced \(b/q\), \(q\le Q\), after taking the exponent in (3) sufficiently large. Else use a Dirichlet approximation \(Q<q\le\lceil X/Q\rceil,\ |\alpha-b/q|\le q^{-2}\). For the prime part use the classical bound
\[
 \left|\sum_{n\le t}\Lambda(n)e(n\alpha)\right|
 \ll L^4\big(Xq^{-1/2}+X^{4/5}+\sqrt{Xq}\big),\qquad X\le t\le2X,
\]
as in [Zorin-Kranich, Theorems 5.3–5.4](https://arxiv.org/pdf/1403.4085#page=12), discarding prime powers and using Abel summation. For the other two terms, omit repeats as in (3), group the first prime against the remaining product, and use dyadic boxes \(m\asymp M,\ n\asymp N'\), with \(MN'\asymp X,\ \min(M,N')\gg X^a\). Multiplicities are bounded. For each interval on \(mn\), Cauchy in m bounds the square of the unweighted-amplitude bilinear sum by
\[
 \ll M\left(MN'+N'\sum_{1\le h\le2N'}\min(M,\|h\alpha\|^{-1})\right).
\]
Indeed the two constraints for n and \(n'\) leave an interval in m. The sum over h is \(O((1+N'/q)(M+q\log(2q)))\) by spacing in blocks of \(\lfloor q/2\rfloor\) consecutive h. Summing \(O(L^2)\) boxes and restoring the smooth amplitude by Abel proves the asserted arbitrary fixed log saving.

**Progressions.** We give details for (1) with w so the square factors and imprimitive characters are accounted for. Use ordinary Bombieri–Vinogradov for the prime term and the multiplicative large sieve for the two longer products, as in [the product-box argument](../../round01/repository/two-shell.md). Let \(D_0=\sqrt X/L^B\). Replacing indicators by ordered counts with denominator \(k!\) costs on one progression at most
\[
 O\left(L\sum_{X^a<p\le\sqrt{2X}}(2X/(dp^2)+1)\right)
 \ll L(X^{1-a}/d+\sqrt X).
\]
Primes dividing d contribute nothing to that progression. This cost sums acceptably for large B. For the principal characters, (3) at \(q=1\) supplies the total; removing factors in common with d costs at most \(O(LX\sum_{p\mid d,\ p>X^a}p^{-1})\) before dividing by \(\varphi(d)\). All these errors are acceptable since \(\sum_{d\le X}1/\varphi(d)\ll L\).

For the remaining characters, by Abel it suffices to estimate the unweighted ordered counts over subintervals with any fixed extra log saving. For each conductor \(f\mid d,\ f>1\), replace the induced characters by primitive ones on all products, **before** taking absolute values on individual characters. A removed product n is divisible by some \(p\mid d,\ p>X^a,\ p\nmid f\) and is coprime to f. The sum over the primitive characters of \(\chi(n)\overline{\chi(b)}\) is
\(\sum_{h\mid(f,n-b)}\mu(f/h)\varphi(h)\).
For each such p and \(h\mid f\), at most \(2X/(ph)+1\) integers are in that class and divisible by p, with bounded multiplicity. Since \(ph\le d\), the total loss summed over d is
\[
 \ll \sum_{d\le D_0}\frac{\tau(d)^2}{\varphi(d)}
       \sum_{\substack{p\mid d\\p>X^a}} X/p
 \ll X^{1-a}L^{O(1)}.
\]
The fixed divisor moments here also follow by Euler products. For unrestricted primitive sums one can now take absolute values, paying
\(\sum_{d\le D_0,\ f\mid d}1/\varphi(d)\ll L^2/f\).
For \(f\le L^J\) use Siegel–Walfisz on one prime with all other factors fixed, choosing the log saving after J.

For larger \(f\asymp R\) use the same bilinear boxes. The sum over these f weighted by \(1/f\), and over primitive characters, of the maximum absolute sum for each product cut is bounded by
\[
 \ll L^{O(1)}\sqrt{MN'(M+R^2)(N'+R^2)}/R
 \ll L^{O(1)}(X/R+X^{1-a/2}+R\sqrt X).
\]
For clarity, separate \(mn\le t\) by truncated Perron at \(\lfloor t\rfloor+1/2\) with real part \(1/L\), height \(X^4\). For \(mn\asymp X\) the pointwise truncation error is \(O(X^{-3})\); even the trivial sum of these errors is negligible. Taking a maximum over t costs only the supremum of its Mellin factor. The common integral kernel has absolute mass \(O(L)\); the factors \(m^{-s},n^{-s}\) preserve bounded coefficients for Cauchy and the two multiplicative large sieves. This proves the estimate, and choosing J,B sufficiently large proves (1) for w.

## 4. Rounding while keeping a small Fourier difference

The available pairs in Y form a matching: because of 2 and 3, all start at \(6j-1\). Mark each edge independently using \(\omega=H/N\le1/3\). The four outcomes, with unconditional probabilities in the right column, are
\[
\begin{array}{c|c}
(1/2,1/2)\ \text{(flagged)}&2\omega\\
(1,0)&\beta(n)-\omega\\
(0,1)&\beta(n+2)-\omega\\
(0,0)&1-\beta(n)-\beta(n+2).
\end{array}
\]
All are nonnegative. For the small-supply variant replace H here by \(\min(H,N/3)\), using no flags if N is zero. On isolated sites take Bernoulli \(\beta(n)\). The expectation at each site is its prescribed marginal. Put \(\log n\) on each unit.

At one frequency the discrepancy from w is a sum of independent centered blocks of size \(O(L)\). Hoeffding, applied separately to both parts and unioned over a grid of \(128X\) points, gives an \(O(\sqrt X L^2)\) bound with probability tending to one. Bernstein's inequality for trigonometric polynomials extends it to the circle (degree at most \(2X\)). The number of flags has mean \(2H\) and variance at most \(2H\), so simultaneously differs from \(2\lfloor H\rfloor\) by \(O(\sqrt X)\) by Chebyshev. Take such a realization. Make the number exact by converting flags to empty pairs or converting unflagged pairs to flags, at cost \(O(\sqrt X L)\) in the same test. Write \(m_0=\lfloor H\rfloor\) (with the modified value throughout in the small-supply variant).

Index the flags by increasing first endpoint n. Use [PFQ](finite-interfaces.md) with ambient size \(2X\) and the three lists \(1,\log n/\log(2X),\log(n+2)/\log(2X)\). For a plus sign put the two arrays on this edge in states \(01,11\) respectively. For a minus sign put them in states \(10,00\) respectively. All other states remain unchanged and each selected entry still weighs \(\log n\). The changes from the halfway array are signed sums of half entries, with a harmless \(e(2\alpha)\) factor for the second endpoint. Their individual norms are
\[
 O\big(L\sqrt{m_0\log(12X/m_0)}\big)=O(\sqrt{X\ell});
\]
this is zero with no flags. Both supports now have equal size, exactly \(m_0\) pairs have been created in the second support and none in the first, and the symmetric difference consists of the \(2m_0\) first endpoints alone. At this stage the two arrays differ by precisely the signed logarithms there.

For either array, deviation from w is \(O(\sqrt X L^2)\) on the full circle. Cutting to J costs at most another \(O(L)\) by convolution with a Dirichlet kernel; cutting to a residue class by the average of additive characters then costs at most one. Therefore (1) persists for large enough B. This single realization is not chosen afresh for each A.

## 5. Matching both prime moments **exactly**

Let s be the common support size and let \(M_{j,i}\) be the sum of \(\log^j n\) there. By §4, (3) at modulus one and partial summation each of \(s-\#(\mathbb P\cap I),\ M_{1,i}-T,\ M_{2,i}-D\) is \(O_A(XL^{-A})\) for all A. In particular \(s\sim X/L\). Consequently
\[
 v_i=M_{2,i}/s-(M_{1,i}/s)^2,\qquad v_*=D/s-(T/s)^2
\]
both tend to \({\rm Var}_{t\in[1,2]}(\log t)>0\) with uniform Lebesgue measure, by PNT. On each support set
\[
 u_i(n)=T/s+\sqrt{v_*/v_i}\,(\log n-M_{1,i}/s).
\]
These weights match T and D by algebra and are \(\log n+O_A(L^{-A})\) uniformly, hence strictly positive. The individual Fourier and progression tests persist: for the latter sum the pointwise errors over at most \(X/d+1\) sites per class.

The norm **between** arrays requires more care. Because adjacent signs cancel, partial sums on the ordered symmetric difference have absolute value at most one. Thus
\[
 M_{1,1}-M_{1,0}=O(1),\qquad M_{2,1}-M_{2,0}=O(L)
\]
by variation, and the two affine slopes differ by \(O(L/s)\). Using the first affine map on both supports costs only \(O(L)\) in total absolute error, since centered \(\log n\) ranges over a bounded interval. Under the common map, PFQ controls the constant and log lists separately. This proves the upper bound of (2). On the symmetric difference the weights have size \(L+O(1)\), so Parseval gives the lower bound. This finishes the construction.
