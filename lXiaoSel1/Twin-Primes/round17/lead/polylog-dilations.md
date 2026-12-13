# R17 — Real parity on an ambient family of polylogarithmic dilations

**Not the desired undilated bound.** This is a paper consequence of [Hughes, arXiv:2612.15815v1, Theorems 12 and 36](https://arxiv.org/html/2612.15815v1#S10), assuming the stated analytic input, not an independent replay of it. We average over **all** positive multipliers of the given parity in a polylogarithmic dyad. In particular the positive proportions below refer to that entire set, not a sparse subset of prescribed marked-prime products. We obtain a negative mean of an actual Liouville sign with actual prime output, and positive proportions of individual multipliers satisfying explicit gates. The gap between the input integer and output prime remains 2; the roughness test is on the quotient, not on the input.

## 1. Statements

Let \(X\to\infty,\ L=\log X,\ z=X^{.265}\), and \(S=2\prod_{p>2}(1-1/(p-1)^2)\). Use a sufficiently large **fixed** C, \(Q=\lfloor L^C\rfloor\), and
\[
 {\cal A}=\{Q<a\le2Q:a\ {\rm odd},\ \lambda(a)=1\},\qquad
 S_a=S\prod_{p\mid a,\ p>2}\frac{p-1}{p-2},\qquad H_a=S_a X/L^2 .
\]
Write \(E_i=\{X<h\le2X:P^-(h)>z,\ \Omega(h)=i\}\), \(i=1,2,3\), counting prime factors with multiplicity. These exhaust this rough interval. Write
\[
 N_i(a)=\#\{h\in E_i:ah+2\ {\rm prime}\},\quad
 T(a)=\sum_iN_i(a),\quad D(a)=N_2(a)-N_1(a)-N_3(a).
\]
On these pairs \(\lambda(ah)=\lambda(h)\), so \(D(a)\) is the actual signed sum. The constants \(c_i=\lim L|E_i|/X\) are
\[
 c_1=1,\qquad c_2=\log(147/53)=1.02014\ldots,\qquad
 c_3=\frac{1}{6}\int_{\substack{u,v>.265\\u+v<.735}}
     \frac{du\,dv}{uv(1-u-v)}=.0975095\ldots .
\]
See [R6](../../round06/sieve/r6-parity-axis.md) for the simplex computation. For every \(\varepsilon>0\), and every sufficiently large fixed C depending on it,
\[
  \limsup_{X\to\infty}\left|
  \frac1{|{\cal A}|}\sum_{a\in{\cal A}}\frac{N_i(a)}{H_a}-c_i
  \right|\le\varepsilon\quad (1\le i\le3).                         \tag{1}
\]
Consequences for sufficiently large fixed C and sufficiently large X:

* The mean of \(D(a)/H_a\) is below \(-.077\); the mean of \(T(a)/H_a\) is between 2.117 and 2.118. This is **not** an assertion about the unweighted average of the ratios \(D(a)/T(a)\).
* At least **0.8%** of \({\cal A}\) have \(D(a)<-.04H_a\); hence the even part is strictly below half there.
* At least **2.8%** of \({\cal A}\) have **both** \(N_1(a)>.05H_a\) and \(N_2(a)/T(a)<.55\). These need not be the same multipliers as in the preceding bullet. The first count is of primes \(h\) with \(ah+2\) prime, **not** twins.

In particular the second and third statements each exhibit many individual a, not just one signed average. There is no passage by continuity to \(a=1\). Indeed for \(a\in{\cal A}\) eventually \(a>1,\ P^-(ah)\le 2Q<z\), so **none** of these inputs \(ah\) is in the original rough shell. Their contribution cannot be added to the R16 lower bound.

## 2. Uniform upper estimate and model

For every odd \(Q<a\le2Q\), uniformly for fixed C, we have
\[
 N_i(a)\le(4c_i+o(1))H_a,\qquad
 \sum_{h\in E_i}\Lambda_w(ah+2)=(c_i+o(1))LH_a,\qquad
 \Lambda_w(n)=\frac{1_{P^-(n)>w}}{\prod_{p\le w}(1-1/p)}            \tag{2}
\]
for \(w=(2L)^B,\ B\ge1\) fixed. Either convention at a prime equal to w is admissible with the matching product. Here \(a\) need not be coprime to a sieve modulus: if an odd prime divides a, there is **no** forbidden class there, so it is simply omitted.

Here are details establishing the degree of uniformity used. For i=1 the needed distribution input is the classical maximal-residue Bombieri–Vinogradov theorem. For i=2,3 take ordered prime tuples and divide by \(i!\); repeated primes cost \(O(X^{1-.265})\) up to fixed factors, also negligible with any fixed log weights. Cover by rectangular boxes with ratios \(1+L^{-10}\), clipping the axes at z. Use lower and upper unions at the product endpoints: the difference contributes \(O_i(XL^{-10}+1)\) tuples by the bounded number of representations of a product. There are only fixed log powers of boxes. The cited masses follow from the PNT and Mertens, equivalently integrating the last prime first over the product interval and then using the reciprocal densities on the other axes. Hyperplane boundaries have zero limiting integral.

On each box use the last prime as one variable \(n\asymp N\), the remaining product \(m\asymp M\) as the other, \(MN\asymp X,\ M,N\gg X^{.265}\); coefficients are bounded. For any fixed \(\epsilon>0\) the absolute sum of the maximal reduced-class discrepancies (principal character removed) for \(d\le X^{1/2-\epsilon}\) is \(O_A(XL^{-A})\), for every fixed A. Indeed write the conductor decomposition \(d=fk\) and impose the coprimalities to k on both sequences. For each k and dyadic \(f\asymp F>L^J\), the multiplicative large sieve on the primitive characters and Cauchy give an upper bound
\[
 \ll\frac1{\varphi(k)}\frac{\sqrt{MN}}F
             \sqrt{(M+F^2)(N+F^2)}.
\]
This uses \(\varphi(fk)\ge\varphi(f)\varphi(k)\). The sum in k loses \(O(L)\), and J can be arbitrarily large according to A. For \(1<f\le L^J\) use Siegel–Walfisz on the last prime, removing at most \(O(1)\) primes dividing k, and use the trivial bound on m. Arbitrary log savings pay for the other factors. This proves the asserted input, with no long-modulus assumption.

All sieve primes are smaller than z, so each odd \(p\nmid a\) has local density \(1/(p-1)\); 2 is automatic. For the prime bound sieve through \(X^{.2}\), with level \(X^{1/2-\epsilon}\), then send \(\epsilon\) to zero. The ordinary dimension-one upper function \(2e^\gamma/s\) in \(2<s<3\) gives 4, since
\[
 \prod_{2<p\le y,\ p\nmid a}(1-1/(p-1))
   \sim S_a e^{-\gamma}/\log y
\]
for \(y=X^{.2}\). The sieve dimension bounds are uniform as omitting primes only decreases the inverse partial products. For the model use the fundamental lemma through w, with the level fixed as above; the ratio of the two local products is \(S_a(1+o(1))\). The factors of a above w alter it by \(1+O((\log a)/w)=1+o(1)\). These prove (2), including the principal terms and the direction of each error.

## 3. Opening a fixed proportion of the whole dyad

Fix the Theorem 36 parameters \(c=2,\ \vartheta=1/4,\ \kappa=1/10,\ A_0=20\); take the resulting fixed \(K=K_0,B,C_\flat\), increasing B to at least 1. Choose a common start \(w_1=C_0\log L\), \(C_0>\max(20,2C_\flat)\), with bands
\[
 {\cal P}_i=\{p:e^{w_i}<p\le e^{2w_i}\},\quad w_i=16^{i-1}w_1.
\]
For any fixed number M these satisfy all the source cutoffs eventually, at **both** scales \(x=XQ+2,\ 2(XQ+2)\), with the same \(w=(2L)^B\). The first K usable bands need not be the first K in order: Theorem 36 allows any K-subset.

Call a heavy if it has factors in at least K of the first M bands. Given any fixed \(\eta>0\), first choose M sufficiently large and then C so large that the fraction of nonheavy a in \({\cal A}\) is at most \(\eta\) for all large X. To see this without assuming a limiting independence law, count \(Z(a)=\sum_{p\in\cup_{i\le M}{\cal P}_i}1_{p\mid a}\) on **all** integers of the dyad. Its mean is \(M\log2+o(1)\), and its variance at most \(M\log2+o(1)\) by the two ordinary floor estimates (take \(C>5\cdot16^{M-1}C_0\)). The expected number of pairs in the same band is at most \(M(\log2)^2/2+o(1)\). For a convenient upper probability on too few occupied bands, put \(Z_i\) for the individual counts. Cauchy gives \(Z^2\le(\#\text{occupied})\sum_i Z_i^2\), with \(\mathbb E\sum_i Z_i^2\ll M\). Thus Chebyshev and Markov bound the exceptional fraction by \(O((1+K)/M)+o(1)\). Transfer to \({\cal A}\) using \(|{\cal A}|\sim Q/4\) (the PNT for the Liouville function, also on odd numbers). Repetitions \(p^2\mid a\) for band primes have fraction \(O(L^{-C_0})\) by the union bound on integers through \(2Q\). Theorem 36's K, B and start constant are fixed before M and C. The implicit constants and eventual thresholds here can depend on M and C.

## 4. Averaging the genuine prime output

On the heavy a we claim, for each i,
\[
 \sum_{a\in{\cal A},\,{\rm heavy}} \frac1{S_a}
   \sum_{h\in E_i}(\Lambda-\Lambda_w)(ah+2)=o(QX/L).             \tag{3}
\]
Select the first K occupied bands J of a and extract a product v of one prime per selected band. Write \(a=vb\) and set \(t=bh\). In the source t is the free cofactor and v is the band product. For relevant b, \(b\le2Q<z\), so b is uniquely recovered as the complete \(\le2Q\) prime part of t and \(h=t/b\). All tests on h (in particular membership in \(E_i\)) are therefore free cofactor tests. Enforce b odd, \((-1)^K\lambda(b)=1\), and test that adding one to the band counts of b on J gives J as first K occupied indices. Use the cofactor factor
\[
 S_b^{-1}\prod_{j\in J}(1+\omega_j(b))^{-1},
\]
where \(\omega_j\) counts the distinct band prime factors, and the prime factors \((p-2)/(p-1)\) on v. Without band-prime squares the reciprocal factors exactly cancel all choices of v and the singular factor is \(S_a^{-1}\). On square exceptions each a has at most \(O_{C,C_0}(1)\) choices since each selected prime exceeds \(L^{C_0}\); even a trivial \(O(L)\) for the summand makes them negligible in (3). All factors are bounded uniformly up to absolute rescaling.

For completeness, the condition \(Q<vb\le2Q\) can be imposed by two Perron integrals at the half-integers \(Q+1/2,\ 2Q+1/2\) with real part \(1/\log X\) and height \(X^4\). The v-prime weights take the extra factors \(p^{-s}\), while \(b^{-s}\) goes in the cofactor. The targets to the power s are bounded, and the integration costs \(O(L)\) in absolute weight. The raw truncation errors are \(O(Q/X^4)\) per term since the nearest relative boundary distance is \(\gg1/Q\); there are \(O_{K,M,C}(QX)\) relevant terms even before this cut, by the bounded number of products dividing a given \(vt=O(QX)\) with \(t=bh,\ h>X\). The two source dyads jointly cover \(ah+2\) without a gap. For each of the finitely many J, the second display of Theorem 12 with the start permitted by Theorem 36 bounds the absolute sum over t of the v-discrepancy by \(O(QX L^{-20})\), also after each twist. This proves (3).

Prime powers of exponent at least two contribute \(O(Q\sqrt{QX}\,L^2)\), more than sufficient. On the prime terms \(\log(ah+2)=L+O_C(\log L)\), and the first bound in (2) pays for this change. Thus the heavy portion of the normalized average is \(c_i\) times its relative size plus \(o(1)\). On its complement (2) bounds the possible error by \(O(\eta)\). Since \(\eta\) was chosen before M,C, this gives (1).

## 5. Numerical consequences and the remaining obstruction

Use (1) with \(\varepsilon=10^{-5}\), absorbing the limiting allowance by doubling it. The earlier simplex bounds \(1.02013<c_2<1.02015,\ .09750<c_3<.09752\) suffice. Set \(Z_a=-D(a)/H_a\). Its mean is \(>.077\), and \(Z_a\le4(1+c_3)+o(1)<4.391\), so the proportion with \(Z_a>.04\) is at least \((.077-.04)/(4.391-.04)>.008\). Likewise \(W_a=(N_1(a)-(9/11)N_2(a))/H_a\) has mean \(>.165\) and is \(\le4+o(1)\). Hence the proportion with \(W_a>.05\) exceeds .028. This event forces \(N_1(a)>.05H_a\) and \(N_2(a)/T(a)<11/20=.55\).

The mean equality does not commute with selecting the one denominator \(a=1\), nor can the individual good multipliers be divided out of the prime \(ah+2\). In particular their existence does not contradict the continuous obstruction for the fixed shell in [two-sided-cycles](../correlation/two-sided-cycles.md). What is missing is precisely a signed bound on the **unmarked** prime output. No fixed positive saving for \(D(1)/T(1)\) is asserted.
