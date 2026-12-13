# Fixed-even prime rows and the ordered-pair statistic

12 December 2026. Independent paper review by dioph for audit 59, assignment 1. All five input SHA-256 values matched. The [reviewed draft](../scout/prime-row-tail.md) has SHA-256 8BD03E432476552F1E052ADD794E1ACC9E5695368314B435FEF9EFE1082140AA. I checked the hypotheses against the K5 text, lines 1066–1182, SHA-256 CD2A94615BD8ED1779B2BBB10B208291AAAE93FC66CC0641F1F3881CEC2BDED4. The earlier checks of [§7](audit-k5-section7.md) and [§8](audit-k5-section8.md) retain their qualifications.

**Verdict.** Equations (1)–(3) and the fixed higher moments pass on paper. At fixed $0<\eta<\zeta/2$, $\zeta\le .1663$, the classical proof gives $\limsup Q/V\le 4$. The earlier [two-slope estimate](pair-upper.md) had a constant strictly above 4 for every such pair of parameters, since $b=1/2-\eta<1/2$ and its additional logarithm is positive. Assuming [Karalis–Cleveland, Proposition 5.3, p. 12](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=12), the argument even gives $\limsup Q/V\le K_0<3.443$ with $K_0$ in §3 below. Both bounds concern the full ordered-pair statistic of [the variance paper](ford-variance.md) for the genuine reflected primes at each even target. The proof supplies no asymptotic $Q\sim V$ or contradiction to the lower bound for misses. No Lean run was made.

## 1. Uniformity before the final row selection

Write $x=N/2$, $L=\log x$, $\Pi=x/(2L)$, $y=\exp(L^{1/10})$. Consider the rectangle in (3) with $C$ pairs. An empty rectangle is harmless. For any pair in it, $PM=X\in[.1x,1.1x]$, $N-pr\in[.9x,1.6x]$, $p\ge x^{\eta/2}$ eventually and all prime divisors of $pr$ are at least $y$. Each integer $pr$ occurs at most $O_\eta(1)$ times by the number of distinct prime divisors of size $\ge x^{\eta/2}$. Hence $C\ll_\eta x$. The weight is $\le(L+O(1))/S(N)\ll L$, so $C\le x^{.21}$ costs less than any required additive logarithmic error.

For the initial sieve take $D=x^{1/2-\delta}$ with fixed $\delta>0$ small. For squarefree $d\le D$, $(d,N)=1$, the discrepancy relative to $C/\varphi(d)$ is the count of pairs with $pr\equiv N\bmod d$ minus this main term. The principal character counts only unit products in the numerator. Its replacement by $C$ costs in absolute sum
\[
 \ll \sum_{p,r}\sum_{\ell\mid pr,\ \ell\ {\rm prime}}
                 \sum_{\ell\mid d,\ d\le D}1/\varphi(d)
 \ll_\eta x L^2/y.
\]
Indeed $\varphi(\ell h)\ge(\ell-1)\varphi(h)$ and $\sum_{h\le x}1/\varphi(h)\ll L$. The saving survives any fixed log power.

For a nonprincipal character write $d=th$ with conductor $t>1$. Keep the restrictions $(p,h)=(r,h)=1$ in the two arrays. Fix $h$ and sum over a dyad $t\asymp T$ of primitive conductors. Cauchy and the multiplicative large sieve as in [the product calculation §2.1](../scout/mu-window.md) bound the contribution, before $1/\varphi(h)$, by
\[
 \ll \frac{\sqrt{PM}}{T}\sqrt{(P+T^2)(M+T^2)}
 \ll x/T+\sqrt{xP}+\sqrt{xM}+T\sqrt x.
\]
The last three terms save a power since both scales are between $x^{\eta/2}$ and $x^{1-\eta/2}$ and $T\le D$. For $T\ge L^H$ choose $H$ large enough for the desired saving, the dyad count and the sum over $h$. For $1<t\le L^H$ use Siegel–Walfisz at both ends of $J$, losing $O(L)$ primes removed by $h$. A trivial bound on the second array and $O(L^H)$ conductor sum suffice. There is no minimum length for $J$ in this absolute estimate. In particular the coefficient $1_{\mathcal E}$ can be any mask, even one computed using all the prime tests at this $N$. If the absolute sieve remainder requires $3^{\omega(d)}$, Cauchy with the preceding arbitrary saving suffices since the discrepancy is $O_\eta(xL/d)$ by bounded multiplicity and $\sum_{d\le x}9^{\omega(d)}/d\ll L^9$.

Use sieve primes $\ell\nmid N$ and local density $1/(\ell-1)$. In particular 2 is absent. The dimension-one inverse-product bound follows from the product over all odd primes. Uniformly for $z\ge x^\sigma$ at fixed $\sigma>0$ the sieve product is $(1+o(1))S(N)e^{-\gamma}/\log z$, by Mertens and the omitted local logarithmic tail $O((1+L)/z)$. Every reflected prime survives. At $z=D^{1/2}$, $F(2)=e^\gamma$, so the coefficient after converting to prime log weights is $2/(1/2-\delta)+o(1)$. Choosing $\delta$ sufficiently small and paying an extra log in the additive error proves (3) for every $K'>4$.

## 2. Extra prescribed primes in the K5 argument

Use the upper level $x^{.49}$ with $z_s=x^\sigma$ and subtract by the least sieve prime up to $z_t=x^{25/128}L^{-4}$. Write $H$ for a left endpoint called $Q$ in the draft to avoid confusion with the ordered-pair count. Take complete intervals $I_H=[H,(1+L^{-B})H)$, $B>A'+10$. Dropping any final partial interval increases the upper bound. Lowering the threshold from $\ell\in I_H$ to $H$ can count unwanted products divisible on the reflected side by distinct primes $H\le \ell'<\ell$ in the same interval. Add back an upper bound for all these terms. Each pair of primes costs $O_\eta(x/(\ell\ell')+1)$ by counting in one congruence class with multiplicity. Brun–Titchmarsh gives $\sum_{\ell\in I_H}1/\ell\ll_\sigma L^{-B-1}$ since $\log(HL^{-B})\gg_\sigma L$. The $O(L^{B+1})$ intervals therefore cost in all
\[
 O_{\eta,\sigma}(x L^{-B-1}+z_t^2),
\]
using $\sum_H(\#\{\ell\in I_H\})^2\le z_t^2$. The conversion to prime log weights costs at most one further log.

For a nonempty interval of eligible primes, use a single multiset, the disjoint union over $\ell\in I_H$, $\ell\nmid N$, of the reflected lists with $\ell\mid N-pr$. Its main mass $C\sum_\ell1/(\ell-1)>1$ since $C>x^{.21}$, and the sieve moduli use primes below $H$ coprime to $N$. Thus $(d,\ell)=1$ at every term including a prime equal to $H$. The lower sieve of K5 Lemma 5.4, or the order-one formulation in [the prior review §3](audit-k5-window.md), needs only a bounded list of common well-factorable coefficients at fixed accuracy. Choose
\[
 0<\delta<\min(\eta/4,\sigma/2,.005),\qquad
 D_H=X^{1/2-\delta}H^{-1/2}.
\]
Then $X^\delta\le H\le X^{25/128}$, and $H\le D_H^{1/2}$ because $25/128<(1-2\delta)/5$. Also $X^\delta\le P\le X^{1/3}$ and $0<N\le X(\log X)^{A_0}$ for large $x$. In Proposition 5.3 use $R=H$, $a=N$, $c_\ell$ the indicator of eligible primes in the interval, $\alpha$ the prime interval and $\beta=1_{\mathcal E}$. Its squarefree restriction allows the common sieve product. Only signed sums of remainders are used. Taking $A_0>A'+B+4$ pays for the intervals and prime log weight.

The cost to replace the unit numerator in this proposition by $C$ is $\ll_\eta xL^3/y$ per interval. In fact for each $l\mid pr$ prime,
\[
 \sum_{\ell,d\le x,\ l\mid\ell d}1/\varphi(\ell d)
 \le 2\sum_{\ell\le x}1/\varphi(\ell)
          \sum_{d\le x,\ l\mid d}1/\varphi(d)
 \ll L^2/l.
\]
Each weight has modulus at most 1 by the level split $1\cdot D_H$. Summing over the $O(L)$ divisors that are prime and the $O_\eta(x)$ pairs gives the stated cost. This is negligible for the chosen fixed $B$.

## 3. Main coefficient and the order of limits

With $u=L/\log \ell$ and lower-sieve accuracy $\epsilon_1$, the main coefficient after conversion is bounded by
\[
 e^{-\gamma}\left(\frac{F(.49/\sigma)}{\sigma}
       -\int_{128/25}^{1/\sigma}f((u-1)/2-\delta u)\,du
       +O(\epsilon_1/\sigma)+o(1)\right).
\]
Here $\log X=L+O(1)$ uniformly, the harmonic prime sum contributes $du/u$ in reverse orientation, and the factor $u$ comes from the sieve product. Primes dividing $N$ have discarded reciprocal mass $O(L/x^\sigma)$ in this range. The final interval and the $L^{-4}$ cutoff shift the endpoint by $o(1)$. The error in this coefficient multiplies $C$ and is independent of the mask. It need not save an arbitrary log power because $K'$ has a fixed strict margin.

Taking the large-$x$ limit first, then $\epsilon_1,\delta\downarrow0$ at fixed $\sigma$, then $\sigma\downarrow0$, gives
\[
 K_0=4-e^{-\gamma}+4\int_2^{103/50}\frac{\log(s-1)}s\,ds.
\]
Indeed $s_0=(128/25-1)/2=103/50$, $\int_2^\infty(1-f(s))ds=2e^\gamma-3$ by $(sF(s))'=f(s-1)$ above 3 and the decay of $F(s)-1$, and $sf(s)=2e^\gamma\log(s-1)$ from 2 to 4. The integral term including 4 is at most $.06^2$, so $K_0\le4-1/1.783+.0036<3.443$. For each fixed $K'>K_0$ this limiting calculation selects fixed parameters before $x$ grows. No rate for passage to $K_0$ is assumed.

## 4. Actual positive part and pair normalization

In each bin $[a,b]$ of ratio at most $1+L^{-3}$ select the rough rows satisfying $F_r>K m_r$. This is one subset independent of the running $p$ in each of the enlarged prime intervals
\[
 (x/(2b),x/b],\qquad (x/b,x/a].
\]
Take $M=a$ and $P$ equal to the respective left endpoint. The products range from at least $xa/(2b)$ to at most $xb/a$, and $x^\eta/2\le P\le2x^\zeta$. With $U=x/r$, the extra integers number $O(U L^{-3}+1)=o(m_r)$ uniformly by $m_r\sim U/(2\log U)$ and $U\ge2x^\eta$. Apply (3) twice with the same selected rows and $K'<K$. Positivity and $K'(1+o(1))\le K$ give the bound for the sum of the positive parts on this bin. No summation over possible subsets occurs. The $O(L^4)$ bins are paid by $A'>A+5$.

I use [the variance check (A)–(C)](audit-ford-variance.md) and [the two-root check §1](audit-pair-upper.md). They give $V\sim\Pi\log(\zeta/\eta)/\kappa$, $\sum W F_r=V+o(\Pi)$, $s_r=F_r/m_r\ll_\eta\log L$ and small-factor mass $\ll_\eta\Pi L^{-.9}+x^{\zeta+\eta}y$. The first-moment equality uses the model on the rough rows and negligible model mass on the other rows. It is stronger than merely using the printed one-sided bound in the variance paper. The second error has $\zeta+\eta<.25$, hence all discarded rows cost $o(\Pi)$ even in each fixed moment. If $(r,N)>1$ the reflected prime count is zero.

For $E_r=(F_r-Km_r)_+$ on the rough rows and zero elsewhere,
\[
 \sum W^2m_r\ll x\sum_{r\le x}\tau_{16}(r)/r\ll xL^{16},
 \qquad
 \sum E_r^2/m_r\ll_\eta(\log L)\sum E_r.
\]
These follow from $W\le \tau^2$, $\tau^4\le\tau_{16}$ prime by prime, and $E_r/m_r\le s_r$. Consequently Cauchy bounds $\sum W E_r$ by $O(xL^{8-A/2}\sqrt{\log L})$. For $A>24$ this is $o(\Pi)$ even after multiplication by $(\log L)^{j-1}$ for fixed $j\ge2$. On rough rows
\[
 m_rs_r^j\le K^{j-1}F_r+
 O_{j,K,\eta}((\log L)^{j-1})E_r
\]
by factoring $s_r^{j-1}-K^{j-1}$ when positive. This proves the moment claim. The $j=2$ moment equals $Q$ plus a diagonal $\ll L^2\sum W\ll_\eta V L^3 x^{-\eta}=o(\Pi)$, without a factor of two since pairs are ordered. Expanding $\sum Wm_r(s_r-1)^2=Q-V+o(\Pi)$ gives the lower bound.

Finally take the infimum of the resulting limsup bounds over fixed $K>4$ or $K>K_0$. The positive-part estimate itself requires a strict threshold above the respective endpoint. In the stronger case $3.443$ is such a threshold. No assertion about the absence of individual high rows follows from the summed error.
