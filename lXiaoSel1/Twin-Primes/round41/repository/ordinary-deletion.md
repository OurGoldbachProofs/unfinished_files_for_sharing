# R41b · Genuine semiprime quotients for ordinary multipliers in logarithmic mean

**Scope.** As in [one-deletion](one-deletion.md), use Hughes v1, Theorems 12 and 36, ordinary prime BV, and the upper linear sieve. This variant does **not** require the original multiplier to be a selected product of band primes. It uses ordinary \(1/d\) weight on d. A dyad of bounded ratio, an individual d and in particular d=1 are **not** covered by the conclusion. There is no independence assumption on prime outputs.

## 1. Statement

Use \(L,\ell,H,\mathcal H,\alpha,\beta,\mathcal P_i,b_i,G_h,W_d,M_h(d)\) as in [one-deletion §1](one-deletion.md). Take \(n=N_*\) bands there, so \(n\asymp\ell,\ n<.182\ell\). Write \(B_*=2\prod_{h\in\mathcal H}|h|\). Fix \(0<\rho<1/2\) and let
\[
  1\le D_1<D_2\le X^\rho,\qquad J=\log(D_2/D_1)\ge n L^\beta .
\]
Write \(\mathcal D=\{D_1<d\le D_2:(d,B_*)=1\}\); allowing the left endpoint as well changes nothing. Its reciprocal mass \(V=\sum_{d\in\mathcal D}1/d\asymp_{\mathcal H}J\) by elementary inclusion-exclusion. For \(h\in\mathcal H\) put
\[
 F_{h,i}(d)=\frac1{b_i M_h(d)}
 \#\{p\in\mathcal P_i,\ q\ {\rm prime}:\ X<dpq\le2X,\ dpq+h\ {\rm prime}\}.
\]
Then
\[
 \frac1{nV}\sum_{d\in\mathcal D}\frac1d
       \sum_{i=1}^n |F_{h,i}(d)-1|^2 = O_{\mathcal H,\alpha,\beta,\rho}(n^{-1/2}). \tag{1}
\]
Consequently for \(1-o(1)\) of the logarithmic weight of d, simultaneously for all these h, all but \(o(n)\) bands have \(F_{h,i}(d)=1+o(1)\), and the combined count over the bands equals
\[
                         (1+o(1))\,M_h(d)\,n\log 2 .                 \tag{2}
\]
Within one d and h no quotient is counted twice, as the smaller prime identifies its band and \(q>\sqrt X\). The two factors of the quotient are distinct actual primes. The same d works across h, not necessarily the same quotient. The result is compatible with \(\Pi_h(1)=0\), where \(\Pi_h\) is the normalized prime-quotient count.

## 2. Lifting without changing the original measure

Fix h. Write \(Z=\exp(L^\alpha)\). The terminal function is \(f(a)=\Pi_h(a)-1\), where \(\Pi_h(a)\) counts primes q with \(X<aq\le2X,\ aq+h\) prime, divided by \(M_h(a)\). All terminal arguments below satisfy \(a\le D_2\exp(9nL^\beta)\le X^{\rho+o(1)}\) and \((a,B_*)=1\). As in [one-deletion §2](one-deletion.md), the fixed-a ordinary upper sieve on q has price at most \((4+o(1))/W_a=O_\rho(1)\). This also follows directly from [joint-paths §3](../../round40/correlation/joint-paths.md) since the variable \(X/a\) still exceeds a fixed power of X. Hence f is uniformly bounded. For any \(p\in\mathcal P_i\),
\[
 \frac{M_h(dp)}{M_h(d)}
  = \frac1p(1+O_\rho(L^{\beta-1}+1/Z)),
\]
even if p divides d. Thus uniformly on \(\mathcal D\),
\[
 F_{h,i}(d)-1=\sum_{p\in\mathcal P_i}\frac{f(dp)}{p b_i}
                                   +O_\rho(L^{\beta-1}+1/Z).        \tag{3}
\]

Let the window consist of the union of the n bands. In (1) discard d having a repeated window prime. Their reciprocal mass is \(\ll(1+J)\sum_{p>Z}p^{-2}\ll J/Z\), since the reciprocal mass of multiples of any t is at most \((1+J)/t\) on the interval. Also discard d with at least \(8n\) distinct window primes. The reciprocal mass is at most
\[
    (1+J)\left(\sum_i b_i\right)^{8n}/(8n)!\ll J e^{-c n}
\]
for an absolute \(c>0\), by choosing \(8n\) distinct prime divisors. Both losses are harmless by the boundedness in (3).

Write each remaining d as e times the product of its window primes, where e has no window prime, \((e,B_*)=1\) and
\[
  \max(1,D_1\exp(-8nL^\beta))\le e\le D_2 .
\]
Call this enlarged set \(\mathcal E\). The enlargement only affects an **upper bound on a nonnegative square**. For a vector of counts \(\mathbf m=(m_1,\ldots,m_n)\), let
\[
 w(\mathbf m)=\prod_i b_i^{m_i}/m_i!,\qquad
 A_{\mathbf m}=\prod_i\prod_{j=1}^{m_i}p_{ij},
\]
where the labels are independent with laws \(1/(p b_i)\) as above. Allowing repeated draws here is deliberate. For any squarefree window product, the factorials cancel its permutations exactly in reciprocal weight; for other products the coefficient relative to reciprocal weight is \(1/\prod_p v_p(A_{\mathbf m})!\le1\). The original surviving d are all present with their exact weight in the parent lift with \(|\mathbf m|<8n\). Moreover, writing \(b_*=\sum_i b_i\),
\[
        \left(\sum_{e\in\mathcal E}1/e\right)e^{b_*}\ll J.          \tag{4}
\]
Indeed the part of the exponential series with \(|\mathbf m|\le8n\) has at least half its mass, by the mean of a Poisson variable of parameter \(b_*<n\). Its lift is bounded by the total reciprocal mass on the expanded interval from \(D_1\exp(-8nL^\beta)\) to \(D_2\exp(8nL^\beta)\), intersected with positive integers. The decomposition into the window part and e is unique; this last mass is at most \(1+J+16nL^\beta\). This proves (4) without assuming independence for divisors of a random integer.

For each fixed e and terminal vector \(\mathbf m\), let \(f_{e,\mathbf m}=f(e A_{\mathbf m})\) and let \(P_{ij}\) denote averaging in the single label ij. The numerator of (1), with (3)'s main expression in place of the deviation, after the two discards, is bounded above by
\[
 \sum_{e\in\mathcal E}\frac1e \sum_{|\mathbf m|\le8n} w(\mathbf m)
           \sum_{i,j}\frac1{b_i}\|P_{ij} f_{e,\mathbf m}\|_2^2 .      \tag{5}
\]
Indeed a new prime in band i passes from the parent counts \(\mathbf m-\mathbf 1_i\) to the child counts \(\mathbf m\); the ratio of the old to new weight is \(m_i/b_i\). All \(m_i\) choices of the averaged coordinate have the same norm. This is a change of measure for adding a prime, not a claim that the original d varies freely at fixed scale.

## 3. Controlling every projection missing K different bands

For a choice T of K labelled coordinates in **distinct** occupied bands write \(P_T=\prod_{ij\in T}P_{ij}\). We claim
\[
 \sum_{e\in\mathcal E}\frac1e
 \sum_{|\mathbf m|\le8n} w(\mathbf m)\sum_T
             \|P_T f_{e,\mathbf m}\|_2^2 \ll J L^{-1/4}.             \tag{6}
\]
All implied constants may depend on the fixed Hughes parameters. By the uniform bound on f it suffices to estimate the integrated absolute first power. Use the model, prime-power separation and endpoint shift of [one-deletion §2](one-deletion.md). The model error is \(O(1/L)\) relative per terminal argument, and so is replacing the prime logarithm by L. The model proof uses prime BV on the q interval of size \(X/a\gg X^{1-\rho-o(1)}\); full uniformity follows since \(\sum_{p\mid ah,\, p>w}1/p\ll L/w\). In lifting the discrepancy, write \(a=eA_{\mathbf m}\). Replace \(W_a/G_h(a)\) by \(W_e/G_h(e)\); the relative error is \(O_\rho(n L^{\beta-1}+n/Z)\) since there are at most \(8n\) labels. By positivity of the true and model sums, (4) and \(\#T\le(8n)^K\), these errors combined are
\[
                \ll (8n)^K J(1/L+nL^{\beta-1}+n/Z)=o(JL^{-1/4}).
\]

For the main comparison fix \(\mathbf m,T\) first. In the absolute first moment, or equivalently after inserting bounded signs depending jointly on e and **all the nonselected labels**, the factor \(1/(e A_{\mathbf m})\) cancels exactly with a in \(1/M_h(a)\). The remaining coefficient is
\[
                \frac{W_e}{H L G_h(e)}\prod_i \frac1{m_i!}.
\]
Apply Hughes 12 via 36 with the K selected bands, unit prime weights and shift \(-h\). For its free cofactor
\[
                  t=e q\prod_{ij\notin T}p_{ij}
\]
the prime q is recovered uniquely as the factor above \(\sqrt X\); then e and the multiset of remaining labels are recovered by removing **all** window primes. The number of orderings is at most \(\prod_i m_i!\), even if some labels repeat, so the entire signed coefficient at fixed t after removing \(1/(HL)\) is bounded by 1. In particular the sign has no dependence on the K labels averaged by Hughes. Previously imposed dyad restrictions on d have been dropped in (5), not inserted in this step. Thus the cost for this \(\mathbf m,T\) is
\[
         \ll (XL^{-50}+X^{1/2+o(1)})/(HL)
\]
by the absolute sum in Hughes; the second term covers proper powers and endpoints by divisor bounds. There are at most \(\binom{9n}{n}\le(9\mathrm e)^n<L\) count vectors eventually, and at most \((8n)^K\) choices T each. This proves (6).

## 4. Paying the remaining degrees

Decompose \(f_{e,\mathbf m}\) orthogonally over its labelled coordinates as in [one-deletion §3](one-deletion.md). For a component depending on a subset S, each projection \(P_{ij}\) retains that component exactly if \(ij\notin S\). If S misses labels in at least K distinct bands, its energy is covered by one of the summands of (6); its multiplicity in (5) is at most \(8n/.69\). Otherwise there are at most \((K-1)\max_i m_i\) missing labels, counting all the labels in those fewer than K bands. Accordingly (5) is
\[
 \ll n J L^{-1/4}+
    K\sum_{e\in\mathcal E}\frac1e
            \sum_{|\mathbf m|\le8n} w(\mathbf m)\max_i m_i
 \ll n J L^{-1/4}+O_K(J\sqrt n).
\]
For the last step, extend to the full exponential series; divided by \(e^{b_*}\) the weights are independent Poisson laws of means \(b_i<1\), and the expected maximum is bounded by the square root of \(\sum_i\mathbb E m_i^2\le2n\). Apply (4). Dividing by \(nV\), restoring (3) and the discarded sets proves (1). Markov and Cauchy–Schwarz, with the fixed finite union over h, give (2).
