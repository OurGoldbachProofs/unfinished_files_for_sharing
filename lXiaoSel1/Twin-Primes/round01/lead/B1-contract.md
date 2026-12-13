# R1 / lead — same-scale twin-prime contract

Paper derivation; not a claim of independent audit, formalization, novelty or a proof of twin primes. The target is infinitely many primes \(m\) with \(m+2\) prime. No Hardy–Littlewood asymptotic, algorithmic indistinguishability against all tests, or numerical experiment is required.

**Source.** [Pinned manuscript tree](https://github.com/OurGoldbachProofs/anon-manuscript/tree/76f3916ea011ecc1553b40c7f3267b31eab8b4be/11-rci-hardness-implies-goldbach-and-hl); local pin, README, paper-readable finite contract. We read the hypotheses only. The source takes sieve separation and the advantage estimate as inputs; its displayed regime constants are not proved analytic inequalities there. The interval and exponents below specify our own test case, not a reconstruction of missing Wave 6A parameters.

## 1. Freeze the experiment

For integer \(X\ge3\) let \(I=(X,2X]\cap\mathbb N\), \(R_a=\{m\in I:P^-(m)>X^a\}\), where \(P^-\) denotes the least prime factor. Use fixed \(0<b<c\le a<1/2\). Let

\[
D_1=R_a,\quad P=I\cap\mathbb P,\quad C_1=R_a\setminus P,\quad
D_0=R_b\setminus R_c,\quad A(m)=1_{\mathbb P}(m+2).
\]

Every prime of \(I\) belongs to each \(R\), so \(D_0\) is composite. Distinct from \(m+2\) being prime is \(m\) being prime. \(N(S)=\sum_{m\in S} A(m)\); \(p(S)=N(S)/|S|\) for nonempty \(S\). Write \(B=N(P), T=N(D_1), Z=N(D_0), C=|C_1|>0, D=|D_0|>0\). The common count and rate units used below are

\[
\mathfrak S_2=2\prod_{\ell>2,\;\ell\ {\rm prime}}\left(1-(\ell-1)^{-2}\right),\quad
M_0=X/\log X,\quad t=\mathfrak S_2/\log X,\quad H=tM_0.
\]

These are definitions, not a prediction that \(B\sim H\). The shifted prime \(p=m+2\) lies in \((X+2,2X+2]\); a prime progression for \(d\mid m\) is \(p\equiv2\bmod d\), and for large \(X\) only odd \(m\) contribute. Moving fixed endpoints contributes \(O(1)\) in unweighted counts but must not change the exact finite identity.

## 2. Finite conservation, one-sided version and full slack

For any \(L\le T,\ U\ge Z\), define
\[
 \Delta=p(C_1)-p(D_0),\quad g=L/C-U/D.
\]
Conservation is \(T=B+N(C_1)\), so
\[
 \boxed{C(g-\Delta)=B-(T-L)-(C/D)(U-Z).}\tag{1}
\]
Thus \(\Delta\le\varepsilon<g\) gives \(B\ge L-C(U/D+\varepsilon)>0\). The upper estimate on \(\Delta\) may be negative; no lower estimate is needed. With \(E_1=T-L,E_0=U-Z,E_C=\varepsilon-\Delta\), all nonnegative, the certified lower bound equals
\[
 L-C(U/D+\varepsilon)=B-E_1-(C/D)E_0-CE_C.
\]
This explicitly charges all approximation costs. If the premise holds along an unbounded sequence of \(X\), the witnesses \(m>X\) are unbounded, hence infinitely many. Separate unbounded sets of scales for different premises do not suffice.

In particular \(\Delta<g\) with \(L=T,U=Z\) is **equivalent** to \(B>0\). It is not a way to prove the latter by computing the same quantity twice. With loose bounds it requires more than mere positivity. In contrast the original absolute-value version \(|\Delta|<g\) is equivalent to
\[
 E_1+(C/D)E_0<B<E_1+(C/D)E_0+2Cg,
\]
so it taxes an unnecessary upper tail as well. A strict gap with a fixed positive coefficient of \(t\), when \(C\asymp M_0\), proves a lower bound of order \(H\) on those scales, **stronger** than infinitude. Do not exclude a vanishing positive gap if all other errors can also be reduced.

## 3. What a useful control actually buys

Put \(k=C/D\). A direct estimate of the signed, centered sum
\[
 \mathcal E=\sum_{m\in I} A(m)\,(1_{C_1}(m)-k1_{D_0}(m))
\]
gives \(B\ge L-kU-\mathcal E\). A control can help only by giving a demonstrably tighter estimate on this **joint** linear functional than bounding the two terms separately. If an argument gives merely \(N(C_1)\le V,\ Z\ge W\), then \(\mathcal E\le V-kW\); plugging this in returns \(L-V-k(U-W)\le L-V\). No choice of \(D_0\), even one with many elements, can improve that bound by subtraction alone. Estimating \(N(C_1)\) directly suffices if it is strictly below \(L\).

For any independent approximation \(k_*\), the exact conversion is
\[
 B=T-k_* Z-\mathcal E_*,\qquad \mathcal E_*=N(C_1)-k_*Z .
\]
For \(k_*\ge0\), \(B\ge L-k_*U-\mathcal E_*\). Thus a proxy ratio may be used from the outset, without charging a spurious normalization error, **if the identical ratio is used on both occurrences**. If an estimate for \(\mathcal E_*\) is combined with \(k\), charge \(|k-k_*|U\). This is useful for passing to smoothed or factorized kernels.

For any disjoint shell decomposition of \(C_1\), choose independent \(k_j\ge0\) and controls \(D_{0,j}\) with \(Z_j=N(D_{0,j})\le U_j\); they need not be disjoint. Then
\[
 B\ge L-\sum_j k_jU_j-\sum_j\big(N(C_j)-k_j Z_j\big).
\]
The whole last sum may be bounded from above in one step, preserving cancellation. A worst-shell absolute bound, or a bound on every sign separately, is not required. With weights \(w_1,w_0\), use \(w_1\) on **both** \(P,C_1\) and \(w_0\) on \(D_0\); replace counts and normalizers by corresponding hit masses and masses. Positive composite and control normalizers are required for rate notation. Nonnegative weights define genuine probabilities; positive prime hit mass forces a witness, but a raw count lower bound further requires a uniform upper bound on the prime weights. Signed kernels are not sampling laws.

## 4. Two independent consumers for the conservative BV parameter pack

Set \(a=c=1/8,\ b=1/32\). This subsection records the algebraic consumer; the sieve derivation belongs to the sieve seat and is subject to separate checking. Given, for all sufficiently large \(X\),
\[
 T\ge4.392H,\quad Z\le14.088H,\quad 0<C\le3.62M_0,\quad D\ge12.948M_0,
\]
we have \(g/t\ge4.392/3.62-14.088/12.948>0.1252\). Therefore a proof of the **still open** inequality \(\Delta\le0.12t\) on arbitrarily large such scales would give
\[
 B/H\ \ge 4.392-3.62(14.088/12.948+0.12)>0.0188.
\]
An alternative requiring **no cardinality estimates or random-sampler interface** is \(k_*=1/4\). Then, because \(c=a\), put
\[
 \mathcal J=N(C_1)-\tfrac14 N(R_b\setminus R_a)
 =\sum_{\substack{m\in I\ {\rm composite}\\P^-(m)>X^{1/32}}}
 1_{\mathbb P}(m+2)\left(\tfrac54 1_{P^-(m)>X^{1/8}}-\tfrac14\right).
\]
The same \(T,Z\) bounds give \(B\ge 0.870H-\mathcal J\). Consequently \(\mathcal J\le0.86H\) would suffice and yield \(B\ge0.01H\). These alternative one-sided inputs are not interchangeable without checking constants. The latter is a sum solely over composite \(m\); it is not proved by replacing its inner prime by the conjectural density.

For signed continuous sieve tests, \(\Lambda(m+2)/\log X\) replaces \(A(m)\) in these sums with \(o(H)\) total cost provided \(\sum_{m\in R_b} A(m)=O(H)\), supplied for instance by the upper sieve. Indeed the logarithmic variation on primes contributes \(O(H/\log X)\), and prime powers with exponent at least two contribute \(O(\sqrt{X}\log X)=o(H)\) even by a crude count. Thus the missing signed estimate for \(\mathcal J\) may be sought with a single \(\Lambda\) at scale \(X\mathfrak S_2/\log X\), not merely \(o(X)\).

## 5. Support diagnostic

[Hughes, arXiv:2612.15815v1](https://arxiv.org/html/2612.15815v1), Thm. 3, §2, Thm. 12, Remarks 41–42. For fixed \(a'>0\), \(X^{a'}\) eventually exceeds every amplifier band prime (at most \(\exp((\log X)^\vartheta)\), \(\vartheta<1/2\)). Therefore every member of \(R_b\), including both composite shells just used, has *zero* marked bands. The strong marked-band estimate has an empty consumer on this support. The uniform, weaker estimate does apply after Fourier extraction of \(\Omega\)-layers from the multiplicative functions \(1_{P^->X^{a'}}e^{i u\Omega}\); its \(O(X(\log X)^{-1/2+\eta})\) error is larger than the required \(X/\log X\) scale. This refutes that transfer, not every possible use of the method. Multiplying a shifted value by a forced band factor \(d\) produces forms \(d p-2d\) with growing coefficients divisible by that factor, not the fixed-coefficient theorem.

**Status:** finite statements derived; same-scale positive separation proposed separately; neither required signed estimate nor unconditional infinitude is established.
