# Audit 93, third item. Critical interpolation for integer Jordan slopes

12 December 2026. Independent paper review by spectral. Reviewed [jordan-slopes.md](jordan-slopes.md), SHA-256 dec7f16ef7ee940cc7bf29c1ebfd7e8522093e9c08b0f9ca5aded4bf0078905a. All five review inputs and all seven batch 50 inputs match. This audit concerns only the third assignment.

**Verdict.** The implication, the critical rate, the finite test and both kinds of artificial constructions pass. The rate concerns the *square root* of a variance after the even-integer limsup at each fixed real parameter. The approximate theorem uses a uniformly separated sample set. Exact zeros need no separation. The missing estimate is still an upper bound for the actual integer-slope experiment. The marked application also retains the inputs of [full-layer](full-layer.md), including (T).

## 1. Growth for true primes and mass of short intervals

Use the paper's $N=2x$, $L=\log x$, $\Pi=x/(2L)$, $S$, $X=x/r$, $u=\log X/L\in[\eta,\nu]$, $0<\eta<\nu\le .1663$. Throughout this review $\eta,\nu$ are fixed and $N$ may tend to infinity along any common subsequence. Put $\kappa(n)=n/\varphi(n)$. Write $B=\max(1,|z|)$. Each factor satisfies
\[
 |1-e^{-zv}|\le \min(2,|z|v)e^{v(-\Re z)_+}\qquad(v\ge0).
\]
For $0<|z|<1$ use the second bound on every prime. Since $l>1$, at least one factor cancels $1/|z|$. Also $\sum_{p\mid l}v(p)\le u$. This proves the proposed pointwise majorant, continuously at zero. For real $z\ge0$ the cap 2 becomes 1.

Here is a direct check of the two-root sieve. Take $V=X^{.01}$, $U=V^{1/B}\ge2$, $w_p=B\log p/L$ on $p\le U$. The expected survival of the random zero-root exclusions gives precisely the product of $w_p$ over the tested primes dividing $l$. Dropping restrictions can only enlarge it. With $l=em$, $e\le\sqrt X$, a common factor of $re,N$ makes the prime term vanish, since $N-rem\ge x>re$. Otherwise for the prime term also exclude the reflected root where the coefficient is a unit. At each $p>3$ outside $erN$ the mean hit probability is $(k+1_{p\le U}(1-w_p))/p$, for $k=0,1$ indicating the constant or prime term. Discarding $p\mid e$ costs at most $(1-1/p)^{-2}(1+O(p^{-2}))$. A lost or merged root for $p\mid rN$, $k=1$, costs at most $(1-1/p)^{-1}(1+O(p^{-2}))$. Thus the product of actual mean survival probabilities is
\[
 \ll \kappa(e)^2\kappa(r)^k S^k/((\log V)^k\log U),
\]
by Mertens, $\sum_{p\le U}w_p/p\ll1$, and $\kappa(N)\ll S$.

To check the use of averaged hit probabilities $h_p$, extend $h$ and $g(p)=h_p/(1-h_p)$ multiplicatively on supported squarefree indices. Omit zero probabilities. Independence over primes enters in the complete residue and activation average. For $D_0=X^{.10}$ and the coefficients displayed in the paper this average equals
\[
 \sum_{d,e'\le D_0}\lambda_d\lambda_{e'}h([d,e'])
  =\sum_{f\le D_0}\frac1{g(f)}
      \left(\sum_{\substack{d\le D_0\\ f\mid d}}\lambda_d h(d)\right)^2
  =\frac1G .
\]
Indeed the first equality uses $1/h(n)=\sum_{f\mid n}1/g(f)$. In the inner sum collect the products $db$ from the formula for $\lambda_d$. For a squarefree product $m$ the sum $\sum_{f\mid d\mid m}\mu(d)$ vanishes unless $m=f$, giving $\mu(f)g(f)/G$. The coefficients have modulus at most one by adjoining divisors of $d$ to $b$. Under the full $g$-law the expected $\log d$ is at most $2\log V+O(1)$, so Markov keeps a fixed fraction of the mass. For each realization of the activations there are at most $2^{\omega([d,e'])}=X^{o(1)}$ residue classes per term. Thus the interval error is $X^{.20+o(1)}$ before multiplying by $O(L/S)$ in the prime case. The shortest interval has scale $X^{.5}$, and $\log V=.01uL$, so this proves (4).

Pairing complementary divisors of the squarefree middle-prime product costs at most
$2\prod_{U<p\le V}(1+\kappa(p)^2/p)\ll B$ after (4). Primes above $V$ cost at most $2^{100}$. The remaining factor is $L/(B\log U)=100/u$. If $U<2$, omit the zero-root restrictions and run the identical square without $1/\log U$. The pairing now costs $O(\log V)\ll B$ and $L/B\ll_\eta1$. For real nonnegative parameters neither pairing is necessary. This proves the first part of (3) uniformly.

For an independent route to the second part, repeat just the constant sieve with $B=1$, $U=V=Y^{.01}$ on the full interval $m\le Y$, with no multiple condition. Since $J_1(m)\le\prod_{p\mid m,\,p\le U}\log p/L$, this gives $\sum_{m\le Y}J_1(m)\ll Y/L$ for $x^{.4}\le Y\le x$. Expand $\kappa^2=1*c$ with $c$ nonnegative, squarefree supported and $c(p)=O(1/p)$. For $Y\ge x^{1-\nu}$ use $J_1(dm)\le J_1(m)$, the preceding bound for $d\le x^{.1}$ and $\sum_{d>x^{.1}}c(d)/d\ll x^{-.05}$ otherwise. The resulting bound $O(Y/L)$ for the weighted sum gives, by partial summation including the left endpoint,
\[
 \sum_{a\le u\le b}\theta_r\kappa(r)^2/r
                 \ll (1+\log(x^{b-a}))/L.
\]
This excludes a limiting atom at any fixed endpoint, including $\nu$.

## 2. Half-plane argument and the endpoint

Restrict first to any retained subset with $u\le b$. A failure of norm vanishing yields a subsequence with norm at zero bounded away from zero. Project onto the unit vector parallel to the value at zero for that $N$, using the weighted inner product linear in the variable being projected. The projection is entire and satisfies
\[
 |f_N(z)|\ll_\eta (1+|z|)e^{b(-\Re z)_+}.
\]
Normal convergence along a further subsequence gives an entire $f$ with $f(0)>0$, the same bound and $|f(t)|\le E(t)$ for every fixed positive $t$. Subsets may vary with $N$ since the full norm dominates each restricted one. A finite accumulation of zeros is impossible. On $\Re z>0$, $g=f/(C_\eta(1+z))$ is bounded by one. Mapping to the disk, Jensen gives $\sum \sigma_k/(1+|a_k|^2)<\infty$ for its zeros $a_k=\sigma_k+i\tau_k$, counted with multiplicity. In particular distinct exact zeros $t_j\to\infty$ with divergent reciprocal sum are impossible.

For approximate samples, divide out the disk Blaschke product of these zeros. The finite quotients stay bounded by one by the maximum principle on circles tending to the boundary. Compact convergence of the normalized factors follows from the disk Blaschke sum. The remaining quotient is bounded, holomorphic and zero-free. Its negative log modulus $H$ is nonnegative harmonic. On the positive axis,
\[
 -\log|g(x)|=H(x)+\sum_k\log\frac{|x+\bar a_k|}{|x-a_k|}.
\]
Here $x$ denotes only a half-plane coordinate. Harnack gives $H(y)/y\le H(x)/x$ at $y>x$. For $c=\lim H(x)/x$ it also gives $H(z)\ge c\Re z$ by centering at $x\to\infty$, since the lower Harnack ratio is $4x\Re z/(|z+x|+|z-x|)^2$.

Write $b_k(x)$ for the logarithmic term. At $|x-a_k|\ge x/2$ one has
\[
 b_k(x)/x\le 2\sigma_k/|x-a_k|^2
       \le26\sigma_k/(x^2+|a_k|^2).
\]
The far sum divided by $x$ tends to zero by domination. For samples with spacing at least $\delta>0$ discard those within $\delta/4$ of any zero. After a finite initial segment each deleted reciprocal is bounded by a constant times the corresponding Blaschke summand, and no zero deletes two samples. The remaining reciprocals still have divergent sum.

For a fixed zero with $A=|a_k|$ and retained samples at $|x-a_k|<x/2$, one has $x\asymp A\asymp\sigma_k$. At rank $n$ the distance is at least $n\delta/4$, since the interval of real parts within distance $d$ holds at most $1+2d/\delta$ samples. Hence
\[
 \sum_{\rm near}\frac{b_k(x)}{x^2}
    \ll A^{-2}\sum_{n\le C A/\delta}\log\frac{C A}{n\delta}
    \ll_\delta A^{-1}.
\]
Only zeros with $A\gg1$ occur after the initial deletion. Summing in $k$ is legitimate by the Blaschke sum. Consequently the near sum divided by $x$ has liminf zero on the retained samples. Nonnegativity yields $\liminf_j(-\log|g(t_j)|)/t_j=c$ on the full sequence, allowing infinite terms. The hypothesis on $E(t_j)$ now gives $c\ge\beta$.

For $b<\beta$ choose $b<\lambda<\beta$. On the right $|g(z)|\le e^{-c\Re z}$, and on the left the type bound of $f$ applies. Thus $e^{\lambda z}f(z)$ grows at most linearly on the plane and tends to zero along the positive axis. Cauchy's estimates force it to be the zero polynomial, a contradiction. At $b=\beta$ this step alone would fail, as $f=e^{-\beta z}$ illustrates. The strip mass from §1 bounds the remaining variance on $b<u\le\nu$ by $O_\eta(\nu-b+1/L)$. Sending $b$ up to $\min(\beta,\nu)$ proves the critical claim, including vanishing on $u\le\beta$. If $\beta\le\eta$, only the strip bound is needed. In particular the critical variance rate is $2\nu$, with the $N$ limit first.

## 3. True prime normalization, finite precision and use on misses

At zero $j_0(l)=\Lambda(l)$. There are $O(\sqrt X\log X)$ higher prime powers and each summand is $O(L^2)$, giving the claimed $O(X^{-1/2}L^3)$ error per normalized row. On prime slopes the bound at zero and $\log p\ge\eta L/2$ give $X^{-1}\sum_p(a_{pr}+1)\ll_\eta\kappa(r)/L$. Thus replacing $\log p$ by $uL$ costs this same order. Both errors tend to zero in norm by §1. The coefficient of $(F_r-m_r)^2/m_r$ after extracting $\theta_r/\Pi$ is
\[
       \frac{\Pi m_r}{r}\left(\frac{uL}X\right)^2
            =\frac{u^2 L m_r}{2X}=(1+o_\eta(1))\,u/4.
\]
The last equality uses the prime number theorem uniformly for $X\ge x^\eta$. The bounded norm permits the uniform coefficient replacement, proving (2).

For (7) the signed density for each slope is $-L\sum_{d\mid l}\mu(d)1_{[0,v(d)]}$, obtained using $\sum_{d\mid l}\mu(d)=0$. This is supported on $[0,\nu]$. The binomial difference pairs any scalar projection with $(1-e^{-hv})^m$ there. Extend the test smoothly using the proposed cutoff. Its zeroth and third derivative $L^1$ norms are $O(m^3q^{m-3})$ for the fixed interval and $q>1-e^{-h\nu}$. Fourier inversion against the uniform linear growth on the imaginary axis is absolutely convergent. Taking the supremum over projections and then the limsup gives (7) with the stated binomial costs. No uniform total variation of the densities or growing sample parameter has been assumed.

For the consumer take [scale-pairs (3)](scale-pairs.md) with its own fixed sufficiently small $\eta=b_{J-1}$. On the support $P^-(r)>X>x^\eta$ one has $\omega(r)\le K-1$, $K=\lfloor1/\eta\rfloor$. Each divisor contributes at most 2 to $A(r)$ since [the two marked branches](full-layer.md) are disjoint and each cutoff difference has modulus at most one. Thus $|A|\le 2^K$ and $\theta_r\ge d_\eta$. Also $m_r/\Pi\le 2/(\eta r)$ eventually and the Euler product on primes in $(x^\eta,x]$ is $(1+o(1))/\eta$ by Mertens. The dual squared norm is therefore at most $(8+o(1))4^K/(\eta^3 d_\eta)$. This recovers (8) with $c_*=.00102$ or $.00145$ on the stated routes. Since the signed support is contained in $u<\zeta=\nu-2\varepsilon$, the more general rate criterion already suffices at $\beta=\zeta$ for this consumer. It can even be applied only on that retained support. The estimates must hold on all large even integers or at least on any hypothetical unbounded sequence of misses to exclude such a sequence.

## 4. Artificial tests

In (9) first order the $k$ factors. On the compact support of the simplex weight every prime exceeds a fixed power of $X$. Summing the last prime gives $X/(2P\lambda_k\log X)$ to relative $o(1)$, with $P$ the other product. Replacing the actual exponents by exponents relative to $X$ costs $o(1)$ in the continuous integrand. The other prime sums have harmonic measure $d\lambda_i/\lambda_i$, uniformly by finite box approximation on the compact row range. Repeated factors contribute at most $O_k(L\sum_{j>X^{c_0}}j^{-2})=o(1)$ for some $c_0>0$. Multiplication by $L/t$ and division by $k!$ give the displayed normalization. At zero only $k=1$ survives.

For finitely many distinct positive $t_j$, the real exponentials with distinct nonzero frequencies $\pm t_j u$ give independence of the $h_j$. Their Gram matrix is uniformly invertible on the fixed closed subinterval. The two-prime term contributes $-GG^{-1}b$ after extracting the same component factor $1/(2ut_j)$ as for the prime term. Thus all requested limits vanish there, while the zero bias is $\epsilon/2$. Choosing $b<2\eta$ and sufficiently tight semiprime support places every proper divisor below $x^\eta/2$ eventually. The prime row factor exceeds $x^\nu$, so no other tested slope of the same $n$ exists. This is a consistent single sequence at each $x$. The changed rows have positive limiting weight by the stated prime harmonic integral.

In (10), fixing a selected union of cycles $T$ gives sign $(-1)^{|T|}$ from the permutation and factor expansion on $T$. Summation on its complement kills all terms except complement size zero or one. The surviving coefficients are $-m$ and $1$ respectively. The pushforwards to block sums are smooth bounded densities in the interior by integration along the fibers, with unit point mass at $k=1$ after the signed sum. Symmetrization preserves the integrals. Multiplying by $k!\prod\lambda_i$ exactly cancels the density denominator in (9). The resulting bracket has derivative $u$ at zero and is $O_m(e^{-\beta t})$ on the prescribed support for $t\ge1$. Bounded perturbations stay nonnegative for sufficiently small fixed $\epsilon$. They satisfy the analytic majorant by the constant sieve alone. For $\beta<\eta$ one can choose $m$ with $\eta(1-1/m)>\beta$, then $a,b$ just above $\eta$ so $b(1-1/m)<\eta$, and finally narrow the density support. Every proper divisor then remains below the tested slope range even after grouping factors into blocks. For $\eta\le\beta<\nu$ only the row-array construction is established. These examples impose no reflected-prime law. They do not disprove a stronger statement using additional arithmetic information.
