# Independent audit of the fixed-even two-slope upper bound

12 December 2026. First assignment of audit 43, reviewer dioph. All four frozen hashes matched. The reviewed [paper](pair-upper.md) has SHA-256 FB2D692AA76DC0B71AC296E9AB18F229E5EF6E9BA19C19B7A3B5722C6D230B16. I also consulted the [variance audit](audit-ford-variance.md), SHA-256 992F492170804F7F143B21E7040A04F04354360E98C31B16FB63468B21210D6A, and the [signed window](../scout/ford-window.md), SHA-256 4C56ECB7F2AFECC230A8BE5EEC1E472E5C010107C1DE3D7E1DFACBFFB1D077E0.

**Verdict.** Equation (1), including the ordered-pair normalization, passes at paper level. I find no dependence on averaging the even target, GRH or a conjectural correlation estimate. The limiting upper constant tends to 4. This leaves the stated gap above the threshold needed to exclude misses. No Lean check or modification of the draft is part of this review.

Three details are worth making explicit. At line 47 the possible source of a repeated factor $p$ in the modulus is $p\mid k$, since $p\mid h$ cannot occur at the chosen scales. The conditional law in that line handles the repeated factor correctly. At line 56 the upper bound after dropping product restrictions retains the finite prime cutoff $\ell\le\max(R,T)$. At line 66 the restoration of $q=p$ takes place only after the comparison of large primes. All three points are checked below.

## 1. Fixed parameters, first moment and small-prime deletion

Use $x=N/2$, $L=\log x$, $\Pi=x/(2L)$, $y=\exp(L^{1/10})$, $\kappa=\eta/2$, $R=x^\kappa$ and $0<\eta<\zeta/2$, $\zeta\le.1663$. For real $r$ in $\mathscr R=[x^{1-\zeta},x^{1-\eta}/2]$, let $U=x/r$. Uniformly,
\[
 2x^\eta\le U\le x^\zeta,\qquad
 m_r=\#\{p\ {\rm prime}:U/2<p\le U\}
     =(1+o(1))U/(2\log U).
\]
The masses $Q,V$ in [variance §1](ford-variance.md#1-statement) sum only over integer $r$. The real extension of $m_r$ will be used in the main integrals.

For the lower bound I use the variance audit (A)–(C). Its mass calculation and first-moment comparison apply throughout this range since $\zeta+2\kappa<.25$, $y=x^{o(1)}$ and $\eta,\zeta$ are fixed. They do not use the least-prime theorem's special choice of $\zeta$ or a miss in (C). They give
\[
 \frac{V}{\Pi}\to V_0=\frac{\log(\zeta/\eta)}{\kappa},\qquad
 \sum_r W(r) F_r=V+o(\Pi),\qquad
 \sum_r\frac{W(r)}{m_r}\sum_p a_{pr}^2\ll L^2\sum_r W(r)=o(\Pi).
\]
Thus $\sum_r W(r)(F_r-m_r)^2/m_r=Q-V+o(\Pi)$ by expanding the square with ordered distinct pairs. In particular $Q/V\ge1-o(1)$ on all even targets.

For the upper bound the small-prime portion of $V$ is
\[
 O_\eta(\Pi\log y/L)+O(x^\zeta yR^2)
\]
by variance audit (A). The second term is smaller than the first bound even with any fixed logarithmic cost. If $(r,N)>1$, the common divisor precludes primality of $N-pr\ge x>r$. Otherwise the number of forbidden classes for $p,N-pr$ equals one at primes dividing $Nr$, two elsewhere. In particular there is one at 2. The upper square of radius $U^{.07}$ sifting through $U^{.01}$ has the $O(U^{.42})$ rounding error of [compact §2](ford-compact.md#2-a-uniform-small-factor-estimate), absorbed in $U/\log^2 U$. Its diagonal sum retains a fixed fraction of the Euler weight because the mean logarithm of the corresponding squarefree product is at most $.021\log U$. Compared with the local product for $N$ alone, the extra primes dividing $r$ cost at most
\[
 \prod_{\ell\mid r,\ \ell>2}\frac{\ell-1}{\ell-2}
 \ \ll\ \frac{r}{\varphi(r)}.
\]
The remaining factor is bounded by the convergent product of $(1-1/(\ell-1)^2)^{-1}$. Hence the unweighted count is $O(U S(N) r/(\varphi(r)\log^2 U))$. Multiplying by $O(L/S(N))$ and dividing by $m_r$ proves $F_r/m_r\ll_\eta r/\varphi(r)\ll\log L$ with parameter dependence understood. The last estimate follows by splitting the prime divisors at $L$. Since $Q$ on a row is bounded by $W(r)F_r^2/m_r$, the discarded rows cost
$O_\eta(\Pi L^{-.9}(\log L)^2)=o(\Pi)$.

## 2. Positive majorization and the weighted distribution error

Fix a bin $a\le u=\log U/L\le d$ with endpoints allocated once. Take $0<\delta<1/2-\zeta-2\kappa$ and $T=x^{(1/2-d-2\kappa-\delta)/2}$. Then $T$ is a fixed power tending to infinity and $T<x$. In the original pair count any $p\mid N$ or $q\mid N$ gives a zero term. Keep $p\ne q$ and discard these zero terms before comparison. With $\mathcal P_y=\prod_{\ell<y}\ell$, use the nonnegative majorant
\[
 \frac{L+O(1)}{S(N)^2 m_r}P(N-pr)
 1_{(r(N-qr),\mathcal P_y)=1}
 W_R^*(r)W_T^*(N-qr)
\]
on the retained rows and sum it over the full bin. This is valid since $W_R=W_R^*$ on units, and the second square is one when $N-qr$ is prime. For a nonprime target the right side is nonnegative. The even Bonferroni upper bracket for the indicator may be multiplied into this expression before expanding the two squares. Each unsquared coefficient has absolute value at most one by [variance §2](ford-variance.md#2-mass-and-loss-at-small-primes).

For fixed slopes the admissible interval is the intersection of the bin and $\mathscr R$ with $(x/(2p),x/p]$ and $(x/(2q),x/q]$. Write $h=[d_1,d_2]$, $k=[e_1,e_2]$ for the squarefree moduli from the two expanded squares. Their primes are all at least $y$. If $q\mid k$ the congruence is impossible. Otherwise the large-prime conditions are $r\equiv0\bmod h$ and $r\equiv N/q\bmod k$. For the small-prime bracket each squarefree $s$ through degree $j\asymp C\log L$ specifies a choice among the distinct roots of $r(N-qr)$ modulo each prime of $s$. In particular coincident roots count once. There are at most $2^{\omega(s)}$ choices, and $s\le y^j=x^{o(1)}$. A consistent choice fixes $r\equiv r_0\bmod D$ for $D=s[h,k]$. The change to $v=N-pr$ gives exactly
\[
 v\equiv N-pr_0\bmod m,\qquad
 m=pD\le x^d y^j R^2T^2\le x^{1/2-\delta/2}
\]
eventually. The map on the progression is bijective, even when $p\mid D$. Nonreduced classes contain no possible prime $v\ge x>m$.

I checked [Sedunova, Theorem 1.1, p. 636](https://archive.numdam.org/item/10.5802/jtnb.1098.pdf#page=3). The maxima over reduced residues and endpoints are both inside the modulus sum. At scale $2x$ this gives for every fixed $A$,
\[
 E_m=\max_{(v_0,m)=1}\ \sup_{I\subseteq[x,3x/2]}
 \left|\sum_{v\in I,\ v\equiv v_0\bmod m}P(v)-\frac{|I|}{\varphi(m)}\right|,
 \qquad
 \sum_{m\le x^{1/2-\delta/2}} E_m\ll_{\delta,A}xL^{-A}.
\]
Here $I$ is an interval. Take the difference of two initial sums, with one-sided limits for endpoints as needed. Prime powers cost $O(\sqrt{x}L^2)$ per modulus, which is adequate at this level. The theorem need not have effective constants.

On the fixed interval in $r$, $p\le U<2p$, $m_r\gg p/L$. Each of $\pi(U)$ and $\pi(U/2)$ is monotone with variation $O(p)$. Therefore
\[
 \sup m_r^{-1}+\operatorname{Var}(m_r^{-1})
 \le O(L/p)+O(p)(O(L/p))^2\ll L^2/p .
\]
This also holds after the affine change to $v$. Partial summation yields an error $O(E_m L^2/p)$ per progression while the main integral retains the step function exactly. Isolated endpoints have zero main length and are covered by the same discrepancy bound.

For a fixed modulus $m$, the six integers $p,s,d_1,d_2,e_1,e_2$ are divisors of $m$. The small-root choices contribute at most $\tau(m)$ more, hence at most $\tau(m)^7$ possibilities before summing $q$. For any of them, $p/2<q<2p$ gives $O(p)$ choices. This cancels the variation denominator $p$ and uses no estimate of primes in that range. Including $L+O(1)$ and $S(N)^{-2}\ll1$, the error is
\[
 \ll L^3\sum_m\tau(m)^7 E_m
 \ll L^3
       (xL^{-A})^{1/2}
       \left(xL\sum_{m\le x}\frac{\tau_{2^{14}}(m)}m\right)^{1/2}
 \ll xL^{3+(1+2^{14}-A)/2}.
\]
Indeed $E_m\ll xL/m$ by counting all integer positions and using $m/\varphi(m)\ll\log m$ for $m\ge2$. The prime-power ratio test $(1+1/(a+1))^{14}\le 1+(2^{14}-1)/(a+1)$ gives $\tau^{14}\le\tau_{2^{14}}$. The harmonic sum of the latter is at most $(1+\log x)^{2^{14}}$ by the ordered-factor definition. For example $A=16400$ suffices. The immense fixed logarithmic threshold affects the onset in $N$, with no change to the asymptotic statement.

## 3. Exact CRT density and the exceptional primes

On changing back to $dr$ the progression main coefficient is $p/\varphi(pD)$. As $D$ is squarefree and $p\nmid N$, for a consistent reduced class it equals
\[
 \frac p{p-1}
 \prod_{\substack{\ell\mid D\\ \ell\ne p}}\frac1{\ell-1}
 \times
 \begin{cases}
  1/p & p\mid D,\\
  1 & p\nmid D.
 \end{cases}
\]
Thus for $\ell\ne p$ use uniform $r$ subject to $r\ne N/p\bmod\ell$. At $p$ use all residues. The condition $p\mid h$ mentioned in line 47 is vacuous since $p>x^\eta>R$. But $p\mid k$ is possible, and the factor $1/p$ is necessary because then $p^2\mid m$. At $q$ the second hit cannot occur. This establishes the exact conditional law solely for the main integrals.

At each $\ell<y$, $p,q$ are units. The additional hits have roots $0,N/q$ after exclusion of $N/p$. Their survival factor is
\[
 J_\ell(p,q)=
 \frac{1-\#\{0,N/p,N/q\bmod\ell\}/\ell}{1-1/\ell}.
\]
When $\ell\mid N$ this is one, including at 2. At other primes the conditional hit probability is at most $2/(\ell-1)$. The two successive Bonferroni orders differ by at most $(C_1\log L/j)^j$, since the sum of the hit probabilities is $O(\log L)$. This is an absolute error as small as any prescribed fixed inverse power of $L$ by choosing the initial order constant large enough. No division by the product $J$ is used, even if a local factor vanishes.

For $\ell\ge y$ let $A_\ell=1_{\ell\mid r}$, $B_\ell=1_{\ell\mid N-qr}$. Away from $\ell\mid Npq(p-q)$ their conditional first moments are $1/(\ell-1)$ each, and the joint moment is zero. Their differences from the independent model of two Bernoulli indicators of mean $1/\ell$ are $O(\ell^{-2})$. At the exceptional primes every nonempty moment on either side is $O(1/\ell)$. Here the facts $p,q\nmid N$ are used, in particular to prevent $B_q$ from being identically one. Since $p\ne q$ the integer $Npq(p-q)$ is nonzero of polynomial size and has $O(L)$ distinct prime divisors.

For each prime there are fifteen nonempty assignments to the four squarefree divisors. Each uses just a first or a joint moment, even if a prime occurs twice in the same square. Telescope the difference for each fixed assignment pattern and take absolute values before removing the four divisor product bounds. We can retain $y\le\ell\le Z_0=\max(R,T)$ everywhere. The cost is bounded by
\[
 C\prod_{y\le\ell\le Z_0}(1+C/\ell)
 \left(\sum_{\ell\ge y}\ell^{-2}+
        \sum_{\substack{\ell\ge y\\\ell\mid Npq(p-q)}}1/\ell\right)
 \ll L^{C'}/y.
\]
This proves the claimed uniform additive error without any lower bound on the unsigned local product. It keeps the original coefficient and cutoff of each square in the independent main term.

For either radius $Z$, the independent large-prime mean of $W_Z^*$ is the conditional mean of $W_Z$ with all small-prime hits absent. The conditioning event has mass $M_y$ in an auxiliary complete residue space. Nonnegativity and the unconditional mean $1/G(Z)$ bound this by $1/(M_y G(Z))$. This uses no approximation of a short interval by that complete residue space. Together the independent means, the first-prime prefactor and the small-prime bracket give the upper multiplier on lines 58–62. The additive errors there can be $O_B(L^{-B})$ for arbitrary fixed $B$ after the initial parameter choices. Since $m_r^2$ ordered pairs are divided by $m_r$ and $\int_{\mathscr R}m_r\,dr=O_{\eta,\zeta}(x)$, these remain $o(\Pi)$ after the prime majorant.

## 4. Restoring the diagonal and averaging the small primes

Setting $q=p$ during the large-prime comparison would fail. Then $p-q=0$ and the conditioned first form already excludes every large-prime hit of the second form away from $p$. The exceptional-prime count would have no force. The paper only restores $q=p$ and slopes dividing $N$ in the nonnegative product $J=\prod_{\ell<y}J_\ell$, after bounding $p/(p-1)$ by $1+O(x^{-\eta})$. This gives an upper bound without applying any of the preceding uniform errors to those restored pairs.

Let $t$ be uniform modulo $\mathcal P_y$. Direct multiplication of the local survival conditions gives
\[
 \sum_{p,q\in\mathscr P_r}J(p,q)
 =\frac1{M_y}{\bf E}_t
    1_{(t,\mathcal P_y)=1}
    \left(\sum_{p\in\mathscr P_r}1_{(N-pt,\mathcal P_y)=1}\right)^2 .
\]
For fixed real $r$ and any unit $t$, the inner count is
\[
 (1+o(1)) m_r
 \prod_{\substack{\ell<y\\\ell\nmid N}}\left(1-\frac1{\ell-1}\right)
  =(1+o(1))m_r M_y S(N).
\]
Indeed for each indicated prime there is one reduced forbidden class for $p$. The alternating brackets, with products $\le y^j=x^{o(1)}<U^{1/3}$, have one reduced class per product. Maximal Bombieri–Vinogradov at scale $U$, and partial summation on $(U/2,U]$, give arbitrarily small fixed logarithmic relative errors at the scale $m_r$. They absorb $1/M_y\ll\log y$. The class can depend on the whole unit residue $t$, since maxima are taken inside the modulus sum. Nothing requires $r$ itself to be an integer in this calculation. The Euler factor comparison with $S(N)$ has a uniform relative tail $O(L/y)$, including large prime divisors of $N$. Thus $M_y^{-1}$ cancels the probability of a unit $t$, and the square gives precisely $(1+o(1))m_r^2 M_y^2 S(N)^2$. Both compensating factors cancel those of the two sieve means and the original normalization.

## 5. Bin endpoints and required accuracy

For one fixed bin, the previous estimates give
\[
 Q_{\rm bin}\le
 (1+o(1))\frac{L}{G(T)G(R)}
          \int_{\rm bin}m_r\,dr+o(\Pi).
\]
Substitute $u=\log(x/r)/L$ and the uniform prime number theorem. The true lower edge for $u$ is $\eta+\log(2)/L$. Clipping there changes the integral below by $o(x)$, so for a fixed nonempty bin
\[
 \int_{\rm bin}m_r\,dr=(1+o(1))\frac{x}{2}\int_a^d\frac{du}{u}
       =\frac{x}{2}(\log(d/a)+o(1)).
\]
Using $G(R)=\kappa L+O(1)$, $G(T)=(1/2-d-2\kappa-\delta)L/2+O(1)$ and $V/\Pi\to V_0$, a fixed finite partition yields
\[
 \limsup_{N\to\infty,\ 2\mid N}\frac QV
 \le\frac{1}{\log(\zeta/\eta)}
     \sum_{[a,d]}\frac{2\log(d/a)}{1/2-2\kappa-\delta-d}.
\]
The denominator stays positive. This is an upper sum for the measure $du/u$. Refine after taking the limsup, then send $\delta$ down to zero. With $b=1/2-2\kappa$ the partial fractions $1/[u(b-u)]=(1/u+1/(b-u))/b$ give exactly the draft's formula. At fixed $\zeta>0$ the second logarithm stays bounded as $\eta\downarrow0$, while $\log(\zeta/\eta)$ diverges and $2/b\to4$.

The original variance criterion would already be met by an eventual upper bound $Q/V\le 1+10^{-7}/(4^{\lfloor1/\eta\rfloor}V_0^2)$ at its admissible parameters, because of the strict gap to the lower margin on misses. The present upper estimate is far larger. It proves an unconditional size bound on the ordered pair statistic at a prescribed even integer. No conclusion about the actual optimal constant or the absence of exceptions follows.
