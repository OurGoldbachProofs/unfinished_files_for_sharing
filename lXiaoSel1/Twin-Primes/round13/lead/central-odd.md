# R13 · Central complementary Möbius weights: both sides odd, composite, no dominant prime

**A paper reduction, not a proof of a positive lower bound.** This uses a narrow but smooth moving cutoff centered at the actual integer's square root. It differs both from truncating the complete logarithmic convolution and from a fixed-power presieve. It uses no GRH and makes no assertion about priority. All limits take the transition width fixed.

## 1. The inputs and the question

The old-library starting points are GL-T0022, L.-K. Hua, [A Direct Attempt to Goldbach Problem](https://doi.org/10.1007/BF02107617), 1989, pp. 1–2 (1.1), (1.3)–(1.5), and GL-A0036, C.-D. Pan, *A New Attempt on Goldbach Conjecture*, 1982, pp. 555–560, specifically (5)–(7) and (14)–(17). See [the source-specific study](../sieve/hua-pan.md). We take from Hua the unlogged finite Möbius inclusion-exclusion, and from Pan the decision to leave the two residual coordinates multiplied together at the **specified** target. Neither paper is quoted for a difference-two conclusion; the reflection is removed and the finite weights changed. No potentially misprinted normalized main term is used here.

The key near-square-root input is [Bombieri–Friedlander–Iwaniec I](https://doi.org/10.1007/BF02399204), Acta Math. 156 (1986), p. 250, theorem added in proof (old-library GL-W0022). We checked the printed display on the local scan, SHA-256 f11bb9d93a1d806546daa9a68b351af0f37c26994dd34159cfef04b11234f048. For fixed nonzero a and fixed \(A>0\) it bounds
\[
 \sum_{\substack{k<\sqrt x(\log x)^A\\(k,a)=1}}
 \left|\pi(x;k,a)-\operatorname{li}(x)/\varphi(k)\right|
 \ll_{a,A} x(\log\log x)^C/(\log x)^3.
 \tag{BFI}
\]
This is not Theorem 10 at level \(4/7\). It supplies absolute discrepancy at a *common* endpoint, not maxima at a different endpoint for each k. For the double term we use [Bettin–Chandee Thm 1 (1.2)](https://arxiv.org/pdf/1502.00769#page=2) as in [R9 §§3–4](../../round09/lead/power-fibers.md).

Let \(X\to\infty,\ I=(X,2X],\ L=\log X,\ n=m+2\). Put \(S=2\prod_{p>2}(1-(p-1)^{-2}), H=SX/L^2\). Fix a nonnegative smooth V compactly supported in (1,2), of integral one, and write \(B_V=\sum_{m\in I}V(m/X)1_{\mathbb P}(m)1_{\mathbb P}(n)\). For each endpoint choose, independently, a fixed smooth nonincreasing real W with
\[
  W(x)+W(-x)=1,\qquad W(x)=0\ (x\ge c),\qquad W(x)=1\ (x\le-c),
   \qquad 0<c<\tfrac14\log2 .
\]
Set
\[
 A_W(j)=\mu^2(j)\sum_{d\mid j}\mu(d)W(\log(d/\sqrt j)).
\]
Use the following set separately at the appropriate endpoint:
\[
 \mathcal O_c=\{j\text{ odd squarefree composite}:\ \Omega(j)\ge3
 \text{ odd},\ P^+(j)< e^c\sqrt j\}.
\]
Then
\[
 \boxed{\quad B_V=
    \sum_{\substack{m\in I,\ m\in\mathcal O_c\\
                    m+2\in\mathcal O_{c'}}}
          V(m/X) A_W(m)A_{W'}(m+2)+o(H).\quad}                   \tag{1}
\]
Here \(W'\) denotes the independently chosen second cutoff, not a derivative. In particular a positive fixed fraction of H on the right along unbounded X would suffice. **We do not have this estimate.** By contrast the bound from below by \(-o(H)\) follows automatically and is not a lower bound for infinitely many primes.

## 2. Exact support and signs

Write \(P(j)=1_{\mathbb P}(j)\). Large primes have \(A_W=1\). On squarefree \(j>1\), pair \(d\) with \(j/d\). For even \(\Omega(j)\), the two Möbius signs coincide, so \(2A_W(j)=\sum_{d\mid j}\mu(d)=0\). If \(j\) is composite and \(p=P^+(j)\ge e^c\sqrt j\), the divisors containing p have weight zero, those not containing p have weight one, and the sum is \(\sum_{d\mid j/p}\mu(d)=0\). We removed nonsquarefree integers **in the definition**, not by falsely calling them sparse.

On \(j=p_1p_2p_3\) with \(p_1<p_2<p_3\), let \(x_i=\log(p_i/\sqrt j)\). Pairing divisors gives
\[
 A_W(j)=4-2\sum_{i=1}^3W(x_i)\in[-2,0]
\]
for sufficiently large j: \(x_1\le-\log j/6\), and \(x_2+x_3=-\log p_1<0\) gives \(W(x_2)+W(x_3)\ge1\). The three-by-three part of (1) is nonnegative. Every negative summand has **at least one side with five or more prime factors**. Not every higher-order coefficient has the same sign.

Small checks with \(c=.01\), for which no divisor below hits the transition:
* \(355=5\cdot71,\ 357=3\cdot7\cdot17\): weights \(0,-2\); the two-factor weight vanishes.
* \(663=3\cdot13\cdot17,\ 665=5\cdot7\cdot19\): weights \(-2,-2\), giving \(+4\).
* \(33495=3\cdot5\cdot7\cdot11\cdot29,\ 33497=19\cdot41\cdot43\): weights \(2,-2\), giving \(-4\). On the left the partial counts by subset size are \(1-5+8-2=2\).
* \(103,105\) have weights \(1,-2\); a prime is subtracted exactly in the residual, so this is **not** a term of (1).

## 3. Square truncation and one-prime terms

Write \(R=L^{400}\). Replace \(\mu^2(j)\) in each A by \(\sum_{\ell^2\mid j,\ \ell\le R}\mu(\ell)\). The exceptional set has size \(O(X/R+\sqrt X)\) on either side by the union bound. Both original and truncated A are bounded by \(\tau(j)^2\). By two applications of Cauchy and \(\tau^8\le\tau_{256}\) the error in any of the mixed or double sums is
\[
 \ll \sqrt{X/R+\sqrt X}\sqrt{X L^{255}}.
\]
This is \(o(H)\) with our choice of R. The precise exponent has no other significance.

Group the divisor labels into \(k=[d,\ell^2]\). For a nonzero coefficient d and \(\ell\) are squarefree. Thus k has no cube divisor, \(\ell=\prod_{p^2\mid k}p\) is uniquely recovered, \(k=\ell^2 v,\ (v,\ell)=1\), and \(d=uv,\ u\mid\ell\). On odd inputs only odd k occur. The grouped coefficient at a real \(j\asymp X\) is exactly
\[
 a_k(j)=\mu(\ell)\mu(v)\sum_{u\mid\ell}\mu(u) W(\log(uv/\sqrt j)).
 \tag{2}
\]
It is zero unless \(k\ll\sqrt X R^2\), and every fixed derivative in \(\log j\), including order zero, is bounded by \(O_{W,r}(\tau(\ell))=L^{o(1)}\) since \(\ell\le L^{400}\). In particular the total variation after multiplying by V is \(L^{o(1)}\), not \(L^{800}\). This is the purpose of smoothing on the logarithmic ratio rather than imposing a sharp movable cutoff.

For later use, uniformly in \(j\asymp X,\ K\le X^3\) and \(g(v)=1/v\) or \(1/\varphi(v)\), we have
\[
 \sum_{(k,K)=1} a_k(j)g(k)\ll_{W,N} L^{-N}
       \quad\text{for every fixed }N.                             \tag{3}
\]
The sum is over odd k throughout. Expand (2), fix \(\ell,u\), and use the inner sum of \(\mu(v)g(v)\) over \((v,2K\ell)=1\), weighted by \(W(\log(uv/\sqrt j))\). Its transition is at size \(\gg\sqrt X/R\). For a proof put \(C=2K\ell\) and factor its Dirichlet series as \(\zeta(1+s)^{-1}\sum b(t)t^{-s}\). At \(p\mid C\) the latter local factor is \((1-p^{-1-s})^{-1}\). Away from C the latter is 1 for reciprocal v, or \((1-p^{-s}/(p-1))/(1-p^{-1-s})\) for reciprocal totient. The latter correction is absolutely summable with \(t^{1/4}\) moment, uniformly away from C, by geometric expansion. Hence \(\sum |b(t)|\ll L^{O(1)}\), \(\sum |b(t)|t^{1/4}\le X^{o(1)}\); the primes of C cost respectively \(\prod_{p\mid C}(1-1/p)^{-1}\ll L\) and \(\prod_{p\mid C}(1-p^{-3/4})^{-1}=X^{o(1)}\). For \(t\le X^{1/8}\) the PNT with arbitrary log savings applies by partial summation to \(\mu(v')/v'\) at the new cutoff \(\sqrt j/(ut)\gg X^{1/3}\). The larger t cost \(O(LX^{-1/32+o(1)})\). Sum using \(\sum_\ell \mu^2(\ell)\tau(\ell)g(\ell^2)<\infty\). This proves (3). Also \(\sum_k|a_k(j)|/k\ll_W L^{1+o(1)}\).

Apply (BFI) at residue \(+2\) to the prime n when \(k\mid m\), and at \(-2\) to the prime m when \(k\mid n\), always with odd k. Take for example \(A=805\). Partial summation of (2) against \(V(m/X)\) at common endpoints gives total discrepancy \(O(XL^{-3+o(1)})=o(H)\): use the sum of discrepancies at each common integration variable before integrating. In the main integral use (3) with \(K=1,\ g=1/\varphi\). Thus
\[
 \sum_{m\in I,\ m\ {\rm odd}} V(m/X)A_W(m)P(n)=o(H),\qquad
 \sum_{m\in I,\ m\ {\rm odd}} V(m/X)P(m)A_{W'}(n)=o(H).           \tag{4}
\]

## 4. Double term at the square-root boundary

With truncated grouped labels k on m and l on n, one must have \((k,l)=1\) because both are odd. For \(m=kb\) the congruence is \(b\equiv l-2\bar k\bmod 2l\). The zero frequency is
\[
 \frac X2\int_1^2 V(x)
    \sum_{(k,l)=1}\frac{a_k(Xx)a_l'(Xx+2)}{kl}\,dx .
\]
Here \(a_l'\) denotes (2) for the second cutoff. By (3) with K=l and the unsigned bound for l it is \(o(H)\). For nonzero frequencies separate both cutoff factors in the x integral using Fourier series in the single real x variable over a larger fixed interval, multiplying each by a smooth bump equal to one on the support of V. Integration by parts gives coefficient bounds \(O_{N,W}(L^{o(1)}(1+|r|)^{-N})\) separately on each axis. Thus the expansions have summable cost even after paying a fixed number of derivatives of the remaining \(V(x)e((r+s)x/C_0)\), with \(C_0\) the fixed period. Importantly there is no dependence on the opposite modulus in either coefficient.

In dyadic boxes \(k\asymp M,\ l\asymp N\) we have \(MN\ll X L^{1600}\) and \(M+N\ll X^{1/2}L^{800}\). The phase for frequency h is \((-1)^h e(-h\bar k/l)\). The amplitude after Poisson has the form \(Y\widehat V_{r,s}(hY)\) with \(Y=X/(2kl)\). As in R9 §4 the amplitude and its first log derivatives in each modulus, including the mixed derivative, are bounded by
\(O_A((1+|r|+|s|)^{A+4}Y_0(1+|h|Y_0)^{-A})\),
\(Y_0=X/(2MN)\), with summable h cost for \(A>2\). Terms with \(MN<X^{.99}\) or \(|h|>X^{.02}\) are negligible by taking A large; the same handles modulus 1. Otherwise two-dimensional partial summation and Bettin–Chandee with third variable 1 and parameter \(-h\) give exponent at most
\[
 \max\{.85+.25/2,\ .875+.125/2\}+o(1)=.975+o(1)
\]
apart from an arbitrarily small fixed epsilon. The \(L^{1600}\) and all fixed Fourier and dyadic costs are harmless. Consequently \(\sum_{m\ {\rm odd}} V(m/X) A_W(m)A_{W'}(n)=o(H)\).

## 5. Accounting

Expand \((P-A_W)(m)(P-A_{W'})(n)\). By (4) and §4 its total is \(B_V+o(H)\); by §2 its pointwise value equals the summand of (1) on the restricted composite support and is zero elsewhere. This proves (1). This is another identity for the same target, **not** an extra contribution to add to R9 or R10. In particular (1) differs from \(H+\mathcal R^\dagger/L^2\) by \(o(H)\) as a scalar, while its pointwise support, coefficients and positive/negative pieces are different. There is no separate known positive H main term in (1).

One may split (1) into the positive and negative parts, or retain the three-by-three contribution and bound the adverse part with at least one side of order five or higher. The latter comparison is an open estimate. Shrinking the transition with X, bounding absolute mass by \(O(H)\), or claiming that the triple-triple contribution by itself is \(\gg H\) is **not** justified here.
