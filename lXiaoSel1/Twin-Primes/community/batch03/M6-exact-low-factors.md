# M6 · Exact small-factor profiles opposite a real semiprime

**Independent lower bound for review.** This is a one-sided distribution application to genuine integer pairs, not the missing lower bound for \(Z^\circ\). The exponent test comes from [Pascadi, Prop. 4.4, (4.15)](https://arxiv.org/html/2505.00653v2#S4). A lower sieve on a quotient gives an exact distinct-factor count without a combinatorial overcount. The small-scale and presieve parameters below are proof parameters only; the integer event does not depend on them.

## 1. Statement

Use the weighted bracket of [M4 §1](M4-two-composites.md) with positive shift 2. Fix \(1/3<a<b<1/2\) and let F indicate a product of exactly two primes whose smaller prime lies in \((X^a,X^b]\). Fix a positive integer k and \(0<v<w\). Write \(E_{k,v,w}(j)=1\) if exactly k prime factors of j counted with multiplicity are at most \(X^w\), those k are distinct and all exceed \(X^v\). All remaining prime factors must exceed \(X^w\). Put
\[
 \Theta=\min(1-b,(2+3a)/5),\quad c_F=\log\frac{b(1-a)}{a(1-b)}.
\]
If \((k+2)w<\Theta\), set \(s_0=\min(3,\Theta/w-k)>2\). Then
\[
 \boxed{\displaystyle
 \liminf_{X\to\infty}\min\{[F,E_{k,v,w}],[E_{k,v,w},F]\}
 \ \ge\
 c_F\,\frac{\log^k(w/v)}{k!}\,\frac{2\log(s_0-1)}{s_0 w}\ >0.}        \tag{1}
\]
Here k, a, b, v, w are fixed before X goes to infinity; there is no uniformity in k. Both endpoints really are composite: the k selected primes have product at most \(X^{kw}=o(X)\), so the quotient cannot be 1. All logarithms are natural. In particular this is not obtained from nonnegativity of any putative prime count.

## 2. A pointwise lower expression

Choose \(2<s<s_0\), then \(\theta\) with \(\max(b,(k+s)w)<\theta<\Theta\). Choose a small positive \(\tau\) so \(b+\theta+\tau<1\), \(5(\theta+\tau)-3a<2\), \(\tau<a\). Choose an integer \(K\ge50\) large, \(\xi=\tau/(20K)<v\), \(y'=X^\xi,\ z'=X^w\). All of these parameters are fixed in a single application as X grows.

The selected product d ranges over squarefree products of exactly k primes in \((X^v,z']\). Uniqueness of factorization gives the exact formula
\[
            E_{k,v,w}(j)=\sum_{d\mid j}1_{P^-(j/d)>z'},              \tag{2}
\]
where the d sum here and below is restricted as just described. Crucially the coprimality of d and \(j/d\) follows only **after** requiring the quotient to pass. On the right one must test primes dividing d again.

For the odd quotient \(q=j/d\) split small primes \(2<p\le y'\) from \(y'<p\le z'\). The opposite endpoint is odd, so the quotient is indeed odd. On the first band let \(U,E\) be [R11 §2](../../round11/sieve/fixed-double-rough.md)'s upper polynomial and nonnegative pointwise error, at orders \(2(K+j')\) and \(2(K+j')+1\) in the \(j'\)-th geometric band. Thus \(0\le U-I_{\rm small}\le E\). Both expansions have coefficients bounded by one on moduli \(r_0\le X^{(4K+6)\xi}<X^{\tau/2}\), and under density \(1/(p-1)\) their mean and error satisfy
\[
 V_1(y')\le \mathbb E U\le(1+\Delta_K)V_1(y'),\quad
 \mathbb E E\le\Delta_K V_1(y'),\qquad
 \Delta_K=4\cdot3^{24}\frac{8^{2K+1}}{(2K+1)!}.
\]
The proof for varying fixed K is the identical geometric tail bound there.

On the second band use the **lower** Rosser polynomial \(B(q)=\sum_{r\mid q}\lambda^-_r\) with \(r=p_1\cdots p_\ell,\ z'\ge p_1>\cdots>p_\ell>y'\), coefficient \((-1)^\ell\) precisely when \(p_1\cdots p_j p_j^2<X^{sw}\) for every even j, and zero outside the support; \(\lambda^-_1=1\). Summing omitted subsets by their first failed even prefix gives \(B\le I_{\rm large}\) as in [R13 §2](../../round13/sieve/rosser-sign.md). The correct lower inequality is
\[
  I_{\rm small} I_{\rm large}\ \ge\ U B-E .
\]
Indeed \(U\ge0\), \(I_{\rm large}\le1\). No product of signed lower sieve weights occurs. Under \(d\mid j\) the congruence \(r_0r\mid j/d\) is exactly \(d r_0r\mid j\), **even if** d and r have a common prime. This feature prevents extra copies of the marked primes from escaping the test.

## 3. Placing the whole modulus, including repeated primes

On true semiprime boxes for F choose the smaller prime as the Siegel–Walfisz axis of dyadic size N with \(u=\log_XN\in[a,b]+o(1)\), as in [M5 §3](M5-switching.md). Use inner boxes with nonnegative smooth weight bounded below by its infimum. Loss of F mass is \(o(X/L)\) and can be discarded on the actual positive left side, **before** any minorant is inserted. The mass of the full support in \(X/L\) units tends to \(c_F\) by PNT and partial summation. Either orientation uses a reduced shift \(\pm2\).

List the k selected primes in decreasing order, then the \(\ell\) sieve primes in decreasing order. There is **no global order** between lists. For every current prime p the preceding product times \(p^2\) is at most \(X^{(k+s)w}\):
* Within the selected list the upper bound is \(X^{(k+1)w}\).
* For the first sieve prime it is \(X^{(k+2)w}\). For even sieve positions use the stronger local cube test, and for odd positions after the first use the preceding even test and descent within the sieve list.

Assign the list greedily to two bins of capacities \(NX^{-\tau}\) and \(X^\theta/(NX^{-\tau})\), each at least 1. If neither had room, the preceding product times \(p^2\) would exceed \(X^\theta\). Append the small label \(r_0\) to the first bin; take a unit third bin. Up to fixed factors the first exponent is at most \(u-\tau/2\), while the other two constraints of (4.15) have exponents
\[
 u+\theta+\tau\le b+\theta+\tau+o(1)<1,\qquad
 5(\theta+\tau)-3u\le5(\theta+\tau)-3a+o(1)<2 .
\]
Choose the analytic \(\varepsilon>0\) sufficiently small after fixing these margins.

Freeze the assignment on one witness of each occupied ordered dyadic cell before separating the inequalities as in [R2 §4](../../round02/repository/pascadi-upper.md). Each dyadic cell changes the products by fixed factors only. The crossed inequalities are only the ordering inside each list and the even-prefix conditions of the second. Half-integer tests on integer left sides and log mesh \(X^{-10}\) furnish the same finite Fourier separation with \(L^{O_{k,\xi}(1)}\) total cost including all dyads. For a fixed bin product the small label is uniquely determined. Its large primes can be assigned to the two internally ordered sublists in at most a fixed factorial number of ways, allowing equalities **between** lists. Divide out that bounded multiplicity for the distribution theorem and restore it afterwards. No pairwise coprimality restriction on the three modulus groups is needed in (4.15). The E-only term uses the same argument with the second list empty. Thus the signed discrepancy has arbitrary fixed log saving. The distribution theorem is applied to the semiprime input, not to the unknown primality of a shifted integer.

## 4. A lower main term with no multiplicity price

All input primes exceed \(X^b\) or are in the selected input interval above \(X^a\) for large X, while \(w<\Theta/3<a\). Thus the coprime mass equals the full F mass. In the principal term
\[
 \frac1{\varphi(d r_0 r)}
  =\frac{1+O_k(1/y')}{\varphi(d)\varphi(r_0)\varphi(r)}
\]
uniformly: each prime common to the two large lists inserts \(1-1/p\), and there are at most k such primes. Summing this error absolutely loses \(O_{k,v,w,\xi}(1)\) in the two large harmonic sums by Mertens and \(O(L)\) for the small label. This is \(o(1/L)\) per input. The d sum therefore contributes \(\log^k(w/v)/k!+o(1)\), by ordered distinct selection and negligible repeated prime harmonic mass. There is no further division by the maximum number of possible markings: exactly one d survives in (2).

For the remaining lower polynomial write \(V_1(x)=\prod_{2<p\le x}(1-1/(p-1))\). The independent-model principal term satisfies
\[
 \liminf \frac{\sum_r\lambda^-_r/\varphi(r)}{V_1(z')/V_1(y')}
 \ \ge\ f(s)=\frac{2e^\gamma}{s}\log(s-1)>0 .
\]
Indeed replacing \(1/(p-1)\) by \(1/p\) on this fixed-power band costs \(o(1)\) in the absolute harmonic comparison. The even first-failure formula of [R13 §5](../../round13/sieve/rosser-sign.md), scaled with \(\beta=w,\ \sigma=sw\), subtracts only the truncated nonnegative failure integrals. Extending the integrals down to exponent zero lowers the answer to \(1-\sum_{j\ge1}R_{2j}(s)=f(s)\), whose displayed formula follows from \((s f(s))'=2e^\gamma/(s-1)\) on \(2<s<3\). This comparison does not assume uniformity in the lower cutoff.

Use the positive limiting lower value with \(\mathbb E U\ge V_1(y')\), and subtract \(\Delta_K V_1(y')\) for the E term. Since \(V_1(X^\nu)\sim S e^{-\gamma}/(\nu L)\), the coefficient in (1) after dividing by \(c_F\log^k(w/v)/k!\) is at least
\[
                  \frac{2\log(s-1)}{sw}
                          - \frac{e^{-\gamma}\Delta_K}{\xi}.
\]
First take the liminf over X at fixed parameters. Then let \(K\to\infty\); the second term vanishes, since \(1/\xi=20K/\tau\). Finally let \(s\uparrow s_0\). Neither d nor the counted event changes in these limits. This proves (1).

## 5. Disjoint application to the positive switching statistic

Take \(a=.36,\ b=.37\), so \(\Theta=.616\). For positive **odd** \(k\le298997\) put
\[
 t_1=.0005,\qquad t_k=\min(.005,.2/(k+2))\quad(k\ge3),\qquad
 v_k=\frac{.598+t_k}{k+2},\quad w_k=\frac{.598+2t_k}{k+2}.
\]
Then \(v_k>1/500000\), \(w_k<.2\), \(kw_k<.598\), and \((k+2.05)w_k\le.61408<.616\). The intervals \((v_k,w_k]\) are pairwise disjoint in decreasing order, since \(2t_{k+2}(k+2)\le.4<2\cdot.598\). A true \(E_{k,v_k,w_k}\) carries a witness of the [M5](M5-switching.md) low weight \(D_0\): take its k selected primes in decreasing order. Every earlier odd cube exponent is at most \(kw_k<.598\). At k it is \(>(k+2)v_k>.598\), and the last prime is the true least. By the odd first-failure identity this pays at least 1. In fact here the high factors above the band need not be absent from the sieve; the witness excludes only smaller factors.

Consequently an explicit positive part of the trimmed M5 statistic is
\[
 \liminf\sum_k([F,E_{k,v_k,w_k}]+[E_{k,v_k,w_k},F])
 \ \ge\ 2c_F\sum_k\frac{\log^k(w_k/v_k)}{k!}\frac{.047}{w_k}>0       \tag{3}
\]
by using \(s=2.05\) in §4 and \(2\log(1.05)/2.05>.047\). The two orientations are disjoint since F lies in \(C_0\) and all these exact profiles lie below exponent .2. The possible k here make one uniform *task*, not thousands of artificial variants. The contribution is small and is **part of**, never a bonus on top of, the true mixed terms in M5. The finite test m6_check.py verifies the profile and bin inequalities, including repeated-prime re-selection. No estimate of these small regions pays the full 4.779 requirement.
