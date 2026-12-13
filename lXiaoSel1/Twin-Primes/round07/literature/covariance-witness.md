# R7 / The third-integer covariance survives in the dyadic Boolean witness

**Scope.** This is a separation result for the concrete inequalities below, not a claim that a von Mangoldt identity survives the edit or that an actual prime estimate is false. Source-dependent conclusions use the same preprint inputs as [the R6 transfer](../../round06/literature/third-integer-covariance.md).

## 1. Updated targets

Retain the R6 notation, in particular \(I=(X,2X],\ n=m+2,\ L=\log X,\ M_0=X/L,\ H=SX/L^2\), \(a=.175\), \(m=qh\), \(\gamma\) fixed on each q-cell, \(W=\exp(L^{.24})\), \(Z=\exp(L/(\log L)^3)\), and write \(\mathcal C_\theta(\xi)\) for the normalized covariance in [R6, (6)](../../round06/literature/third-integer-covariance.md). Here the normalizing mass \(N m_K S M_0\) is the same in both tests. By [the improved R6 thresholds](../../round06/lead/handoff.md), the transfer's sufficient **upper** limits are now

* \(.547\) for \(\xi=1\), since \(2.155+.547<2.70230\);
* \(1.225\) for \(\xi=\xi_{2.4}(x_q)\), since \(2.155+1.225=3.38\), using the exact secant in R6 (1).

As in R6, the setup errors are sent to zero **after** taking X large in each fixed setup. Neither required upper estimate is proved.

## 2. A simultaneous construction

Let \(V^*\) be the [R5 clipped witness](../../round05/literature/clipped-witness.md). It keeps the genuine log-prime output \(\theta(n)\) when \(P^-(m)\le Z\). Otherwise the log-sized Boolean label has expectation
\[
 {\mathbb E}V^*(n)=W_Z(n)(1+\lambda(m)),\qquad
 W_z(n)=1_{P^-(n)>z}\bigg/\prod_{p\le z}(1-1/p),\qquad
 \lambda(m)=(-1)^{\Omega(m)} .
\]
After replacing both the output and, where applicable, the adaptive selector by those of this table, the two normalized covariances have limits
\[
 \begin{split}
 \mathcal C_{V^*}(1)&\longrightarrow 2c_2-(c_2+c_3)
                =.94631\ldots,\\
 \mathcal C_{V^*}(\xi_{2.4}(x_q^*))&\longrightarrow
  4\log2+4\int_1^{26/7}\frac{dt}{(1+t)(1+\log t)}-(c_2+c_3)
                =2.74054\ldots .
 \end{split}                                                         \tag{1}
\]
The values are in \((.94630,.94633)\) and \((2.74053,2.74057)\) respectively by [the shell brackets](../../round02/lead/two-shell-independent.json) and R5 quadrature. In particular the excess is **inside** the retained covariance, not in the deleted mean. The assertion means that for every fixed collection of test setups there are simultaneous realizations for all sufficiently large X, with the stated limiting error convention. There is no global prime replacement on all scales.

### 2.1 The proxy main term survives

The only alteration to [R6 (3)](../../round06/literature/third-integer-covariance.md) occurs at \(P^-(qh)> Z\), where \(1_{P^-(h)>W}=1\). Thus in the difference of proxy terms the h-cutoff can be omitted, at cost just the factor \(1/V(W)\ll L\). For any bounded \(\rho_q\), \(X^a<q\le X^{1/2-\delta}\) prime, we have
\[
 \sum_{q,h}\rho_q(V^*(qh+2)-\theta(qh+2))=O_{A,\delta}(XL^{-A})
                                                                     \tag{2}
\]
on the same product interval, to any fixed log accuracy. Indeed:

* The random fluctuation on each progression is \(\ll L^{3/2}\sqrt{X/q}\) simultaneously by [R3 Hoeffding](../../round03/literature/liouville-short-divisor-barrier.md), summable here. Its signed expected term \(W_Z(qh+2)\lambda(qh)1_{P^-(qh)>Z}\) is handled by [R4 (3)](../../round04/literature/localized-parity-models.md) with the cutoff enlargement justified in [R5 §4](../../round05/literature/row-psd-radius.md).
* For \(W_Z-\theta\) restricted by \(P^-(h)>Z\), expand the latter by consecutive Bonferroni orders \(2J,2J+1\), \(J\asymp_A\log L\) sufficiently large. The unsigned gap against \(O(L)\) costs \(\ll XL^{-A}\) by the reciprocal factorial tail and \(X^{1/2-\delta}Z^{2J+1}=X^{1/2-\delta+o(1)}\). For the resulting odd squarefree e with prime factors at most Z, \(qe\) determines q and e and is \(<X^{1/2-\delta/2}\). The \(\theta\) main term \(X/\varphi(qe)\) follows by ordinary BV. The \(W_Z\) main term from the same elementary CRT calculation as R5 §4 is \(Xq^{-1} e^{-1}\prod_{p\mid e}p/(p-1)\). Its relative difference is \(1/q\), negligible after summing. Even e contribute neither label. This proves (2).

In particular the error control in (3) is uniform for the signed or outcome-dependent selectors needed for (1). Thus the **denominator and proxy mass** in the covariance calculation are preserved.

### 2.2 Normalization is still valid, despite the lack of output primality

This check cannot just apply the R6 lemma with \(P^-(qh+2)>X^{.01}\) to fake labels. Extend the elementary [R6 normalization proof](../../round06/literature/third-integer-normalization.md) by letting the cutoffs on \(s,bs+2\) be \(z_1\in\{W,D\}\), \(z_2\in\{Z,D\}\), \(D=X^{.01}\), independently. Keep the sieve depth D, use only primes \(\le\max(z_1,z_2)\), and let \(\nu(p)=1_{p\le z_1}+1_{p\le z_2}\) on this support. Then \(G\asymp\log z_1\log z_2\) by the same truncated-product proof. All group primes are below \(\min(z_1,z_2)\); the three classes remain separate. The factorial moment, rounding and convergence bounds are unchanged. This proves R6 (1) with denominator \(\log z_1\log z_2\).

Now \(\mathbb E V^*\le\theta+2W_Z\). The true part obeys R6 (4); for the additional positive majorant use \(z_2=Z\), paying \(1/V(Z)\ll\log Z\) instead of L. The same three cases (prime h, ordered pair of primes for h, W-proxy h) therefore give the **same** \(O_C(M_0)(\sqrt{A_K/N}+o(1))\) normalization cost in expectation. This bound holds for the simultaneous realization too: take absolute values and replace all \(|\xi_q|\) by their fixed bound C before concentration. Each m has boundedly many such q, the marks are bounded for fixed K, and the coefficient multiplying the independent Boolean variable is \(O_{C,K}(L)\). Hoeffding at \(X/L^2\) gives negligible failure probability. The boundary and thin-row estimates use the R5 row law. For the mesh loss one can repeat the same expectation and concentration argument on lost semiprime slopes without the mark; in fact V* vanishes on all these target three-factor inputs. No deterministic surrogate \(O(L)1_{P^-(n)>Z}\) was used in place of its smaller expectation, which would have incurred a spurious factor \((\log L)^3\).

### 2.3 The projection is still paid

R6 (5) is a theorem about \(\alpha_\gamma(h),\beta_q\) and the erased argument \(b_j(qh-1)\). It does not use any property of the eventual output except the allowed supremum of F. The conditional mean formed from \(V^*\) is bounded by \(2L\) and depends only on b and the fixed cell and j. Consequently (5) removes that mean in precisely the same way. Equation (6) now follows for \(V^*\). Its first scalar and secant scalar are fixed by [R5 (1)–(2)](../../round05/literature/clipped-witness.md) and the scalar identities of R6. This proves (1).

## 3. Which real information is not preserved?

* At this scale the edit is invisible to the signed proxy tests just proved and to the specific tests listed in R4/R5. It is not an exact match to each actual progression count, and it is not asserted to match all residue classes, all shifts or all modulus sizes simultaneously. The projection estimates use the same **actual input** h and q; they test no output label once the projection is zero.
* On \(P^-(m)>Z\) the edit annihilates every odd-\(\Omega(m)\) input. It gives no prime output at a prime input and none at a three-factor input. In particular it does not preserve the target \(x_q\), the true first-moment scalar or their conditional correlations. No known value of these actual scalar quantities is assumed. On \(P^-(m)\le Z\) it is exact.
* It replaces the **support** of the prime indicator: it can mark composites of \(n=m+2\) with no small factor. It does not obey the full von Mangoldt convolution on n, or shared-factor exclusions up to the square root. The distinction can be detected even without knowing a lower bound for twins: in the edited part \(P^-(m)>Z\), a positive proportion of the candidate mass conditional on two prime factors of m is at nonprime outputs, as shown next.
* Let \(\mathcal E_2\) be all input semiprimes in the chosen shell. The expected **number** of marked outputs on \(\mathcal E_2\) is \((2c_2+o(1))H\), concentrated as in R5. Among these inputs with **actual** prime output, the marking probability is \(O(\log Z/L)=o(1)\); their true count is \(O(H)\) by the elementary two-form sieve over q (or the global cap). Hence the expected count in the intersection is \(o(H)\); Markov and the previous simultaneous estimates allow a realization with \(o(H)\) in the intersection. Thus \((2c_2+o(1))H\) marks here are composite. This argument is about the artificial labels, not a prediction on prime pairs.

The resulting separation concerns the normalized covariance at fixed gap 2. It does not imply that restoring the missing support information is impossible.
