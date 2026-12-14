# R89b · Genuine prime-input transfer and nested Boolean stress tests

**What is paid.** For a true input prime q, all the small labels of [R88e](../../round88/literature/small-vector.md) and a true integer output \(a q+h\), switching its least-prime cutoff from Y to \(Y^4\) retains one quarter of the base mass to total error \(o(H)\) in the common normalized rough score. This uses no hypothesis on the output prime. The remaining result is a **test of the method**. Two coupled fake Boolean outputs satisfy all the R88e transfer equations for one fixed h, all the R88d short signed tests, and a presieve up to Y or \(Y^4\), respectively. In the first table an explicitly detectable band of output composites accounts for \(1.1810467\ldots H\) on the positive semiprime part of \(f'\). Forbidding just this band does not improve the residual: the second table replaces that same mass on other rows. This is not a deletion on true prime outputs, where the band is absent to begin with.

## 1. Genuine inputs, including all small primes

Use \(I=(X,2X]\), \(h=\pm2\) separately, \(L=\log X,\ell=\log L\), \(H=\mathfrak S X/L^2\). Use [R88e §1](../../round88/literature/small-vector.md#1-statement-and-applications) exactly for \(D,A,k,\mathcal L,E_a,V_a,K_a\), notably \(k=\lfloor\ell/32\rfloor\), with **no** input roughness in that vector. Separately put
\[
 u=\ell/\sqrt{\log\ell},\quad Y=X^{1/u},\quad Z=Y^{1/3},\quad
 J_w(n)=1_{\{P^-(n)>w\}},\quad V(w)=\prod_{p\le w}(1-1/p),\quad W_w(n)=J_w(n)/V(w).
\]
Write \(C(a)=\prod_{p\mid a}(p-1)/(p-2)\) for odd a. For either \(w=Y,Y^4\), the **actual** count \(N_a(w)=\#\{q\text{ prime}:a q\in I,\ P^-(aq+h)>w\}\) satisfies
\[
 \sum_{a\in\mathcal L}
 \left|\frac{N_a(w)}{H L V(w)}-\frac{C(a)}{a(1-v(a))}\right|=o(1),
 \qquad v(a)=\log a/L.                                                   \tag{1}
\]
The result is unchanged if \(N_a(w)/L\) is replaced by the sum of \(1/\log(aq+h)\) on those rows. Thus, in a **common** denominator \(HL V(Y)\), \(\sum_a |N_a(Y^4)-N_a(Y)/4|=o(HL V(Y))\). The summand uses absolute value **after** differencing. For a short label a with \(a\le D/A\) the short price in R88e is \(K_a=2C(a)/a\); omitting the correction would give a wrong answer already at \(a=3\).

Here and below a finite collection of other fixed positive powers \(Y^b,\ b\ge1\) can be used in place of \(Y^4\), with \(1/b\) for the survival ratio. This does not allow a fixed power of X.

**Block parameters.** In the upper and lower polynomials of [LD2 (5)–(6)](../../round86/long-divisors/rough.md), take
\(r_0=\lfloor\ell/(\log\ell)^{3/4}\rfloor\). Then \(w^{4r_0+4}=X^{o(1)}\), but \(r_0\log r_0/\ell\to\infty\). Thus both the block remainder (the bound with \(e^{12}6^{k_i}/k_i!\)) and the relative Euler-product gap are smaller than every fixed inverse power of L. Removing primes from the blocks only reduces their upper price. Coefficients have size \(O(1+\ell)\). All estimates that use these two features are for fixed, not varying, requested inverse-log exponents.

**Proof of (1).** In \(q\in(X/a,2X/a]\), an odd prime \(p\le w,\ p\nmid a\) forbids a single reduced residue. Others forbid none; q is odd. Each expanded modulus is \(X^{o(1)}\) and the scale \(X/a\gg X^{.49}\), so the ordinary prime BV error at each of the two common endpoints **for this fixed a** is at most \(O_B((X/a)L^{-B})\) for every B. The same bound applies to turns of partial summation. No shared progression maximum over different a is being estimated. After division by \(V(w)\) the density factor is
\[
 2\prod_{2<p\le w}\left(1-\frac1{(p-1)^2}\right)
     \prod_{p\mid a,\ p\le w}\frac{p-1}{p-2}
 =\mathfrak S C(a)(1+O(L/w)).
\]
PNT at \(X/a\) gives the relative \(O(1/L)\) error in the main term. Now \(C(a)\ll L^{o(1)}\) uniformly by splitting p at L, and \(\sum_{a\in\mathcal L}1/a\ll L^{.140}\) by R88e. This proves (1) and the logarithm-weighted version. The individual proof works for all odd \(a\le2\sqrt X\) as well. Mertens or PNT gives \(V(Y^4)/V(Y)=1/4+O(1/\log Y)\) with summable total price.

## 2. What the two tables simultaneously preserve

Let \(c=V(Y)/(V(Z)-V(Y))\) and \(r=(1+c)J_Y-cJ_Z\), as in [R88d](../../round88/literature/compensated-shadow.md), with the u of §1. For a fixed h and both cutoffs prescribe
\[
 t_w(j)=\mathbb E P_w^*(j)
 =\frac{W_w(j)}{\log j}\{1+\lambda(j-h)r(j-h)\},\qquad \lambda=(-1)^\Omega.
\]
The marginals are \(O(1/u)<1/2\) eventually. In each pair \(6i-1,6i+1\) draw one common uniform variable independently of other pairs. Select the left member for values below its marginal, the right for values above one minus its marginal. Use the same draw for both w. No table has two hits at distance 2, or any hit at \(n+h\) if n is a genuine prime. On \(J_{Y^4}(j)=1\) the later marginal is larger, so every surviving earlier hit is kept.

Use stars on the vector quantities of R88e to mean **only** \(P(n+h)\mapsto P_w^*(n+h)\). With a suitable common realization, for both w,
\[
 \sum_{a\in\mathcal L}\left|V_a^*(w)
   -\frac{(1-\lambda(a)r(a))C(a)}{a(1-v(a))}\right|
 +\sum_{a\in\mathcal L}|E_a^*(w)+K_a-V_a^*(w)|=o(1).                    \tag{2}
\]
This includes the unfiltered labels at 3,9 etc. It is a **single fixed h** construction: a different table is allowed for the other orientation. The common-sign variant of R88d still holds on \(3\nmid n\), including its originally rough vector, but (2) with labels divisible by 3 is not asserted for that common-sign table.

To verify the ingredients:

* For \(M\le X^{1-\eta}\), fixed \(\eta>0\), uniformly on any input interval in I, the formulas in R88d §3 for \(\sum_{M|n}W_w(n+h)\) and \(\sum_{M|n}\lambda(n)W_w(n+h)\) continue to hold with errors \(O_{\eta,B}((X/M)L^{-B})\) for every B. Use \(n=Ml\) first, odd M and l, and then the blocks of §1 on the odd primes \(\le w\) not dividing M. Each product e gives a single reduced class modulo \(2e=X^{o(1)}\). The uncentered BV estimate for \(\lambda(l)\) in [R3 (2)](../../round03/literature/liouville-short-divisor-barrier.md#underlying-uncentered-bv-estimate-for-liouville) applies on \(l\asymp X/M\), and \(\lambda(M)\) is a constant. Price the upper-minus-lower gap by ordinary positive counts of l, not by an assertion of positivity for the signed test. The unsigned density is \(1/\phi(M)\) in units of the original interval length, up to the \(O(L/w)\) relative error from primes \(p\mid M,\ p>w\). The additional normalization \(V(w)^{-1}\ll L\) is harmless. Even M give zero.
* Now impose input \(J_Y\) or \(J_Z\) separately with a second use of the same blocks. If M already contains a forbidden factor the sum vanishes. Otherwise \(Me\le X^{1-\eta/2}\), and the preceding estimates at \(Me\) are uniform, with the unsigned local factor \(\prod_{2<p\le z}(1-1/(p-1))\), \(z=Y,Z\). This is all that [R88d (2)–(3)](../../round88/literature/compensated-shadow.md#3-strengthened-tests-and-the-first-failing-band) require: the square expansion for \(\mu\) and the band proof apply as written. The residual band coefficient \(\tfrac32e^{-\gamma}\log3\) now multiplies this u. The log-weighted unsigned main term holds again for every fixed \(\nu<1\); the \(\mu,\lambda\) sums are tiny up to \(d\le Z\).
* In the first sum of (2), \(q>D/2>w\) for any true q being counted, so \(1+\lambda(aq)r(aq)=1-\lambda(a)r(a)\). Use (1). Independent-pair fluctuations in the prime rows are \(O(\sqrt{(X/a)L})\) simultaneously by Hoeffding, summing to \(o(H)\). The same argument pays all the d and interval-endpoint errors as in R88d.
* For the second sum of (2), [R88e §4](../../round88/literature/small-vector.md#4-the-short-price-and-its-transition) only needs the ordinary main terms for \(d\le D\) at common endpoints and with logarithmic partial summation. The previous unsigned formulas imply exactly these to arbitrary log precision, with \([1]^*=L/\mathfrak S+O(1)\). The short divisor weights do not require independence from the chosen label coefficients.
* In [R88e §3](../../round88/literature/small-vector.md#3-full-sum), the high-\(\Omega\) and high-power exceptions are unweighted. The small-factor case with \([1]\) or the prime-band \(1_{p|n}, A/2<p\le A\), is paid in expectation by the unsigned formula. For the remaining positive upper estimates in R88e (3) and its two-prime variant, use \(t_w(j)\ll u^{-1}J_w(j)\) in place of \(P(j)\). Upper sieve the output only to w instead of \(X^{1/1024}\), a factor \(O(L/\log w)=O(u)\) in the main product, exactly absorbed by the marginal bound. The other root remains screened to \(X^{L^{-1/4}}\) or \(X^{1/1024}\) as appropriate, and \(w<X^{1/1024}\) eventually. The original floor-error bound still applies. Markov pays the finitely many nonnegative exception bounds uniform in the label tests; this yields (2) together with the high-probability estimates above.

All these are output-**tag** tests, not an assertion that the integer output itself is prime. If desired, deleting all nonsquarefree output hits changes the aggregated estimates by less than any inverse power of L times X: there are \(O(X/Y)\) potential such integers, and a fixed divisor-power loss on their input neighbors is absorbed by Cauchy and the usual fixed divisor moments. This optional deletion only preserves **aggregate** short-modulus errors; a relative uniform pointwise estimate for every d after deletion is not claimed.

## 3. A measured obstacle to simply deleting detected composites

Let \(F^+=f'+P\), the positive weighted semiprime part in [R88a](../../round88/literature/composite.md), not an arbitrary nonnegative part of a signed table. Put
\[
  C_F=\int_0^{1/2}\frac{w_F(v)}{v(1-v)}\,dv
       =1+m_*=.78736451013754\ldots
\]
where \(w_F=\tfrac12(1_{(.161,.170]}+1_{(.206,.46]})+1_{(.46,\infty)}\) is the weight on the smaller prime. We use \(w_F\) to distinguish it from the presieve cutoff w.

For all the labels in this sample, \(a=p>X^{.161}>Y\) is prime, hence \(1-\lambda(p)r(p)=2\). The band \(A<p\le\sqrt{2X}\) costs \(o(1)\) by the individual proof of (1) and its prime reciprocal length \(O(L^{-3/4})\). Repeated prime rows have negligible count. Mertens and (1)–(2) therefore give
\[
 \begin{array}{c|c}
 \text{tested rows, counts with weight } F^+\text{ divided by }H & \text{limit}\\\hline
          P_Y^* & 2C_F\\
          P_Y^* J_{Y^4}(\text{output}) & C_F/2\\
          P_Y^*(1-J_{Y^4}(\text{output})) & 3C_F/2\\
          (P_{Y^4}^*-P_Y^*)J_{Y^4}(\text{output}) & 3C_F/2 .
 \end{array}                                                            \tag{3}
\]
The second line uses \(t_Y(j)J_{Y^4}(j)=(V(Y^4)/V(Y))\,t_{Y^4}(j)\) and concentration on the same prime inputs, or directly on the bounded \(F^+\) test. The third line consists entirely of integers with an explicit prime divisor in \((Y,Y^4]\). The fourth is a positive count by the coupling, supported on the complement of the third. Both have limiting size \(1.18104676520632\ldots\), **not** two budget improvements. Each table gives \(R^*=2+m_*+o(1)\) and \(B^*=0\). A true prime output cannot be in the third line. Conversely the same true axis contributes only \(o(H)\) to the intersection with either fake table on this F sample: \(t_w\ll 1/u\) and the true weighted semiprime price is \(O(H)\) by the two-prime upper sieve, so use Markov. The diagnostic separates arithmetic support from passing another soft cutoff. It does not evaluate the true \(R\).

## 4. Replay

Run **py -3 -B nested_check.py** for the finite true-prime sample \(X=2^{20},Y=5,Y^4=625\). At \(h=-2,+2\), respectively, the **twice-weight** raw threshold counts on \(F^+\) are 40,262 / 40,156 before and 11,707 / 11,833 after; the detectable losses are 28,555 / 28,323. The genuine shifted-prime counts in the same units are 9,880 / 9,937. The script checks the finite source-minus-loss-plus-refill identity by exact rationals before logarithmic weighting and verifies a genuine divisor for every lost row. It also prints low and repeated label counts. Asymptotic probabilities need not be admissible at small X; this replay uses raw arithmetic, not a simulation of them.
