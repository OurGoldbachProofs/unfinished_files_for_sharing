# R87b · Positive-spectrum concentration tested on the true rough axes

**Result: opposite behavior for the proposed detector, not an impossibility theorem about all spectra.** Work on the two actual lists before any conductor projection. This is an independent alternative to the offset argument, not a debit on the same term.

## 1. Source and test

I read [QSSXHH/new-paper-drafts @ dd2038c4, lines 81–160](https://github.com/QSSXHH/new-paper-drafts/blob/dd2038c428226add4750f14f8ba83c4c72c4d658/新论文成稿/13_自动序列的Goldbach问题IV：两侧条件的陈氏定理/研究记录/primitive_balanced_crt_spectral_concentration.tex#L81-L160), local blob 0852b44b41e83dfb480358c42a3ebf003f6888ce. This is a research draft, not an external premise of the proof below. The finite convolution density at lines 81–93 is the law of the difference of two independent spectral samples. The source has coefficients \(t(j)=(-1)^{s_2(j)}\); its backwards dyadic transition (112–133) produces a fixed positive drift, a property of **those coefficients**. Lines 135–154 test the mean of frequencies \(2^{6j}\), cut from .03 to .06, and then smooth. A low-degree polynomial occupying tiny Lebesgue mass captures nearly all of their difference law. Lines 185–205 and 225–270 use this to separate two reciprocal arguments before a Weil completion. Neither the source's varying additive targets nor its two full integer divisor labels are assumed to be our fixed gap \(\pm2\) and prime weight.

Let \(L=\log X,\ \ell=\log L\). On \(X<n\le 2X\) let A,C be any two lists, \(|a_n|,|c_n|\le1\), each supported on \(P^-(n)>X^\alpha\) for fixed \(\alpha>0\), each with squared mass at least \(\kappa X/L\) for fixed \(\kappa>0\). In particular take \(P\) and the signed \(f'\) from [R87a §3](matching.md), with \(\alpha=.161\), independently in either slot: both contain all primes with modulus-one coefficient. Write
\[
 d\nu_A(t)=\big|\sum a_ne(nt)\big|^2 dt/\sum|a_n|^2,\qquad
 K_{A,C}=\nu_A*\check\nu_C,\qquad \check\nu_C(E)=\nu_C(-E).
\]
This probability law is nonnegative even for signed lists; its Fourier coefficients need not all be positive when the two lists differ.

**Detector exclusion lemma.** For any distinct positive integer frequencies \(s_1,\ldots,s_m\), arbitrary phases \(\vartheta_j\), and
\(Z=m^{-1}\sum_j\cos(2\pi s_j t+\vartheta_j)\), one has, uniformly,
\[
 \left|\mathbb E_K Z\right|\ll_{\alpha,\kappa}\ell^2/L^2,\qquad
 \mathbb E_K Z^2=\frac1{2m}+O_{\alpha,\kappa}(\ell^2/L^2).                 \tag{1}
\]
In particular for the above source detector with \(m\asymp\log X\), both the unsmoothed cutoff and its nonnegative Fejér smoothing capture **at most** \(O(1/L)\) of K. The same obstruction applies to any statistic of the indicated form with \(m\to\infty\) and fixed positive threshold. More generally for any trigonometric polynomial F,
\[
 \left|\int F\,dK-\int F\,dt\right|
   \ll_{\alpha,\kappa} \ell^2 L^{-2}\sum_{j\ne0}|\widehat F(j)|.             \tag{2}
\]
Thus any proposed bounded positive small-mean substitute capturing constant K mass needs Fourier absolute sum \(\gg L^2/\ell^2\). This last necessary condition alone would not exclude the source's much larger degree allowance.

**Proof.** For \(0<|s|\le X\), both \(n,n+s\) in the support imply the absence of the two roots \(0,-s\) at every prime \(p\le z=X^{\min(.001,\alpha/2)}\). Odd s has no solutions. For even s write \(\nu_p=1\) if \(p\mid s\), 2 otherwise. The dimension-two upper sieve gives
\[
 \#\{\text{eligible }n\}\ll X\prod_{p\le z}(1-\nu_p/p)
 \ll \frac{X}{L^2}\prod_{\substack{p\mid s\\p>2}}\frac{p-1}{p-2}
 \ll X\ell/L^2.
\]
For explicit budget take \(R=z^{10}\) in the elementary Selberg square. Its reciprocal denominator is the inverse of \(\sum_{d\mid\prod_{p\le z}p,\ d\le R}\prod_{p\mid d}\nu_p/(p-\nu_p)\). The retained sum is at least half the full Euler product for large X: after normalization each prime is independently present with probability \(\nu_p/p\) and the expected log product is at most \((2+o(1))\log z\), so use Markov. The standard minimizing coefficients have modulus \(\le\prod_{p\mid d}(1-\nu_p/p)^{-1}\le d\); the CRT floor error summed on the square is at most \(O(R^6)\). For the last product split at \(\log X\); the small primes cost \(O(\ell)\) by Mertens, and at most \(L/\ell\) remaining factors of \(1+O(1/L)\) divide s. For \(|s|>X\) the original shifted overlap is empty. Thus every nonzero Fourier coefficient of \(\nu_A\) or \(\nu_C\) is \(O_{\alpha,\kappa}(\ell/L)\), and those of K are \(O_{\alpha,\kappa}(\ell^2/L^2)\). This argument does not replace primes by a sieve model in the desired signed correlation.

Now (2) follows by expansion. For \(Z,Z^2\) the absolute Fourier sums are at most 1; the zero coefficient of \(Z^2\) is \(1/(2m)\). Apply Markov to \(Z^2\) at the fixed threshold. Nonnegative Fejér smoothing averages translates of the cutoff; each translate merely changes the \(\vartheta_j\), so the estimate remains uniform without a derivative calculation. This proves the lemma.

## 2. A distinct test on the Gauss kernel

On the character index group modulo \(m=p-1\), the normalized first-column Gauss kernel is the discrete transform of \(e_p(-hu)\) on \(U_p\). Its trigonometric interpolant takes modulus one on the m equidistant sample points by Fourier inversion. The discrete positive spectrum on those points is therefore flat, and its difference law is exactly uniform. This kernel test is distinct from (1), which includes the actual input lists. It does not assert flatness for individual masked true rows, or replace a signed average by a positive one.

## 3. Reproducible check and decision

Run *py -3 -B round87/lead/spectrum87.py* (standard library). At \(X=2^{21}\), take \(s=1,64,4096\), zero phases. The exact first and second moments are obtained by the finite shifted sums (not circle quadrature). The normalized laws are unchanged by doubling \(f'\) to keep integer coefficients.

| lists | first moment | second moment | \(2m\) times second moment |
|:--|--:|--:|--:|
| P,P | .00516972 | .17476772 | 1.048606 |
| P,\(f'\) | .00007562 | .16684702 | 1.001082 |
| \(f',f'\) | .00000111 | .16667075 | 1.000024 |

In the mixed case the fractions are \(1904027/25180217832\) and \(39211613549/235015366432\). Three probes are a diagnostic, not the asymptotic argument. The relevant failure occurs before reciprocal completion: the proposed concentrating detector actually misses \(1-O(1/L)\) of the prime-list mass. This is not a failure of the accelerated Thue–Morse draft on its stated input. It does not exclude a new detector using larger Fourier complexity, or a test that uses the character coefficients after projection; those vectors are no longer supported on rough integers. No bound on \(R\) or B changes.
