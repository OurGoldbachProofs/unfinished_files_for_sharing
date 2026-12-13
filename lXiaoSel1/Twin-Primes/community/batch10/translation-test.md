# A test that a uniformly translated wheel fails

This note examines [the square question (Q)](both-least.md#3-the-proposed-question-fluctuation-on-actual-rows). It proves a *failure* of a proxy and two necessary aggregate biases for the actual row. Neither establishes nor refutes (Q) on integers.

## 1. A complete-period calculation

Fix p, q and the congruence \(n=n_0+pqk\) of [CY §3](finite-interfaces.md#3-application-to-two-hits-in-the-same-congruence-row). The allowed k interval has length \(T=X/(pq)+O(1)\gg X^{.30}\), counting integer indices. Write \(I(k)\) for the product of the local survival indicators, W for the product of primes up to \(\max(p,q)\), and \(V=\prod_{\ell\mid W}(1-|A_\ell|/\ell)\). For a uniform shift t mod W let \(N^*=\sum_k I(k+t)\), summing over the original k interval. In particular \(N^*(0)=N_{pq}\). By CRT and (2) of CY,
\[
  \mathbb E N^*=TV,\qquad
  \mathbb E(N^*-TV)^2
   =V^2\sum_{k,l}(K(l-k)-1)
   \ll T V^2 L^4.                                                  \tag{1}
\]
Indeed for each k the inner l-sum is over a consecutive interval, **including** the diagonal. This holds uniformly in every row. It controls arbitrary dependencies between rows as long as each shift has its stated uniform marginal, since the expectation of the sum of row squares adds. A common uniform shift modulo the product of all primes up to \(\sqrt X\) is one such law.

## 2. Two rectangles demand opposite signs

With \(u=\log_X p,\ v=\log_X q,\ \omega_u=\omega((1-u)/u)\), uniformly
\[
 V=(1+o(1))\frac{\mathfrak S e^{-2\gamma}}{\log p\,\log q},
 \qquad \frac{TV}{M_{pq}}=\frac{e^{-2\gamma}}{\omega_u\omega_v}+o(1).          \tag{2}
\]
For at odd primes below the two cutoffs the ratio of simultaneous survival to the product of the two single survival probabilities is \(1-(\ell-1)^{-2}\). The ratio at 2 is 2. Between the cutoffs there is only one sieve, with the smaller of p and q itself exempt since the other form is then constant and nonzero. Its correction \(1+O(X^{-a})\) is uniform. Mertens and [the ordinary marginal asymptotic](both-least.md#2-why-70-not-two-thirds) give (2). In particular \(TV/M_{pq}\) is bounded, and bounded away from zero. The Euler constant inequalities \(5/9<e^{-\gamma}<3/5\) used below follow from \(\sum_{i\le8}1/i-\log9<\gamma<\sum_{i\le100}1/i-\log100\); the rational exponential comparisons are checked by tail.py.

All rows in both of the following rectangles satisfy the .70 cap. Define \(m_R=\lim_X H^{-1}\sum_{(u,v)\in R}M_{pq}=\iint_R f(u)f(v)\,du\,dv\) with f as in (2) of the arithmetic note.

1. \(R_+=(1/3,.344)^2\). Here the ordinary quotient is a single prime away from a null face. The ratio in (2) is at least \((410/387)^2+o(1)>1.12\) because \(\omega_u=u/(1-u)\le43/82\). Also \(m_+\ge16(.344-1/3)^2>.00182\).
2. \(R_-=(.47,.49)\times(.17,.20)\). Here \(\omega_u\ge47/53,\ \omega_v\ge1/2\), so the ratio is at most \(.36\cdot106/47+o(1)<.82\). And \(m_-\ge.02\cdot.03\cdot4\cdot12.5=.03\).

If (Q) holds, take one subsequence with \(\mathcal E_X\le10^{-5}+o(1)\). On that **same** subsequence Cauchy on each rectangle implies
\[
 \liminf\frac1H\sum_{R_+}(TV-N_{pq})\ \ge .12m_+-\sqrt{10^{-5}m_+}>.00008,\qquad
 \liminf\frac1H\sum_{R_-}(N_{pq}-TV)\ \ge .18m_--\sqrt{10^{-5}m_-}>.0048 .    \tag{3}
\]
The right sides increase on the stated mass ranges. A uniform sign choice for the residual on all rectangles would be wrong under (Q).

## 3. Failure in probability, not merely in the mean

Write \(\|D\|^2=H^{-1}\sum D_{pq}^2/M_{pq}\) on the full visible region. From (1), (2), the lower bound on T and bounded total product mass,
\[
                  \mathbb E\|N^*-TV\|^2\ll L^4 X^{-.30}=o(1).
\]
But \(\|TV-M\|^2\ge (.12)^2m_++(.18)^2m_--o(1)>.000998\) for large X. The triangle inequality and Markov's inequality now give
\[
          \Pr\{\|N^*-M\|^2>.00099\}\longrightarrow 1 .
\]
Thus even exact averaging of the full local two-hit kernel with the right congruence obstructions will not by itself give the requested \(10^{-5}\) for genuine rows. This example quantifies a missing finite-length correction. The origin in the period is fixed by the arithmetic interval and the actual sizes of its least factors; its phases are **not** distributed according to this shift law.
