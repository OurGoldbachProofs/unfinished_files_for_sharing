# R14 · Arbitrary phases at the least prime, with the central moving cutoff

**Paper transfer.** This strengthens the least-factor strip of [R13b §§3–5](../../round13/lead/central-odd-rough.md) to variation **over the individual least primes**. It does not move the prime-distribution range. It works with the same [BFI, Acta p.250](https://doi.org/10.1007/BF02399204) and [dyadic BFI as in Maynard I, Theorem A](https://arxiv.org/pdf/2006.06572#page=4) inputs. The issue is that a modulus can have many possible marked primes. Taking the triangle inequality with no attention to the central window would lose the gain.

## 1. Result

Use the notation of [the AA proof](central-joint-parts.md). Let \(z=\exp(L^\gamma),\ 0<\gamma<1/3,\ W_X(t)=W(L^\eta t)\), fixed \(\eta\ge0,\ 3\gamma+\eta<1\). On the second side either use the prime indicator P or the residual \(P-A'\) with any fixed smooth-profile exponent from the AA proof. With \(n=m+2,\ m\) odd in \((X,2X]\), for either choice of B,
\[
 \boxed{\sum_{p\le z,\ p\ {\rm prime}}
       \left|\sum_{P^-(m)=p}V(m/X)A(m)B(n)\right|
       \ll X L^{-3+3\gamma+\eta+o(1)}=o(H).}                    \tag{AP}
\]
The same statement holds with m,n interchanged. One can impose any common subset of the v labels of A' up to the AA threshold by replacing A' with the corresponding projection. The prime term is of course included only if that projection permits \(s_{z'}(n)=1\). The claim does not allow arbitrary signs on both labels in the P term, where there is no corresponding variable factor in n.

For the \(A A'\) term use (AA) alone: \(P^-(m)=p\le z\) is determined by the first complete label. It remains to handle P, for which we choose arbitrary \(|\beta_p|\le1\) and prove the signed version, then dualize.

## 2. A telescoping window **inside each modulus**

Fix \(R=L^{400},\ K=\lceil 10^4\log L\rceil\). Replace \(\mu^2(m)\) by \(\sum_{\ell\le R,\ell^2\mid m}\mu(\ell)\). To enforce p as least prime, require \(p\mid m\) and include-exclude the primes **strictly below p** dividing m, using their products r of degree \(\le K\). In the remaining central divisor label split d and pd, with all prime factors of d strictly above p. Thus the truncated expression at m for the weighted A on the tagged rows is
\[
 \sum_{\ell^2\mid m,\ \ell\le R}\mu(\ell)
 \sum_{\substack{p\mid m\\p\le z}}\beta_p
 \sum_{\substack{r\mid m\\P^+(r)<p,\,\omega(r)\le K}}\mu(r)
 \sum_{\substack{d\mid m\\P^-(d)>p}}\mu(d)
     \big[W_X(\log(d/\sqrt m))-W_X(\log(pd/\sqrt m))\big].       \tag{1}
\]
It is exact outside the square-truncation exception and the set of integers with \(>K\) distinct small prime factors. Indeed inclusion-exclusion is then exact and if m is squarefree the two families are disjoint and exhaustive. Nonsquarefree m has zero true coefficient. The two exceptions together have size \(O(X L^{-400}+\sqrt X)\), by the square union bound and the factorial bound of R13b. A pointwise bound \(O(\tau(m)^4)\), counting the four choices, gives error \(\ll (X L^{-400}+\sqrt X)^{1/2}(X L^{255})^{1/2}\) by Cauchy against the bounded prime indicator. No individual-prime union bound is needed.

For a given summand put \(t=prd,\ k=[\ell^2,t]\). The factors in t are disjoint and t and \(\ell\) are squarefree; factors of \(\ell\) may meet t. The cube-free odd k uniquely determines \(\ell=\prod_{q^2\mid k}q\). Write \(k=\ell^2 v,\ t=uv,\ u\mid\ell\); there are at most \(\tau(\ell)\) options for t. Given t and \(p\mid t\), write \(t_{<p}=\prod_{q\mid t,\ q<p}q\), \(t_{>p}=\prod_{q\mid t,\ q>p}q\). Then \(r=t_{<p},d=t_{>p}\). For \(w_j(y)=W_X(\log(y/\sqrt j))\), the grouped coefficient at real j is
\[
 a_k(j)= -\mu(\ell)\sum_{u\mid\ell}\mu(uv)
  \sum_{\substack{p\mid uv,\ p\le z\\\omega(t_{<p})\le K,\ t=uv}}
   \beta_p\big[w_j(t_{>p})-w_j(p\,t_{>p})\big].                 \tag{2}
\]
Terms with disallowed k or \(\ell>R\) are zero. The minus sign is from \(\mu(t)=-\mu(r)\mu(d)\).

For a fixed t, the intervals \([t_{>p},p\,t_{>p}]\) indexed by **all** its prime divisors are consecutive intervals partitioning \([1,t]\) up to common endpoints. The window differences are nonnegative and sum to \(w_j(1)-w_j(t)\le1\). Removing some of them and inserting the phases cannot increase this bound. The distinct endpoints are spaced by a factor at least two, while the transition range has ratio \(\exp(2cL^{-\eta})<2\); hence at most one endpoint has nonzero logarithmic derivative and it occurs at most twice. Therefore uniformly for \(j\asymp X\),
\[
 |a_k(j)|\le \tau(\ell)=L^{o(1)},\qquad
 |j\,a'_k(j)|\ll_W \tau(\ell)L^\eta .
\]
The support satisfies \(k\ll R^2 z^{K+1}\sqrt X\). This argument controls the derivative at each **common endpoint**, without replacing a BFI discrepancy by its maximum over endpoints.

## 3. Principal part with the marked phase

We need \(\sum_{k\ {\rm odd}}a_k(j)/\varphi(k)\ll_N L^{-N}\) uniformly in the phases and \(j\asymp X\). Return to (1), fix \(\ell,p,r\), and write \(d=bw\) where \(b\mid\ell,\ P^-(b)>p,\ (w,\ell)=1,\ P^-(w)>p\). Then \(k=[\ell^2,pr]w\) with coprime factors. Each of the two w sums is against \(\mu(w)/\varphi(w)\) with primes up to p and dividing \(\ell\) excluded, transition at \(\sqrt j/b\) or \(\sqrt j/(pb)\). Both scales are \(X^{1/2-o(1)}\). The proof of [R13b (2)](../../round13/lead/central-odd-rough.md) applies uniformly using the same moment \(1/\log z\) (even at tiny p). For the additional prime divisors of \(\ell\) above p and below z, simply bound their correction factors by those of the entire range to z. Each profile has variation one, so the w sum saves any log power.

To see the outer cost directly, for fixed \(\ell,p\),
\[
 \sum_{r}\frac{1}{\varphi([\ell^2,pr])}
 \le\frac{2^{\omega(\ell)}}{\varphi(\ell^2)}
  \left(1_{p\mid\ell}+\frac{1_{p\nmid\ell}}{p-1}\right)
     \prod_{q<p}(1+1/(q-1)),
\]
where r ranges over the indicated **squarefree** products and one may remove the degree cap in this positive bound. There are at most \(\tau(\ell)\) choices for b; the product is \(O(\log(2z))\); the sum of the parenthesized term over p is \(O(1+\omega(\ell)+\log\log z)\). Summing over squarefree \(\ell\) uses \(\sum_\ell \tau(\ell)^2(1+\omega(\ell))/\varphi(\ell^2)<\infty\). Thus the claimed bound follows. In particular an arbitrary phase on p is harmless; it was never put inside the unmarked Möbius sum.

## 4. Discrepancy

For \(P(m+2)\), the progression is \(2\bmod k\), and all k are odd; the reverse orientation uses \(-2\bmod k\). Apply BFI I at a common endpoint x up to \(2\sqrt X\), and the dyadic form above it as in [R13b §4](../../round13/lead/central-odd-rough.md). There are \(O(1+\log R+KL^\gamma)=L^{\gamma+o(1)}\) excess dyads. Their individual absolute sums are \(O(XL^{-3}((1+j)^2+(\log L)^{O(1)}))\) at dyad j. After partial summation the pointwise derivative bound of (2) costs \(L^{\eta+o(1)}\) rather than an extra count of possible prime labels. The principal part vanishes by §3. Summing j proves (AP).

The estimate is uniform over all \(\beta_p\). It does not justify replacing the moduli by arbitrary larger factorable moduli: \(d=t_{>p}\) may itself be a prime of near-square-root size. The product pr is only \(X^{o(1)}\), and the location interval produced by (2) can be short. A proof using a different estimate for the remaining large-modulus shapes is necessary to extend \(\gamma\) at this prime endpoint.
