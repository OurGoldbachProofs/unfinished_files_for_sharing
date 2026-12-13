# R61 · One auxiliary band restores the exact optimal error for all fixed gaps

**Status.** Local paper deduction from [R57 interlaced](../../round57/correlation/interlaced.md) and [R57 Poisson](../../round57/correlation/poisson.md), using the printed Hughes input there. No change to his register proof is needed here. Unlike [R59](../../round59/repository/narrow-risk.md) and [R60](../../round60/repository/narrow-saddle.md), this note withholds **additional low prime identities**. The full-exterior problem at the larger parameters is not solved by this result.

## 1. Observation and answer

Fix \(h\ne0,\ \beta,\tau\ge0,\ 0<\alpha<1\). As in R59 take \(L=\log X,\ \ell=\log L,\ XL^{-\beta}\le H\le X\), with p a uniform prime of one reduced class modulo \(m\le L^\tau\) in \((X,X+H]\). Let
\[
 U=\exp(L^\alpha),\quad Z=U^\rho,\qquad 1<\rho\le\rho_0
\]
for a fixed \(\rho_0>1\); the ratio \(\rho\) may vary. The target interval consists of the primes in \((U,Z]\); C denotes the part of \(p-h\) on this interval and \(J=\Omega(C)\).

Choose \(0<\eta<\theta<\min(\alpha,1/2)\), \(U_0=\exp(L^\eta),\ Z_0=\exp(L^\theta)\). The auxiliary set A consists of arbitrary primes between \(U_0\) and \(Z_0\), subject to at most \(O(1)\) intervals per logarithmic doubling band as in R57. Suppose \(\sigma_A=\sum_{l\in A}1/l\to\infty\). Reveal:

* **all** prime factors of \(p-h\) outside \(A\cup(U,Z]\), including their multiplicities;
* either the exact count \(J_A\) on A, with multiplicity, or just its parity.

Since the visible multiplicative sign and \((-1)^{J_A}\) are known, predicting \(\lambda(p-h)\) is exactly predicting \(J\bmod2\). More generally take any labeling \(b(k)\) of counts \(k\ge0\), e.g. their exact values or residues, and let \(R_X(b)\) be the least probability of predicting the wrong label. Put
\[
 f(u)=1_{(1,\rho]}(u)/u,\qquad a_k=f^{*k}/k!\quad(k\ge1),
 \qquad {\cal R}_\rho(b)=\frac1\rho\int_{\mathbb R}
  \left\{\sum_{k\ge1}a_k(x)-\max_i\sum_{\substack{k\ge1\\ b(k)=i}}a_k(x)\right\}\,dx.
\]
Count zero contributes no error. Uniformly in the labeling, the ratio and the sample parameters,
\[
 R_X(b)={\cal R}_\rho(b)+
 O\!\left(\ell L^{\theta-\alpha}+
 \begin{cases}
 (1+\sigma_A)^{-1/2}&\text{exact auxiliary count},\\
 e^{-\sigma_A}((1+\sigma_A)^{4K}+1+\ell)&\text{auxiliary parity only}
 \end{cases}\right),                                                \tag{1}
\]
where K is the fixed slot count in R57 interlaced. In particular both versions have the same limiting formula at **every** fixed ratio (use the first bound for both if \(\sigma_A\) grows very slowly, by forgetting the extra count information in the distributional approximation). For parity the integral is exactly R59 (1). We will also see that a rule using just one size coordinate attains the estimate, after accounting for the visible and auxiliary signs.

**Moving example.** Reveal auxiliary parity only, use \(A=(U_0,Z_0]\cap\mathbb P\) and \(\theta=\alpha/2\). For any fixed
\(C_0>4/\alpha\) take \(0<\eta<\alpha/2-2/C_0\). At
\(\varepsilon=\rho-1=C_0\log\ell/\ell\), or any larger \(\varepsilon\to0\), the parity and exact-target-count risks both satisfy the **relative** equivalent R60 (2). Indeed its exponent gives \({\cal R}_\rho(b)\ge L^{-2/C_0+o(1)}\), whereas (1) costs \(L^{-\alpha/2+\eta+o(1)}\). This uses only the integral calculation of R60, not its different iterated-limit arithmetic argument.

## 2. True records to an ordinary integer

Use R57's comparison at the **auxiliary** scale. Let B collect all primes through \(U_0\), and T every prime outside those and A, thus **including C**. The law of \((B,T,J_A)\) is within the first R57 error in (1), in total variation, of the independent triple
\[
                     ( B_*,\ T(N),\ \operatorname{Pois}(\sigma_A) ),
\]
where N is a uniform integer in \(\mathcal J=(X-h,X+H-h]\), and \(B_*\) has the local progression-adjusted small-prime law of R56. With only the parity the second error follows instead by R57 interlaced with a fair sign. These bounds apply before taking the designated target off T; projecting to the observation and label can only reduce the distance. The least prediction error changes by at most that distance: each individual rule is a bounded event, and then one takes infima.

In the comparison \(B_*\) and the Poisson count (or sign) are independent of \(T(N)\); they make no difference to predicting \(b(J)\). Equivalently it suffices to solve the ordinary integer problem where only \(T(N)/C(N)\) is revealed. Giving the predictor the whole \(c=N/C(N)\) can only make the task easier. Conversely the accessible size
\[
                   x'=\log_U(X/(T(N)/C(N)))
\]
differs from \(x_c=\log_U(X/c)\) by at most \(O(\ell L^{\theta-\alpha})\) outside an event of probability \(O_D(L^{-D})\), at any fixed D. Indeed \(c/(T(N)/C(N))\) divides the \(Z_0\)-smooth part of N. The probability the latter exceeds \(Z_0^{C_D\ell}\) is at most
\[
 O(L^\beta)\sum_{\substack{b>Z_0^{C_D\ell}\\P^+(b)\le Z_0}}\!\frac1b
   \ll L^\beta e^{-C_D\ell}\log Z_0,
\]
by counting multiples and a Rankin shift \(1/\log Z_0\). The factor \(L^\beta\) allows for the interval length, using the full range up to \(3X\) in that bound. Increase \(C_D\) as needed.

## 3. Rows of an ordinary integer

Here c ranges over integers with no prime divisor in the target interval. For \(k\ge1\) write \(p_k(c)=\Pr(N/C(N)=c,\ \Omega(C(N))=k)\) and \(W_c=1/(c\log U)\). We claim
\[
 \sum_{k\ge1,c}|p_k(c)-W_c a_k(x_c)|\ll(\log U)^{-1}.                \tag{2}
\]
For clarity in this sum and all uses below, \(c\ge1\), hence \(x_c\le L/\log U\). The following uniform sampling estimate will be used. On any interval \(I\subset[-1,O(\ell)]\),
\[
                    \sum_{x_c\in I}W_c=|I|/\rho+O_D(L^{-D})          \tag{3}
\]
for arbitrary fixed D. Indeed up to \(Y=X^{1+o(1)}\) in this range the number of c is \(Y\prod_{U<l\le Z}(1-1/l)+O_D(YL^{-D})\), with l prime. Apply Bonferroni with adjacent orders \(C_D\ell+O(1)\), using bounded reciprocal mass and total floor charge \(Z^{O_D(\ell)}=X^{o(1)}\). The product is \(1/\rho+O_D(L^{-D})\) uniformly by the prime number theorem; partial summation gives (3) after increasing D. On any unit interval of \(x_c\) without range restrictions the sum of \(W_c\) is \(O(1)\) by the unrestricted harmonic series.

To prove (2), truncate k at \(k_0=\lceil C\ell\rceil\). The true large-count tail is \(O_D(L^{-D})\): squares of hidden primes cost \(O(L^\beta/U)\), and the \(k_0\)-subset bound for distinct factors costs \(O(L^\beta)(\sum_{U<l\le Z}1/l)^{k_0}/k_0!\). For the model use the support \([k,k\rho]\), the unit-interval bound and
\[
 \sum_{k\ge1}(1+k)\big(\|a_k\|_\infty+\operatorname{Var}(a_k)\big)
            \ll_{\rho_0} 1.                                          \tag{4}
\]
In fact each summand before multiplication by \(1+k\) is at most \(3(\log\rho)^{k-1}/k!\) by convolution, so its tail also saves arbitrary log powers. Var is variation on the real line.

Order the k hidden primes and divide by \(k!\); repeated primes cause an error at most the square-event probability since a multiset has at most \(k!\) orderings. For the first \(k-1\) ordered primes of product \(d'\), integrate the last by the prime number theorem on \(\mathcal J/(cd')\) intersected with \((U,Z]\). The normalized contribution before division by \(k!\) is
\[
 \frac{W_c}{d'H}\int_{\mathcal J}
             f\big(\log_U(t/c)-\log_U d'\big)\,dt
\]
up to \(O_B(XL^{-B}/(cd'H))\) for relevant tuples, at every fixed B. This endpoint error is uniform even when the intersection is very short, since \(X/(cd')\asymp\) a point of \([U,Z]\). The summed error is negligible: \(\sum_c1/c=O(L)\) on \(c\le3X\), and the other sums give bounded exponential series after division by \(k!\).

The harmonic measure \(\sum_{U<l\le Z}l^{-1}\delta_{\log_U l}\) differs from \(f(u)\,du\) on every interval by \(O_B(L^{-B})\), uniformly by the prime number theorem. Replacing each remaining prime successively costs \(O_B(k C_1^k L^{-B})\) before the common weight and factorial: the last f is a translated function of uniformly bounded variation and the total masses are bounded by \(C_1=O_{\rho_0}(1)\). Thus with error of arbitrarily high inverse-log precision in summed norm we have
\[
                       W_c\,H^{-1}\int_{\mathcal J}a_k(\log_U(t/c))\,dt .
\]
The following elementary consequence of (3)–(4) will be useful twice. For \(0<r\le1/4\),
\[
 \sum_{\substack{k\le k_0\\k\ge1}}\ \sum_c W_c
      \sup_{|v|\le r}|a_k(x_c+v)-a_k(x_c)|
                \ll r+O_D(L^{-D}).                                    \tag{5}
\]
Indeed each oscillation is bounded by the variation measure in \([x_c-r,x_c+r]\), using the half-open representative for \(k=1\). Integrate (3) against these measures. Since \(|\log_U(t/X)|=O_h(1/\log U)\), (5) proves (2).

## 4. Optimality with less than the whole integer complement

With the full c, count zero occurs only at \(x_c=O_h(1/\log U)\), while every positive count requires \(x_c\ge1-O_h(1/\log U)\). Thus the zero atom is identified perfectly. For positive counts apply the error functional of [R60 §1](../../round60/repository/narrow-saddle.md), namely sum minus the largest grouped mass, at each c in (2). Its absolute change is bounded by the sum of the coordinate changes. The function of x obtained by applying this rule to the truncated \(a_k(x)\) therefore has uniformly bounded variation and supremum by (4). Quadrature by (3), then removal of the tails, gives full-c risk \({\cal R}_\rho(b)+O(1/\log U)\).

For a predictor with only \(T(N)/C(N)\), choose label \(b(0)\) at \(x'<1/2\), otherwise maximize \(\sum_{1\le k\le k_0:\ b(k)=i}a_k(x')\) over i, breaking ties arbitrarily. On the event \(|x'-x_c|\le r=C_D\ell L^{\theta-\alpha}<1/4\) the zero decision is still exact. For positive counts, on any such c the difference from the best true rule is bounded by twice the summed deviations from \(W_c a_k(x')\), plus the cost of the omitted tail. This follows by evaluating the winning coordinate at the true and proxy vectors and using the maximizing property in between. Notice that \(x'\) is a function of c in the ordinary model since the auxiliary prime factors are identified by divisibility in c. Equations (2) and (5) and the exceptional probability of §2 bound the total loss by \(O(\ell L^{\theta-\alpha})\). Since revealing more cannot increase least error, this also gives the matching lower estimate. Applying §2 in both directions proves (1).

**Interpretation.** Even after revealing the number of extra withheld factors, the full arithmetic identities of the other observed factors give asymptotically no advantage over one size measurement for this target. The auxiliary identities themselves were not revealed. The result is not a probability estimate on an individually prescribed visible record, and is not a prime-pair lower bound.
