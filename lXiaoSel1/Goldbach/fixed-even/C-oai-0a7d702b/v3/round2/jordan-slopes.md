RIGOROUS_PARTIAL_RESULT

# Integer Jordan slopes and genuine prime-slope variance

12 December 2026. Astra, lean_check. Batch 50, SHA-256 ecb143bc18f0ee52ecf7b1da476dadd9dd18d180506bfa7097add19e411a7f8d. All seven fixed input digests matched. This is a local paper argument. The variance estimate required as input is open.

## 1. Statement

Fix $0<\eta<\nu\le .1663$. Use the true-prime normalization of [the tail calculation](jordan-tail.md) at every even $N=2x$. Write $L=\log x$, $\Pi=x/(2L)$, $v(d)=\log d/L$,
\[
 S=2\prod_{p>2}(1-(p-1)^{-2})\prod_{p\mid N,\ p>2}\frac{p-1}{p-2},
 \qquad a_n=\frac{1_{\mathbb P}(N-n)\log(N-n)}{S}.
\]
For integer $r>0$ set $X=X_r=x/r$, $u=v(X)$, and
\[
 J_1(r)=\prod_{p\mid r}(1-e^{-v(p)}),\qquad
 \theta_r=A_1(r)=(1-e^{-u})J_1(r).
\]
Use the rows with $u\in I=[\eta,\nu]$, or a specified subset of them. Let $m_r$ be the number of primes in $(X/2,X]$ and $F_r=\sum_{X/2<p\le X}a_{pr}$. Now use **all integers** $X/2<l\le X$ and complex $z$:
\[
 j_z(l)=\frac{L}{z}\prod_{p\mid l}(1-e^{-zv(p)}),\qquad
 Z_r(z)=\frac1X\sum_{X/2<l\le X}j_z(l)(a_{lr}-1).
\]
All prime products are over distinct primes. Here $l>1$ for large $x$. The removable value is $j_0(l)=\Lambda(l)$, since a single distinct prime contributes $\log p$ and two or more give zero. The weights $j_t$ are positive for $t>0$. For any set of retained rows $D$ write
\[
 V_{N,D}(z)=\sum_{r\in D}\frac{\theta_r}{r}|Z_r(z)|^2,\qquad
 E_D(t)=\limsup_N \sqrt{V_{N,D}(t)}.
\]
Without a subscript $D$ use all of $I$. All limits can be along the same arbitrary unbounded sequence of even integers. The variance equals the specified sum with factor $\theta_r/(x X_r)$ multiplying the squared unnormalized inner sum.

**Transfer.** Each of the following suffices for $V_N(0)\to0$.

1. $E(t)=0$ on a set of positive reals with a finite accumulation point, or on distinct $t_j\to\infty$ with $\sum_j1/t_j=\infty$. In the second case no spacing is needed. In particular one can use just the positive integers above any fixed threshold.
2. On $t_j\to\infty$ with a fixed positive lower bound for the gaps and $\sum_j1/t_j=\infty$, one has
\[
                 \limsup_j\frac{\log E(t_j)}{t_j}\le-\nu.            \tag{1}
\]
Use $\log0=-\infty$. Thus the critical rate $E(j)\le C e^{-\nu j}$, even $e^{-\nu j+o(j)}$, suffices. For a bound on the **variance**, double the exponential rate. In this condition $N$ tends to infinity at each fixed parameter before taking the rate. More generally, with $-\beta$ on the right for $\beta>0$, the variance at zero vanishes on $u\le\beta$, and $\limsup_N V_N(0)\ll_\eta(\nu-\beta)_+$.

On the compact interval this is exactly a vanishing criterion for the genuine prime bias, with normalization
\[
 \sqrt{V_{N,D}(0)}
 =\left(\frac1\Pi\sum_{r\in D}\frac{u}{4}\theta_r
               \frac{(F_r-m_r)^2}{m_r}\right)^{1/2}+o_\eta(1).      \tag{2}
\]
In particular any fixed smaller compact band inherits the conclusion. Section 5 gives a finite precision version and the signed consumer. Section 6 gives obstructions to using one large positive $t$, or an arbitrary finite set with exact limiting vanishing, and distinguishes slope arrays from a single sequence $a_n$.

## 2. A genuine two-root upper bound

Write $\kappa(d)=d/\varphi(d)$. The crucial uniform estimates are
\[
 \begin{split}
 \frac1X\sum_{X/2<l\le X}|j_z(l)|(a_{lr}+1)
       &\ll_\eta \kappa(r)\,B\,e^{u(-\Re z)_+},\qquad B=\max(1,|z|),\\
 \sum_{a\le u\le b}\frac{\theta_r}{r}\kappa(r)^2
       &\ll b-a+L^{-1}\qquad(\eta\le a\le b\le\nu).                 \tag{3}
 \end{split}
\]
For real $t\ge0$ the factor $B$ in the first bound can be dropped. Keeping both logarithms in the genuine prime estimate is essential. Counting only divisibility of $l$ and using $a\ll L$ loses one logarithm.

For each prime put $D_p=\min(2,Bv(p))$. Factoring $1-e^{-w}$ either directly or by integration on the segment from zero gives
\[
 |j_z(l)|\le (L/B)e^{u(-\Re z)_+}\prod_{p\mid l} D_p .
\]
When $0<|z|<1$, every $v(p)<1$ and the factor $|z|^{\omega(l)}$ supplies the required cancellation of the pole. Use continuity at zero. For real $t\ge0$ one can use $\min(1,Bv(p))$.

Take $V=X^{.01}$, $U=X^{.01/B}$. First suppose $U\ge2$. With $w_p=Bv(p)$ at $p\le U$ we have $0\le w_p\le .01$ and $\sum_{p\le U}w_p/p\ll1$. For $e\le\sqrt X$ the needed sieve estimate is
\[
 \sum_{\substack{X/2<l\le X\\e\mid l}}(a_{lr}+1)
       \prod_{\substack{p\mid l,\ p\le U\\p\nmid e}}w_p
       \ll_\eta \frac{X}{e\log U}\,\kappa(e)^2\kappa(r).             \tag{4}
\]
The constant is independent of the prime factors of $N$. To prove this, let $l=em$ and handle separately $k=0$ for the constant and $k=1$ for primality of $N-rem$. If $(re,N)>1$, the prime contribution is zero because $N-rem\ge x>re$. Otherwise drop primes through 3 and primes dividing $e$ from the local restrictions. At each remaining $p\le V$ forbid the root of $N-rem$ if $k=1$ and $p\nmid r$. At $p\le U$ additionally forbid the zero root of $m$ with independent probability $1-w_p$. For the prime term multiply survival by $O(L/S)$. These operations majorize the desired nonnegative sums.

In the complete residue mean the generic averaged hit probability is
\[
             h_p=\frac{k+1_{p\le U}(1-w_p)}p .
\]
For $k=1$, $p\mid r$ removes the reflected root and $p\mid N$ merges the two roots when $p\le U$. A merged root is always forbidden. In either case the loss in $1-h_p$ relative to the generic product is at most $1+1/p+O(1/p^2)$. Dropping $p\mid e$ costs at most $1+2/p+O(1/p^2)$. Consequently Mertens and the bound on $\sum w_p/p$ give
\[
       \prod_p(1-h_p)\ll
       \frac{\kappa(e)^2\,\kappa(r)^k S^k}
            {(\log V)^k\log U}
\]
where on the left the actual local probabilities are used. The product over primes dividing $N$ is absorbed by $S$ because the factors differ from $(p-1)/(p-2)$ by a relative $O(1/p^2)$.

For the interval count use the finite square from [Jordan tail §3](jordan-tail.md). Explicitly, omit zero hit probabilities and put $g(p)=h_p/(1-h_p)$, extended to squarefree supported $d$, $D_0=X^{.10}$, $G=\sum_{d\le D_0}g(d)$. The coefficients
\[
 \lambda_d=\frac{\mu(d)}G
     \prod_{p\mid d}(1+g(p))\sum_{\substack{b\le D_0/d\\(b,d)=1}}g(b)
\]
are bounded by one by adjoining all divisors of $d$, and $\lambda_1=1$. The square of $\sum_{d\le D_0}\lambda_d1_{\text{all primes of }d\text{ hit}}$ majorizes survival. Its complete mean over residues and activations is $1/G$ by the finite divisor identity in that calculation. In the probability law proportional to $g(d)$ over all supported squarefree integers the expected log is $\sum h_p\log p\le 2\log V+O(1)$, hence $1/G\ll\prod(1-h_p)$ by Markov. For each fixed activation a square term has at most $2^{\omega([d,d'])}=X^{o(1)}$ residue classes. The endpoint cost is $X^{.20+o(1)}$ before the prime multiplier. This is absorbed since $X/e\ge\sqrt X$ and $L\le\eta^{-1}\log X$. Also $\log V\gg_\eta L$. This proves (4).

Primes above $V$ contribute a bounded factor. For the middle primes $U<p\le V$ dividing $l$, let $M$ be their squarefree product. Complementary divisors of $M$ give
\[
       2^{\omega(M)}\le 2\sum_{\substack{e\mid M\\e\le\sqrt X}}1.
\]
This avoids a higher power of $B$ from splitting into batches. Apply (4) and sum over $e$, obtaining an extra factor at most
\[
           2\prod_{U<p\le V}(1+\kappa(p)^2/p)\ll B.
\]
Since $L/(B\log U)=100/u$, this proves the first bound of (3). For real nonnegative $t$, the middle product is at most one so take just $e=1$. If $U<2$ then $B\gg_\eta L$. The crude estimate $\sum_{l\le X}\tau(l)\ll X\log X$ alone would give $O_\eta(B^2)$ here. Instead use the same divisor pairing for **all** primes $p\le V$ and (4) with no random zero restrictions, taking $\log U$ in its denominator to be 1. Its proof is the identical single-root estimate for $k=1$, or simple counting for $k=0$. The Euler product now costs $O(\log V)=O_\eta(B)$, and $L/B\ll_\eta1$. Real nonnegative $t$ again needs only $e=1$.

For the second bound of (3), use $\sum_{m\le T}J_1(m)\ll T/L$ uniformly for $x^{.4}\le T\le x$ by [Jordan tail (4)](jordan-tail.md), also [the independent mean calculation (B)](audit-jordan-signal.md). Write $\kappa(r)^2=\sum_{d\mid r}c(d)$ with $c$ squarefree supported and multiplicative, $c(p)=\kappa(p)^2-1=O(1/p)$. Then $\sum c(d)/\sqrt d<\infty$ and $J_1(dm)\le J_1(m)$. For $x^{1-\nu}\le Y\le x$, sum first over $d\le x^{.1}$ using the mean bound, and bound larger $d$ trivially by $Y\sum_{d>x^{.1}}c(d)/d=O(Yx^{-.05})$. Hence $\sum_{r\le Y}J_1(r)\kappa(r)^2\ll Y/L$. Partial summation over the row interval proves (3), including closed endpoints.

## 3. Analytic transfer, with the exact and approximate quantifiers

Give the finite row space the norm $\|Z\|^2=\sum_{r\in D}(\theta_r/r)|Z_r|^2$ and inner product linear in the first argument. In a subset with $u\le b\le\nu$, (3) and Cauchy give, for every unit vector $h_N$ independent of $z$,
\[
 f_N(z)=\langle Z(z),h_N\rangle,\qquad
 |f_N(z)|\le\|Z(z)\|\ll_\eta (1+|z|)e^{b(-\Re z)_+}.              \tag{5}
\]
If the conclusion on that subset fails, take a subsequence with $\|Z(0)\|$ bounded below and $h_N=Z(0)/\|Z(0)\|$. By compact convergence on a further subsequence we get an entire limit $f$ obeying (5), with $f(0)>0$ and $|f(t)|\le E(t)$ for all real $t>0$. This use of a scalar analytic function avoids treating a squared absolute value as holomorphic.

Exact zeros with a finite accumulation point contradict the identity theorem. In the right half-plane put $g(z)=f(z)/(C_\eta(1+z))$ with $C_\eta$ large enough that $|g|\le1$. The half-plane Blaschke condition for a nonzero $g$ requires
\[
          \sum_k \frac{\sigma_k}{1+|a_k|^2}<\infty,\qquad
          a_k=\sigma_k+i\tau_k
\]
over its zeros with multiplicity. This rules out the second exact zero set, without a spacing condition.

Here is a proof of the extra step for approximate values. Map the right half-plane to the unit disk by $(z-1)/(z+1)$. Jensen's formula on increasing radii, after removing any zero at the center, gives $\sum(1-|w_k|)<\infty$ for the disk zeros. This is equivalent to the displayed condition. The disk factors $(|w_k|/w_k)(w_k-w)/(1-\bar w_k w)$ differ from 1 by $O_K(1-|w_k|)$ on compact sets, apart from the finitely many center factors. Thus their product converges there. Dividing by any finite subproduct preserves the bound 1 by applying the maximum principle on circles tending to the boundary. After dividing out all zeros the remaining function is zero-free and bounded by 1. Taking negative log moduli gives
\[
 -\log|g(x)|=H(x)+\sum_k b_k(x),\quad
 b_k(x)=\tfrac12\log\left(1+\frac{4x\sigma_k}{|x-a_k|^2}\right),
 \qquad x>0,                                                        \tag{6}
\]
where $H$ is nonnegative harmonic in the right half-plane. Harnack implies $H(y)/y\le H(x)/x$ for $y>x>0$. Write $c=\lim_{x\to\infty}H(x)/x$. For fixed $\Re z>0$, Harnack centered at $x$ gives
\[
 H(z)\ge H(x)\frac{1-|(z-x)/(z+x)|}{1+|(z-x)/(z+x)|}
       =H(x)\frac{4x\Re z}{(|z+x|+|z-x|)^2}.
\]
Sending $x\to\infty$ yields $H(z)\ge c\Re z$.

We verify that the zero terms cannot provide a uniform exponential decay rate on the specified samples. When $|x-a_k|\ge x/2$,
\[
            b_k(x)/x\ll \sigma_k/(x^2+|a_k|^2).
\]
Their sum tends to zero by the Blaschke condition. Write $\delta>0$ for the spacing of the samples $x=t_j$. Discard a finite initial segment and the samples within $\delta/4$ of a zero. Their reciprocal sum is finite since each zero accounts for at most one such sample and there $\sigma_k\asymp|a_k|\asymp x$. For the remaining samples and $|x-a_k|<x/2$ these comparabilities still hold. For each fixed zero,
\[
 \sum_{\substack{x=t_j\ {\rm retained}\\|x-a_k|<x/2}}
                       \frac{b_k(x)}{x^2}\ll_\delta |a_k|^{-1}.
\]
Indeed the ordered distances are at least $c_0\delta n$ at rank $n\ge1$ by spacing and the exclusion. Each log is at most $\log(C|a_k|/(c_0\delta n))$ by $b_k(x)=\log(|x+\bar a_k|/|x-a_k|)$. The sum of these positive upper bounds is $O_\delta(|a_k|)$ by the elementary log factorial bound. For zeros contributing here $|a_k|^{-1}\ll\sigma_k/(1+|a_k|^2)$. Summation in $k$ therefore gives a finite double sum. The retained samples still have divergent reciprocal sum, so along a subsequence the near contributions divided by $x$ tend to zero. By (6),
\[
        \liminf_j\frac{-\log|g(t_j)|}{t_j}=c .
\]
In particular the hypothesis with rate $\beta$ implies $c\ge\beta$.

If $b<\beta$, choose $b<\lambda<\beta$. The entire function $e^{\lambda z}f(z)$ has at most linear growth in the left half-plane by (5), and in the right half-plane by $|g(z)|\le e^{-c\Re z}$. It is a polynomial by Cauchy's estimates and tends to zero on the positive real axis. This contradicts $f(0)>0$. Hence the norm at zero vanishes on each $u\le b<\beta$. By (3) the remaining variance on $b<u\le\nu$ is $O_\eta(\nu-b+1/L)$. Sending $b$ up to $\min(\nu,\beta)$ proves the assertion, with (3) alone sufficient when $\beta\le\eta$. In particular at $\beta=\nu$ there is no residual endpoint term. No smallness of the constant multiplying $e^{-\nu t_j}$ was used.

## 4. Removing the prime powers and recovering the normalization

At $z=0$ the higher prime powers contribute $O_\eta(X^{-1/2}L^3)$ per normalized row by counting the powers and bounding both weights pointwise. For primes $p\in(X/2,X]$, $|\log p-uL|\le\log2$. Since $\log p\ge\eta L/2$ eventually, (3) at zero gives
\[
 \frac1X\sum_{X/2<p\le X}(a_{pr}+1)\ll_\eta \kappa(r)/L .
\]
The absolute error from replacing $\log p$ by $uL$ is bounded by the same quantity. The second bound of (3) therefore makes both errors $o_\eta(1)$ in norm. The prime number theorem gives $m_r=(1+o_\eta(1))X/(2uL)$ uniformly. Squaring the resulting main part,
\[
 \sum_{r\in D}\frac{\theta_r}{r}\left|\frac{uL}{X}(F_r-m_r)\right|^2
 =\frac1\Pi\sum_{r\in D}\theta_r
       \left(\frac{u^2 Lm_r}{2X}\right)\frac{(F_r-m_r)^2}{m_r}.
\]
The parenthesis equals $(1+o_\eta(1))u/4$. The norm is bounded by (3), proving (2).

## 5. Finite approximation and the consumer on misses

There is also a finite test allowing a **fixed positive** error tolerance. For any fixed $h>0$ and $1-e^{-h\nu}<q<1$,
\[
 E(0)\le\sum_{j=1}^m\binom mj E(jh)+C_{\eta,h,q}\,m^3q^{m-3},
                 \qquad m\ge3 .                                     \tag{7}
\]
Indeed
\[
 j_z(l)=-L\sum_{d\mid l}\mu(d)\int_0^{v(d)} e^{-zv}\,dv
\]
by $\sum_{d\mid l}\mu(d)=0$. Every scalar $f_N$ of (5) is thus a Laplace transform of a finite signed or complex measure on $[0,\nu]$. We need no uniform total variation bound for this measure. Choose a smooth cutoff equal to one on $[0,\nu]$ and supported where $|1-e^{-hv}|<q$. The alternating binomial difference of the $f_N(jh)$ pairs the measure against this cutoff times $(1-e^{-hv})^m$. Its derivatives through order 3 have $L^1$ norms $O_{\eta,h,q}(m^3q^{m-3})$. Fourier inversion and (5) on the imaginary axis give the same bound for the pairing, since $(1+|\xi|)^{-2}$ is integrable. Take the supremum over unit vectors and then the limsup to obtain (7).

For example, on the ordinary route take $\nu=.1663$, or on the marked route take $\nu=.14970$ with its additional inputs. Choose $\eta=b_{J-1}$ sufficiently small and fixed as in [scale-pairs §3](scale-pairs.md). That signed row result gives on misses coefficients $A(r)$ supported in $\eta<u<\zeta\le\nu$, $P^-(r)>X$, with $|A(r)|\le2^K$, $K=\lfloor1/\eta\rfloor$, and
\[
              \sum_r A(r)(F_r-m_r)\ge (c_* -o(1))\Pi
\]
for $c_*=.00102$ or $.00145$ respectively. Here the coefficient bound follows directly by counting the squarefree divisor terms on the retained support. In the marked route the two branches have disjoint support on the large part, so each divisor coefficient has modulus at most 2, and there are at most $2^{K-1}$ divisors since $r\le x^{1-\eta}$ and every prime factor exceeds $x^\eta$. Each difference of cutoff values has modulus at most one. On both routes $\theta_r\ge d_\eta=(1-e^{-\eta})^{K+1}$. Also
\[
 \frac1\Pi\sum_{\operatorname{supp} A}m_r
 \le \frac2\eta \sum_{\substack{r\le x\\P^-(r)>x^\eta}}\frac1r
 \le (2+o(1))/\eta^2
\]
by the uniform prime bound for $m_r$ from §4 and Mertens' product. Cauchy and (2) force
\[
           \liminf_{\rm misses}\sqrt{V_N(0)}
           \ge \Delta_\eta
           :=\frac{c_*\,\eta^{3/2}\sqrt{d_\eta}}{\sqrt{8}\,2^K}>0.   \tag{8}
\]
Thus the exact and rate conditions of §1 suffice on this band. So does taking $m$ sufficiently large that the last term of (7) is at most $\Delta_\eta/2$, and establishing $\max_{1\le j\le m}E(jh)<\Delta_\eta/(2(2^m-1))$. This is an existence statement for $m$ since (3) has unspecified constants. The step $h$ may be arbitrarily large and fixed. No bound on the variance of the smoothed integer experiment at those parameters is inferred here.

## 6. Limits of the transfer

The next examples test only what can follow from positivity, row structure and the analytic bounds. They do not satisfy the reflected-prime definition or all its distribution estimates.

### A prime-factor averaging identity

For a fixed $k\ge1$ let $l$ range over squarefree products of $k$ primes, and write $\lambda_i=\log p_i/\log l$ so $\sum\lambda_i=1$. Use a bounded continuous symmetric weight $H_k(u,\lambda)$ supported away from the faces of this simplex. Then, uniformly on compact row intervals at each fixed $t>0$,
\[
 \frac1X\sum_{X/2<l\le X}j_t(l)H_k(u,\lambda)
 \ \longrightarrow\
 \frac1{2ut\,k!}\int_{\sum\lambda_i=1}
      H_k(u,\lambda)
      \prod_{i=1}^k(1-e^{-tu\lambda_i})
      \frac{d\lambda_1\cdots d\lambda_{k-1}}{\prod_i\lambda_i}.      \tag{9}
\]
Here the arrow means the difference tends to zero, and at $k=1$ the integral evaluates at $\lambda_1=1$. For a proof, order the prime factors temporarily, sum the last prime by the prime number theorem in $(X/(2P),X/P]$ with $P=p_1\cdots p_{k-1}$, and replace the first $k-1$ exponents by $\log p_i/\log X$ and the last by $1-\log P/\log X$. These changes are $O(1/\log X)$ and uniform continuity suffices. On a slightly enlarged support all prime ranges have positive fixed lower exponents. The last prime contributes $(1+o(1))X/(2P\lambda_k\log X)$, and harmonic prime summation on the first $k-1$ variables gives the displayed integral by finite box approximation. Repetitions have total cost $O_k(L\sum_{j>X^{c_0}}j^{-2})=o(1)$ after normalization for some $c_0>0$, since each integer has at most $k!$ ordered factorizations here. Divide by $k!$. The proof also applies at $t=0$ by using the removable value in each factorized expression.

### No implication from arbitrary finitely many positive parameters alone

Fix any distinct $t_1,\ldots,t_d>0$. We construct a single sequence of artificial weights $a_n^*\in[0,2]$ at each $x$, depending on $n$ alone for that $x$, with $E(t_j)=0$ at these parameters and $\liminf_N V_N(0)>0$. Choose $[a,b]\subset(\eta,\min(2\eta,\nu))$ of positive length. Use only prime rows $r$ in this interval for the perturbation. On those rows the slopes changed will be primes or products of two primes with exponents near $1/2$ relative to $l$. Choose the neighborhood small enough that every proper divisor of a changed slope is below $x^{\eta-c_1}$ for some $c_1>0$. Also $r\ge x^{1-\nu}>x^\nu$. Hence for each changed $n=rl$ the only possible integer slope in the **entire** tested range $[x^\eta/2,x^\nu]$ dividing $n$ is $l$ itself. This verifies consistency even on the rows left unchanged.

Let $\rho$ be a smooth symmetric probability density in that neighborhood, positive on an interval. Put
\[
 b_j(u)=1-e^{-t_j u},\qquad
 h_j(u,\lambda)=(1-e^{-t_j u\lambda})(1-e^{-t_j u(1-\lambda)}),
 \qquad G(u)=\int \rho(\lambda)h(u,\lambda)h(u,\lambda)^T\,d\lambda .
\]
The components of $h$ are linearly independent on every open interval in $\lambda$, since their nonconstant exponentials have the distinct exponents $\pm t_j u$. Thus $G$ is positive definite and $G^{-1}$ is uniformly bounded on $[a,b]$. Set
\[
 H_1=1,\qquad
 H_2(u,\lambda)=-2\lambda(1-\lambda)\rho(\lambda)
                         h(u,\lambda)^T G(u)^{-1} b(u).
\]
Use $a_{rl}^*=1+\epsilon H_k$ on the indicated squarefree slopes and $a_n^*=1$ elsewhere, with $\epsilon>0$ small enough for the claimed bounds. By (9) the vector of limiting numerators at the prescribed parameters is proportional componentwise to $b-GG^{-1}b=0$. The convergence is uniform on the changed rows. At zero only the prime slopes remain, giving $Z_r(0)=\epsilon/2+o(1)$. The changed prime rows have positive limiting weight by Mertens:
\[
       \sum_{\substack{r\ {\rm prime}\\a\le u\le b}}\frac{\theta_r}r
       \ \longrightarrow\ \int_a^b
       (1-e^{-u})(1-e^{-(1-u)})\frac{du}{1-u}>0.
\]
This also explains why the number of samples in (7) must depend on the desired precision.

### A rate obstruction for general row arrays

For every $0<\beta<\nu$ there are nonnegative bounded row arrays with $E(t)=O(e^{-\beta t})$ for $t\ge1$ but a positive limiting zero-parameter bias. Here weights may depend on $(r,l)$ separately. The examples obey the same complex upper bounds, by applying the constant part of (4) and boundedness. Thus a smaller rate is insufficient from the analytic bounds and the Jordan kernels alone.

Take $\max(\eta,\beta)<a<b<\nu$ and perturb the prime rows on $[a,b]$ as above. Choose $m\ge2$ and a smooth symmetric probability density on $v_i>0,\ \sum_{i=1}^m v_i=1$ supported near $v_i=1/m$, so that $a(1-v_i)>\beta$ throughout. For $y_i=e^{-tu v_i}$ use the identity
\[
 \frac{(-1)^{m-1}}{(m-1)!}\sum_{\sigma\in S_m}\operatorname{sgn}(\sigma)
      \prod_{B\ {\rm cycle\ of}\ \sigma}\left(1-\prod_{i\in B}y_i\right)
       =\sum_i\prod_{j\ne i}y_j-m\prod_j y_j .                       \tag{10}
\]
Indeed a monomial supported on $T$ before the outer multiplier has coefficient $(-1)^{|T|}|T|!\sum_{\tau\in S_{m-|T|}}\operatorname{sgn}(\tau)$ by separating cycles in $T$ and its complement. Only $|T|=m-1,m$ survive.

For each permutation with $k$ cycles, push the density forward to the $k$ block sums $\lambda_B=\sum_{i\in B}v_i$. This gives a bounded smooth density on the interior, supported away from the faces, by integrating in the unused coordinates of this surjective linear map between the affine spans. Symmetrize over the block order. Sum these densities for each $k$ with the signed coefficients of (10), and denote the result by $g_k$. At $k=1$ this is mass 1. In (9) take $H_k=k!(\prod_i\lambda_i)g_k$, and use $1+\epsilon H_k$ with one sufficiently small positive $\epsilon$ as before. The limiting bias for each changed row is
\[
     \frac{\epsilon}{2ut}\,
       \mathbb E\left[\sum_i e^{-tu(1-v_i)}-m e^{-tu}\right].
\]
At zero it is $\epsilon/2$ and for $t\ge1$ it is uniformly $O(e^{-\beta t})$. This proves the array claim. When $\beta<\eta$ one can additionally take $a,b$ just above $\eta$ after choosing $m$ large, with $b(1-v_i)<\eta$ on the support. Every proper divisor is then too small for another tested slope, so this last version also gives a single sequence $a_n^*$. For $\eta\le\beta<\nu$ the argument asserts only an array obstruction. Whether the full arithmetic of true primes permits a weaker criterion remains open.
