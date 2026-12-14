# R86 LD1 · The signed strip, an endpoint-neutral switch and one copy of the main term

**Scope.** Paper reduction for each shift separately. No estimate below the final threshold, no new prime-pair theorem. The only distribution inputs used here are classical BV, BFI III and Maynard I; no short-sieve price, near-full Fourier hypothesis or modification of the prime indicator. Modulus masks below concern **d**, not n. Natural logarithms throughout.

## 1. Exact paired sum, normalization and gauge

Take \(X<n\le 2X,\ h\in\{-2,2\}\), let \(P\) be the prime indicator, \(L=\log X,\ \ell=\log L,\ \mathfrak S_2=2\prod_{p>2}(1-1/(p-1)^2),\ H=\mathfrak S_2X/L^2,\ B=H^{-1}\sum P(n)P(n+2)\), as in [R85b](../../round85/lead/upper.md). For \(X>5\) the test \(P(n+h)\) forces n odd. For n>1,
\[
 \Lambda(n)=\sum_{d\mid n}\mu(d)w_c(n,d),\quad w_c(n,d)=c\log n-\log d,
 \qquad
 \Lambda(n)=\sum_{d\mid n,\ d<\sqrt n}(\mu(d)-\mu(n/d))w_{1/2}(n,d).       \tag{1}
\]
Indeed \(\mu*1\) vanishes there and \(\mu*\log=\Lambda\); pairing \(d,n/d\) at \(c=1/2\) kills the possible central term. No squarefree hypothesis on n. Hence
\[
 (HL)^{-1}\sum_n P(n+h)\sum_{d\mid n}\mu(d)w_c(n,d)=B+o(1).               \tag{2}
\]
The prime powers with exponent at least two cost \(O(\sqrt X L^2)\) before division. On primes \(\log n/L=1+O(1/L)\) and \(B=O(1)\) by the elementary two-linear-form upper-bound sieve (also follows from the R85 bounds for the relevant two-prime shell). Switching h changes the unweighted prime-pair sum only at boundedly many endpoints. If only positivity is desired, even the sieve is dispensable: the prime part of (2) is \((1+O(1/L))B+O(1/H)\).

The **neutral gauge** \(c=1\) eliminates the entire \(d=n\) face exactly: its weight is \(\log(n/d)=\log 1=0\), including on twins. This is not an assertion that \(\sum\mu(n)P(n+h)\) is small.

## 2. True short-side main term and moving the cut

Only odd d are considered below; let \(I=(X,2X]\) and put
\[
 A_c(d)=\sum_{n\in I}P(n+h)w_c(n,d)\left(1_{d\mid n}-\frac{1}{\varphi(d)}\right).
\]
The comparison term uses the same count of primes **including** all endpoint conventions; it is a definition, not a claim for each d. For every fixed \(\eta>0,\ A>0\) and \(X^\eta\le D\le 2X\),
\[
 \sum_{d\le D,\ 2\nmid d}\frac{\mu(d)}{\varphi(d)}
       =O_{\eta,A}(L^{-A}),\quad
 \sum_{d\le D,\ 2\nmid d}\frac{-\mu(d)\log d}{\varphi(d)}
       =\mathfrak S_2+O_{\eta,A}(L^{-A}).                               \tag{3}
\]
In fact the Dirichlet series for the first sum is \(\zeta(1+s)^{-1}G(s)\) with
\[
 G(s)=(1-2^{-1-s})^{-1}
 \prod_{p>2}\frac{1-p^{-s}/(p-1)}{1-p^{-1-s}}.
\]
The coefficients of G are absolutely summable with a \(d^{1/4}\) weight: the odd local product differs from one by coefficients of absolute sum \(O(p^{-7/4})\) there. Convolve with \(\mu(j)/j\); for the G-variable below \(\sqrt D\) use the classical zero-free-region PNT for Möbius and partial summation, also with a logarithm. The remaining G-tail costs \(O(D^{-1/8}\log^2(2D))\). The values at zero of the series and its derivative are 0 and \(G(0)=\mathfrak S_2\). Thus each *initial* segment in (3) has normalized model \(1+o(1)\) by the ordinary PNT, while a whole difference of two such segments has model \(o(1)\). These are not multiple credits.

Set \(D_*=\sqrt X e^T,\ \ell\le T\), and \(D_0=\sqrt X L^{-C}\) with C a sufficiently large constant. Then
\[
 \frac{\sum_{d\le D_*}|A_c(d)|}{HL}
 \ll_A \frac{(T+\ell)^3(1+T+\ell+|c-1/2|L)}{L^2}+O_A(L^{2-A})=o(1)
                                                                         \tag{4}
\]
for \(c=1/2,\ T=o(\sqrt L)\), or bounded c with \(T=o(L^{1/3})\). Constants in \(D_0\) depend on A; use \(A\ge 6\). Indeed use BV up to \(D_0\). On \((D_0,D_*]\) use BFI III, as stated in [Fiorilli, Theorem 1.2, pp.1–2](https://arxiv.org/pdf/1108.0439v1#page=2) ([original](https://doi.org/10.1090/S0894-0347-1989-0976723-6)), with \(a=h,\ Q=D_*\le x^{3/4},\ Q'=D_0\), at each **common** end \(x=y+h,\ X\le y\le 2X\). The absolute sum of errors \(\pi(x;d,h)-\pi(x)/\varphi(d)\) is
\[
 \ll X(T+\ell)^2 L^{-3}\sum_{D_0<d\le D_*}\frac1{\varphi(d)}+O_A(XL^{-A})
 \ll X(T+\ell)^3 L^{-3}+O_A(XL^{-A}).
\]
Here the harmonic bound follows by dyadic summation of \(d/\varphi(d)=\sum_{r\mid d}\mu^2(r)/\varphi(r)\). Partial summation uses \(|w_c(X,d)|\ll T+\ell+|c-1/2|L,\ |\partial_y w_c(y,d)|=|c|/y\). Sum absolute values at each common end before integrating; no maximal theorem varying x with d. This proves (4). In particular fix \(T=L^{1/4}\) for **both** gauges. Equations (3)–(4) account for precisely one copy of \(HL\) from \(d\le D_*\).

## 3. Deleting an outer family (two versions, not additive)

Let \(\mathcal M=\{D_*<d\le X^{.518}:2\nmid d,\ \exists u\mid d,\ X^{.037}\le u\le X^{.074}\}\). Then
\[
 \sum_{d\in\mathcal M}|A_c(d)|\ll_A XL^{-A}.                                \tag{5}
\]
Use [Maynard, Primes in arithmetic progressions to large moduli I, Thm 1.1](https://arxiv.org/pdf/2006.06572v2#page=3) with \(a=h,\epsilon=10^{-6}\). Split u dyadically and bound pairs \(u,d/u\) by the two upper endpoints with exponents \(a_1=\log_X u+O(1/L)\) and \(a_2=.518-\log_X u+O(1/L)\). The left exponents in (1.3)–(1.5) are at most
\[
 2(.518)-.037=.999,\quad 7(.518)+5(.074)=3.996,\quad 19(.518)+.074=9.916
\]
up to \(O(1/L)\), strictly below the three allowed bounds. Absolute values permit overcounting divisors; increase the accuracy by three log powers for the bins and (4)'s weight transfer. A missed d inside this range must have the product of **all** prime factors \(\le X^{.037}\) (with multiplicities) \(< X^{.037}\), else stop their prefix when first reaching \(X^{.037}\). Its other primes exceed \(X^{.074}\), hence number at most six. This is only a necessary condition.

For a **raw**, not centered, deletion take the smaller set \(\mathcal J\subset\mathcal M\) of d having a prime in \((X^{.065},X^{.071}]\). Then
\[
 \sum_{d\in\mathcal J}\mu(d)\sum_{md\in I}P(md+h)w_c(md,d)\ll_A XL^{-A}.          \tag{6}
\]
To (5) add the model estimate: expand “at least one” by inclusion-exclusion. A product r of k distinct marked primes has \(1\le k\le7,\ r\le X^{.497}\) since \(8(.065)>.518\). In \(d=rt\), the interval has lower endpoint \(D_*/r\ge X^{.003}\). Enforce \((r,t)=1\) for nonzero Möbius. Dropping that restriction after splitting the coefficients costs \(O(L^2 X^{-.065})\) per r before the \(1/\varphi(r)\) factor, by summing \(1/\varphi(pj)\le1/(\varphi(p)\varphi(j))\) over marked \(p\mid r\). The remaining t-sums satisfy (3), with cancellation of the two constants. Finally \(\sum_r1/\varphi(r)\ll1\) by Mertens for the fixed power band. This proves (6) without assuming that a partial model over all of \(\mathcal M\) vanishes.

## 4. Two exact targets up to o(1)

All sets below are restricted to odd d at most \(2X\). For the neutral gauge define
\[
 \mathcal D_h=-\frac1{HL}\sum_{\substack{d>D_*\\d\notin\mathcal M}}\mu(d) A_1(d),\qquad
 \mathcal D_h^{\,r}=-\frac1{HL}\sum_{\substack{d>D_*\\d\notin\mathcal J}}\mu(d)
     \sum_{\substack{3\le m\le 2X/d\\md\in I}}\log m\ P(md+h).                    \tag{7}
\]
Then
\[
 B=1-\mathcal D_h+o(1)=1-\mathcal D_h^{\,r}+o(1).
\]
The centered form uses (3) for the entire model and (4),(5) for errors. The raw form uses (3),(4) on the initial segment and (6). In the latter, every surviving m is odd and \(m\le 2\sqrt X e^{-T}\). Real primality is tested **at the product plus h**. A prime d near \(X/m\) with \(m\) fixed and odd is not covered by (5): for it \(\mu(d)=-1\) and the raw debit has positive sign. Positive Möbius d offsets it. Taking absolute values or replacing the m-axis by a random rectangle is not justified.

For example \(\liminf\mathcal D_h^{\,r}\le .99\) would imply \(\limsup B\ge .01\); any fixed deficit below 1 is sufficient. This is an **open** signed-tail bound. It is neither an estimate of, nor an addition to, R85b's \(R=[f',P]_h-m_{f'}+o(1)\); in particular .71457 is not a threshold here. The two gauges give the same endpoint information because the difference of their complete divisor sums is zero and their short/model terms already match. Subtracting them gives no further saving. The method uses dispersion theorems about primes in fixed residue classes, not the parallel near-full Fourier route.

## 5. Exact source and sample checks

* [R80 coverage, lines 35–40](../../round80/repository/main/coverage.md) and CGandGameEngineLearner/goldbach-proofs at [b7915e0f, UnconditionalShort.lean L10957–10975](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/TwinPrimes/UnconditionalShort.lean#L10957-L10975) concern \(X<p<51X/50,\ n=p+2\), a \(\log p\) weight, \(c=0,\ d\le X^{1/3}\). [DivisorBridge L160–184](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/TwinPrimes/DivisorBridge.lean#L160-L184) still needs a long margin. The exact task [L-twin-primes-long-margin](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/research/problems/twin-primes/routes/04-divisor-split/tasks/L-twin-primes-long-margin.json) is not a proof of the hypothesis. Our classical argument also works on that interval: shift the common end(s) by 2, transfer the extra logarithm by partial summation, divide by \(\mathfrak S_2 X/50\) rather than \(HL\), keep \(T=L^{1/4}\). Thus moving the cut there gives the *same* \(\mathfrak S_2/50\) per X, never an extra \(\mathfrak S_2\).
* [R82 unlocked toolkit](../../round82/lead/unlocked-toolkit.zh.md) uses a factorization mask on **n**, not on d. Multiplying its conclusion by a mask selecting divisors from (5) would need a new argument. Even \(\sum_{d\mid 15,d<\sqrt{15}}\mu(d)w_{1/2}(15,d)=\log3\) with \(15+2=17\) prime: the complementary half equals \(-\log3\). At \(n=9,\ h=2\), \(\Lambda(9)=\log3\) although n is not a prime. Neither dropping the complementary side nor assuming squarefree n is exact.
* Local replay: run **py -3 -B ledger_check.py** here. The formal-log identity checks are integer exact, the dyadic ledgers are finite floating-point checks, and the finite choices of cut are not claims of distribution at small X. No Lean run or external code.
