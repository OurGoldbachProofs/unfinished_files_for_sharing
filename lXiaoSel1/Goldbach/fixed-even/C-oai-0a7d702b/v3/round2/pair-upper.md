# Sieve cost of the positive two-slope test at a fixed even number

Batch 23. Paper estimate using the [positive pair statistic](ford-variance.md) and its [independent review](audit-ford-variance.md). This is a bound on the actual $Q$, without using GRH or a pair conjecture. It does not exclude an exception.

## 1. Result

Let $0<\eta<\zeta/2$, $0<\zeta\le .1663$, $\kappa=\eta/2$; use $R=x^\kappa$, $W$, $V$, $F_r$, $m_r$, $\mathscr R$, $\mathscr P_r$ and $Q$ exactly as in the positive pair statistic. We prove, for *all* sufficiently large even $N$ in the limiting sense,
\[
 1-o(1)\le Q/V\le
 \frac1{\log(\zeta/\eta)}
 \int_{\eta}^{\zeta}\frac{2\,du}{u(1/2-2\kappa-u)}+o(1).
 \tag{1}
\]
The first inequality follows from the variance identity in [review (C)](audit-ford-variance.md). With $b=1/2-2\kappa$ the upper constant is
\[
   \frac{2}{b}\left(1+
   \frac{\log((b-\eta)/(b-\zeta))}{\log(\zeta/\eta)}\right).
\]
It tends to 4 as $\eta\downarrow0$, with the $N$ limit taken first. The ratio required to exclude a miss is just above 1. Reducing $\eta$ does not close this gap. No optimality is asserted for the upper constant.

## 2. Removal of small factors in the free variable

Let $y=\exp(L^{1/10})$, $\mathcal P_y=\prod_{\ell<y}\ell$, $M_y=\varphi(\mathcal P_y)/\mathcal P_y$, with $\ell$ always prime. The [small-prime calculation in the variance paper](ford-variance.md) gives
\[
 \sum_{r\in\mathscr R:(r,\mathcal P_y)>1}W(r)m_r\ll_\eta\Pi\,(\log y)/L.
\]
For any $r$ in our range, $F_r/m_r\ll_\eta r/\varphi(r)\ll_\eta\log L$. Indeed if $(r,N)>1$ no prime $N-pr\ge x$ is possible. Otherwise apply the two-root upper sieve to $p,N-pr$ at scale $U=x/r$, taking sieve primes below $U^{1/100}$ and square radius $U^{.07}$, as in [the compact sieve](ford-compact.md). The local counts are two except at divisors of $rN$, where they are one. The number of pairs is at most a constant times $U S(r/\varphi(r))/(\log U)^2$, with $S=S(N)$, by the product comparison and the sixth-power CRT remainder. Here $S(r/\varphi(r))$ denotes multiplication, not evaluation of the singular series at another argument. Multiply by $O(L/S)$ and use $m_r\asymp U/\log U$. The last bound follows by treating factors at most $L$ by Mertens and the rest by their count. It follows that $Q$ on the removed integers is $o(\Pi)$, by positivity and $F_r^2/m_r$.

## 3. Separating the two sieve squares

Partition $u=\log(x/r)/L$ into finitely many fixed intervals $[a,d]$ in $[\eta,\zeta]$, allocating endpoints only once. Fix $\delta>0$ small and use $T=x^{(1/2-d-2\kappa-\delta)/2}$ in this part. This is a fixed positive power of $x$. Write $W_Z$ for the square of variance §1 with radius $Z$ and $W_Z^*$ for the same divisor expansion with every divisor sharing a prime with $\mathcal P_y$ deleted *before squaring*. On an integer coprime to $\mathcal P_y$ the two values agree. Since $N-qr\ge x>T$, on the interval
\[
 P(N-qr)\le (L+O(1))\,1_{(N-qr,\mathcal P_y)=1} W_T^*(N-qr).
\]
The constant in $O(1)$ may be chosen positive. We keep $P(N-pr)$ untouched. Omit $p,q$ dividing $N$, for which the original summand is zero. All $p,q$ exceed $y$. Keep $p\ne q$ until the final small-prime averaging step. The weight on $r$ after §2 is $1_{(r,\mathcal P_y)=1}W_R^*(r)$.

Fix $p,q$ and the interval in $r$ given by the bin and $p,q\in\mathscr P_r$. Use an upper inclusion-exclusion bracket at even order $j\asymp_A\log L$ for the event $(r(N-qr),\mathcal P_y)=1$, with the order sufficiently large. This multiplication preserves the upper bound because both squares are nonnegative. Then expand both squares in divisors. Each term imposes divisibility by $h=[d_1,d_2]$ on $r$ and $k=[e_1,e_2]$ on $N-qr$, with $d_i\le R,e_i\le T$, all supported on primes $\ge y$. Both coefficient pairs have modulus at most one by variance §2. The small product $s$ is squarefree, at most $y^j=x^{o(1)}$, with at most $2^{\omega(s)}$ congruence choices. Since $q\nmid N$, terms with $q\mid k$ vanish. For consistent choices $r$ is in one residue class modulo $s[h,k]$, hence $N-pr$ is in one class modulo
\[
                      m=p s [h,k]\le x^{1/2-\delta+o(1)}.
\]
If not reduced, there is no prime term. Otherwise replace the prime weight sum in the given progression by its length in the $N-pr$ variable divided by $\varphi(m)$.

Here are details for the total error including $1/m_r$. On the relevant interval $m_r\gg p/L$, and the variation of $m_r$ is $O(p)$ by the two monotone endpoints of the prime interval. Thus the supremum plus variation of $1/m_r$ is $O(L^2/p)$. Partial summation uses the maximal unweighted discrepancy for $P$ in an interval contained in $[x,3x/2]$. For each $p$ there are $O(p)$ possible $q$. For fixed $m$, $p\mid m$, and all $s,d_i,e_i$ divide $m$, so the total multiplicity including the small residue choices and the variation is $\ll L^2\tau(m)^7$. The remaining prime upper factor costs $O(L)$ and $1/S^2\ll1$. The maximal Bombieri–Vinogradov theorem gives an aggregate $o(\Pi)$ by the divisor-weight argument of [variance §3](ford-variance.md) with a larger fixed power. In detail, the discrepancy is $\ll xL/m$ by counting integer positions, and $\tau(m)^{14}\le\tau_{2^{14}}(m)$ suffices for Cauchy. Any fixed logarithmic loss is allowed, and replacing prime powers by primes costs $O(\sqrt{x}L^2)$ per modulus before summation. The theorem used is [Theorem 1.1, p. 636](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1098.pdf#page=3).

## 4. The CRT main coefficient

Change variables back to $r$ in the main integrals, using real $dr$ and the actual step function $1/m_r$. The main multiplier for the first prime alone is $p/(p-1)$. At each $\ell\ne p$ the local distribution is uniform in $r$ subject to $N-pr\ne0\bmod\ell$. At $p$ there is no exclusion. This is exactly $p/\varphi(p s[h,k])$ on a single consistent reduced class, also when $p\mid h$. Distinct primes are independent in this calculation by CRT.

For $\ell<y$, the total survival multiplier is
\[
 J(p,q)=\prod_{\ell<y}
 \frac{1-\#\{0,N/p,N/q\bmod\ell\}/\ell}{1-1/\ell}.
\]
All divisions inside the braces are modular. The finite upper bracket replaces this product by $J(p,q)+O_A(L^{-A})$ uniformly: the hit probabilities are at most $2/(\ell-1)$ and their sum is $O(\log L)$, so the omitted bracket gap is bounded by $(C\log L/j)^j$ at the preceding even/odd cut. The order can pay for all fixed logarithmic losses.

For $\ell\ge y$ compare the distribution of $1_{\ell\mid r},1_{\ell\mid N-qr}$ to *independent* indicators of density $1/\ell$ for the purpose of evaluating the two large-prime squares. If $\ell\nmid Npq(p-q)$, the two single hits have probabilities $1/(\ell-1)$, the double hit zero. Thus all the nonempty joint moments differ by $O(1/\ell^2)$. At exceptional primes the differences are $O(1/\ell)$ including $\ell=p,q$. In particular, at $q$ the second hit is impossible. At most $O(L)$ exceptional primes occur because $p\ne q$. The total error **after expanding all four divisor variables** is $O(L^{C_0}/y)$ for some absolute $C_0$. To see this, telescope local moments one prime at a time. Ignore the four size restrictions after taking absolute values. At any prime there are at most fifteen nonempty placements among the four squarefree divisors, each costing $O(1/\ell)$ on either side. The resulting product is at most a fixed power of $L$. The sum of the fifteen local differences is $O(\sum_{\ell\ge y}\ell^{-2}+L/y)$. This estimate holds uniformly in $p,q$ and keeps the size restrictions in the independent main term.

In that independent model the two means separate. The mean of $W_Z^*$ for the large primes is at most $1/(M_y G(Z))$ for $Z=R,T$. Indeed it equals the complete residue mean of $W_Z$ conditional on the absence of all primes below $y$. The unrestricted mean is $1/G(Z)$ by orthogonality and the weight is nonnegative. These facts bound the total main multiplier by
\[
       \frac{p}{p-1}\frac{J(p,q)}{M_y^2 G(R)G(T)}+O_A(L^{-A}).
\]
The product error in the large primes dominates no fixed log power, and the small-prime bracket can initially be taken of sufficiently high order. Summation of the uniform error is harmless since $\int_{\mathscr R}m_r\,dr=O_\eta(x)$.

## 5. Averaging the small primes exactly

Restore all ordered $p,q\in\mathscr P_r$, including equal primes, **only** in the nonnegative $J$ main term. The prefactor $p/(p-1)=1+o(1)$ uniformly. Let $t$ be a uniform residue modulo $\mathcal P_y$. Then
\[
 \sum_{p,q\in\mathscr P_r}J(p,q)
 = M_y^{-1}{\bf E}_t\left[
   1_{(t,\mathcal P_y)=1}
   \left(\sum_{p\in\mathscr P_r}1_{(N-pt,\mathcal P_y)=1}\right)^2
                        \right].
\]
For every such unit $t$ the inner sum is $(1+o(1))m_r M_y S$. This is precisely the small-prime model computation [variance (3)](ford-variance.md), which is uniform in the unit residue. It uses only the length and endpoints of the interval to count primes $p$, so it also holds for real $r$. This gives $(1+o(1))m_r^2 M_y^2 S^2$. It cancels the $M_y^{-2}$ and $S^{-2}$ separately and leaves
\[
 Q_{\rm bin}\ \le\ (1+o(1))\frac{L}{G(T)}
              \frac{\int_{\rm bin}m_r\,dr}{G(R)}+o(\Pi).
\]
The small-factor loss from §2 can be assigned across the finitely many bins. By the prime number theorem, $m_r=(1+o(1))x/(2r\log(x/r))$, so the last quotient of the integral by $G(R)$ is $(\Pi/\kappa)(\log(d/a)+o(1))$. Now $L/G(T)\to2/(1/2-d-2\kappa-\delta)$. Sum over the bins, take a limsup first, then shrink the fixed mesh and let $\delta\downarrow0$. This proves (1). The calculation does not give a relative error tending to zero around the conjectural benchmark 1.
