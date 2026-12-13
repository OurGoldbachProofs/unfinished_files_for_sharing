# Independent check of the unconditional rough Liouville comparison

Astra, assignment 2 of audit 60. The reviewed [audit-rough-parity-model.md, §5](audit-rough-parity-model.md) has SHA-256 c2fc306a0f6a36a2a6dc634991b4619f852d11029a8fe0d4cea7cc8c1e3d9cb4. Its references to (1)–(5) refer to [rough-parity-model.md](rough-parity-model.md), SHA-256 f33f54c0083854a94a598ede78430083f6c075964b88166cd55e8061dafea351.

**Verdict.** The proposed unconditional argument passes. It proves (1) and (2) up to the extended endpoint, and hence the stated signed boundary formula, for each fixed $1/10<\beta<1$ and $0<\delta<1-\beta$. The average is over auxiliary sieve moduli at each individual original divisor. Nothing here proves the individual nonprincipal character estimate (5) or the entire arbitrary-residue estimate (3). Section 5 below gives a separate check of the needed divisor bound using only classical Bombieri–Vinogradov for the fixed Möbius function in place of the moving-function transfer.

## 1. Exact external statements checked

I read the published versions of the following results. The SHA-256 entries identify the PDFs used for the checks.

* [Granville–Shao, *When does the Bombieri–Vinogradov theorem hold for a given multiplicative function?*, pp. 1–4, Theorem 2.1](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/FDFD27B36BF017F5F7B246E274D44622/S2050509418000142a.pdf/when-does-the-bombieri-vinogradov-theorem-hold-for-a-given-multiplicative-function.pdf#page=4), 347a96f443bc5303a92bd9d211d03eb16d515e7fd1f749745495e94c7d5f38de.
* [Sedunova, Theorem 1.1, p. 636](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1098.pdf#page=3), 45f6fe6061be96d5c375f1061876b425ad8315ba24b8578874d76b2f6a9f8722. The classical maximal theorem is quoted there. The maxima over endpoints and reduced residues are both inside the sum over moduli. The center is the endpoint divided by the totient.
* [Green–Tao, *Quadratic uniformity of the Möbius function*, equation (1.3), p. 1865](https://aif.centre-mersenne.org/item/10.5802/aif.2401.pdf#page=4), 573e18fd234b1d9588034d38edbf04c6c2c42dc81064a00858c295219a18def1. Davenport's estimate is uniform in the full real frequency modulo one, with an arbitrary fixed log saving for the **normalized** average. The [end of §5, p. 1882](https://archive.numdam.org/item/10.5802/aif.2401.pdf#page=21) also records the unconditional bound and the passage to initial intervals.
* For the additional check only, [Shao, *Gowers norms of multiplicative functions in progressions on average*, p. 961, introductory Bombieri–Vinogradov theorem](https://msp.org/ant/2017/11-4/ant-v11-n4-p06-p.pdf#page=3), 7787ed5b796bbdf15030284b49dc64ecba64fdfeadef2ec9618182a9822204d4. The version there explicitly includes $\mu$ and gives an exceptional-modulus count with arbitrary log saving, separately from the qualitative Gowers-norm statement.

I use these results as inputs. Their internal proofs, numerical effectivity of thresholds and any further zero-free half-plane are outside this review.

Write $x=N/2$, $L=\log x$, $W=\exp(L^\beta)$, $y=\exp(L^{1/10})$, and
\[
 F(n)=(-1)^{\Omega(n)}1_{P^-(n)>W},\qquad F(1)=1.
\]
The center in Granville–Shao is the reduced-class mean
\[
 \Delta(f,U;q,a)=\sum_{\substack{m\le U\\m\equiv a\bmod q}}f(m)
      -\frac1{\varphi(q)}\sum_{\substack{m\le U\\(m,q)=1}} f(m)
 \qquad ((a,q)=1).
\]
The distinction between their Theorems 1.1 and 2.1 matters here. The former starts from a global hypothesis about a fixed function. In the introduction to §2 on p. 3, the authors explain why a function depending on the outer parameter needs a uniform statement. Theorem 2.1 supplies exactly this. In each of its applications below the **same** $F$ using the original $W$ is kept for the full range of smaller arguments. No estimate for the convolution inverse of $F$ has to be supplied.

## 2. Applying Granville–Shao to a varying threshold

Fix a desired exponent $P>0$. For each real endpoint
\[
             \tfrac14\exp(L^{\beta+\delta})\le R\le x,\qquad
             l=\log R ,
\]
we have $l\gg L^{\beta+\delta}$, $l\le L$, $\log W/l\ll L^{-\delta}$ and $W=R^{o(1)}$ uniformly. In Theorem 2.1 take the ambient variable to be $R$, and set
\[
 A_0>1+(P+1)/(\beta+\delta),\quad \epsilon_{\rm GS}=1,\quad
 \gamma=2A_0+7,\quad R_0=R/l^\gamma,\quad Q=R^{1/2}/l^{B_0}.
\]
Here $B_0>A_0+5$ is a fixed number chosen after the prime estimate. The symbol $R_0$ is the lower scale in their prime hypothesis and is unrelated to the original $y$. For class membership, $F$ is completely multiplicative with $|F|\le1$. Its Dirichlet series has logarithmic derivative coefficients $F(p)^j\log p$ at $p^j$. This verifies the class $\mathcal C$ of p. 2 including the zero local factors of the coefficient sequence.

### 2.1. Prime hypothesis throughout $R_0\le U\le R$

On primes, $F=-1$ above $W$ and zero below or at $W$. Let $D$ be a sufficient logarithmic loss for the classical prime estimate at saving $A_0+4$. Increase it if necessary to absorb removal of prime powers. Take
\[
             B_0>\max(A_0+5,D+\gamma/2+1).
\]
For every $U\ge R_0$ in the required range, $\log U\asymp l$ and
$Q\le \sqrt U\,l^{-B_0+\gamma/2}\le \sqrt U/(\log U)^D$ for all large $R$. In passing from $\psi$ to the prime log sum, powers at all endpoints cost $O(Q\sqrt U\log^2 U)$ in total, also covered by this choice. Partial summation removes the prime logs, using the maxima over all endpoints up to $U$. Replacing the common main term for a reduced class by the actual average over those classes costs at most a factor two in the maximum error. This gives $\ll U l^{-A_0-2}$ for the prime-count discrepancy sum, with room.

Removing primes at most $W$ costs at most $2QW=R^{1/2+o(1)}$ in the sum. This is negligible even at $U=R_0$. Since $\log(R/R_0)=\gamma\log l$, the bound is within $U/(l^{A_0}\log(R/R_0))$ as required by their (2.1). There is a **single** $Q$ throughout the argument range.

### 2.2. Second hypothesis for all moduli and $\sqrt R\le U\le R$

Replacing rough Liouville by rough Möbius inside an additive twist costs $O(U/W)$ by summing $U/p^2$ over $p>W$. On prime powers one checks
\[
             \mu(n)1_{P^-(n)>W}=(\mu*1_{P^+\le W})(n).
\]
For $p\le W$ the two terms on each positive power cancel. For $p>W$ only the divisor one from the smooth factor occurs. For a smooth divisor $s\le\sqrt U$, the inner sum is twisted at frequency $s\alpha$ and has length $\lfloor U/s\rfloor$ with logarithm $\gg l$. The uniform Davenport bound at any fixed saving $C+2$ therefore gives total
\[
 \ll_C U l^{-C-2}\sum_{P^+(s)\le W}\frac1s
                  \ll U l^{-C-2}\log W .
\]
For larger smooth divisors Rankin gives, with $z=1/\log W$,
\[
 \sum_{\substack{s>\sqrt U\\P^+(s)\le W}}\frac1s
 \le U^{-z/2}\prod_{p\le W}(1-p^{-1+z})^{-1}
 \ll L^{O(1)}\exp(-cL^\delta).
\]
The product is polynomial in $L$ by Mertens and $p^z\le\mathrm e$, handling the finitely many smallest primes separately. The exponent saving holds even at $U=\sqrt R$. This proves, uniformly in real $\alpha$,
\[
           \left|\sum_{m\le U} F(m)e^{2\pi i\alpha m}\right|
                               \ll_{C,\beta,\delta} U l^{-C}.
\]
For one residue class, averaging the $q$ additive frequencies with the exact factor $1/q$ costs no factor of $q$. Averaging the reduced residue sums controls the correction term by the same bound. Thus $C=A_0+2B_0$ verifies the second hypothesis for **every** $q\ge1$. The saving is against $U$, with no $1/q$ attached.

### 2.3. Output and the principal sum

Theorem 2.1 now gives
\[
       \sum_{q\le Q}\max_{(a,q)=1}|\Delta(F,R;q,a)|
                  \ll Rl^{1-A_0}\ll_{P,\beta,\delta}RL^{-P}.           \tag{A}
\]
The loss of one log in the conclusion is paid for by $(\beta+\delta)(A_0-1)>P+1$. This statement is uniform in $R$ in the indicated range. It is not a sum of endpoint maxima.

For the principal sums take the frequency zero in §2.2 at $U=R$, increasing $C$ to convert powers of $l$ to powers of $L$. For $q\le x^2$, deleting nonunits costs $O(RL/W)$ because the only relevant divisors of $q$ are primes above $W$. Thus uniformly
\[
         \sum_{\substack{m\le R\\(m,q)=1}}F(m)
                                \ll_{P,\beta,\delta}R L^{-P}.           \tag{B}
\]
This also derives the needed principal estimate from Davenport alone.

## 3. Keeping the original divisor fixed

Fix a positive integer $d\le x\exp(-L^{\beta+\delta})$ and an arbitrary interval $I\subseteq(x/2,x]$. Write $X=x/d$. For
\[
  w_n^*=\frac{C_y}{S(N)}1_{(N-n,\prod_{p<y}p)=1}F(n)
\]
the sum on multiples of $d$ is zero if $F(d)=0$. Otherwise write $n=dm$ and extract the scalar $F(d)$. Complete multiplicativity handles common factors of $d,m$. On the nonzero support $dm$ is a unit at all primes below $y<W$, so primes dividing $N$ in that sieve are automatic. For every other sieve prime $\ell$, we must avoid exactly the reduced class $m\equiv N\overline d\bmod\ell$. This is valid without requiring $(d,N)=1$.

Take the Bonferroni brackets of consecutive orders $j-1,j$ with even $j\asymp C_A\log L$. For a signed summand the pointwise absolute error of either bracket is bounded by the degree-$j$ nonnegative gap since $|F|\le1$. CRT gives one residue per subset and at most a bounded endpoint error. Hence the cost before the local multiplier is
\[
 O\left(X\frac{(\sum_{\ell<y}1/\ell)^j}{j!}+E\right),
       \qquad E=y^j=\exp(O_A(L^{1/10}\log L)).
\]
All selected squarefree products are distinct and at most $E$. Choose $C_A$ large enough to make this $O_A(XL^{-A-4})$, since $E=X^{o(1)}$ uniformly. The same product bound counts every modulus in the retained bracket.

For each modulus $e$ the retained term is a reduced class sum. The interval for $m$ is the same $I/d$ for every $e$. Write it as the difference of two initial intervals with common endpoints $R_1,R_2\in[X/2-O(1),X]$. Empty intervals are trivial. Both endpoints satisfy the threshold for (A), and $E\le\sqrt{R_i}/(\log R_i)^{B_0}$ since $\log E=o(\log X)$. At each endpoint apply (A) to the **sum of the absolute discrepancies** over the selected products $e$, with $P>A+5$. The total for the two endpoints is $O(XL^{-P})$. There is no charge for the number of products, because each occurs once. Use (B) on their principal corrections with
\[
               \sum_e\frac1{\varphi(e)}
          \le\prod_{\ell<y}\left(1+\frac1{\ell-1}\right)=C_y.
\]
This costs $O(XL^{-P}C_y)$. Finally $C_y/S(N)\ll L^{1/10}$ and $|F(d)|=1$. The bracket and character terms combined are $O_{\beta,\delta,A}(XL^{-A})$.

The constants are independent of the two selected endpoints and of the original $d$. We may therefore take the interval supremum **after** adding the auxiliary moduli for that interval, giving
\[
 \sup_I\left|\sum_{\substack{n\in I\\d\mid n}}w_n^*\right|
                              \ll_{\beta,\delta,A} x/(dL^A).            \tag{C}
\]
This proves (1) even on the extended range. Summing (C) with saving $A+k+1$ proves (2) up to the same range, since $\sum_{d\le x}\tau_k(d)/d\le(1+\log x)^k$. The fixed-power range $d\le x^{1-\epsilon}$ follows for any fixed $\epsilon>0$ by first fixing $\delta$ with $\beta+\delta<1$. No assertion is uniform as $\delta$ tends to zero or as $\beta$ tends to one.

## 4. Consequences and limits

The projection onto units in [the original §3.1](rough-parity-model.md) remains valid for the divisor claims by the same elementary deletion arguments. For the projected pair a common factor $(d,N)>1$ makes the sum vanish. If $(d,N)=1$ the extra deleted signed mass is $O((x/d)L^{1+1/10}/W)$. If only the first measure is projected, the aggregate deleted mass with divisor weights is $O_k(xL^{k+2}/y)$ by summing multiples of $[d,p]$ for $p\mid N$, $p\ge y$. This last variant does not give a per-divisor estimate against the old model for every nonunit $d$.

In the [Möbius window](mu-window.md), $D=x^{1/2-\varepsilon}$ lies in the extended range, so (2) makes the total divisor-weighted discrepancy $o(\Pi)$ for $\Pi=x/(2L)$. Pair the least prime with its complementary divisors on $P^-(n)<z$. The remaining sum enters with a minus sign. Since $z=x^{.1515-2\varepsilon}>W$ eventually, the discrepancy there is $(-1)^{\Omega(n)} b_n$. Thus odd factor counts have positive exterior sign and the surviving values are $1$ on primes, $-2$ on balanced triples and $6-2R$ on the five-factor region, with $R$ there counting the pairs over half. The fixed model masses and the discarded-strip estimates of [the reviewed §4](audit-rough-parity-model.md) therefore give
\[
 \mathcal M^*_\varepsilon/\Pi=B_3+6I_5-J+O(\varepsilon)+o_\varepsilon(1).
\]
The stated coefficient bounds $[.094347630,.094510241]$ follow arithmetically from the cited outward bounds. I used those existing bounds, without rerunning their integration. This conclusion is for the artificial weights. For a general residue the residual modulus $D'=d/(b,d)$ would remain in $D'e$. Equation (A) supplies neither a $1/D'$ factor nor the individual nonprincipal estimate (5), so it cannot be substituted into the full conditional proof of (3).

## 5. Independent check at the smaller auxiliary levels actually needed

Here is a shorter route to (C) which avoids any uniform theorem about moving multiplicative functions. This additional argument is separate from the review of the published inputs in §§1–3. It only needs the following raw form at a sublevel, for $\exp(L^{\beta+\delta})/4\le R\le x$ and arbitrary fixed $P>0$,
\[
   \sum_{q\le R^{1/5}}\max_{(a,q)=1}
             \left|\sum_{\substack{m\le R\\m\equiv a\bmod q}}F(m)\right|
                  \ll_{P,\beta,\delta} R L^{-P}.                       \tag{D}
\]
The exponent $1/5$ easily contains the bracket moduli $E$ at both endpoints. No principal correction is needed if (D) is used directly.

First, the fixed-$\mu$ classical theorem quoted by [Shao, p. 961](https://msp.org/ant/2017/11-4/ant-v11-n4-p06-p.pdf#page=3) implies the raw analogue at length $V$, with any saving $(\log V)^{-H}$ for $q\le V^{2/5}$. For each dyad $Q'/2<q\le Q'\le V^{2/5}$ use saving $H+4$ in the exceptional-modulus formulation, which applies because $V^{2/5}<\sqrt V(\log V)^{-B(H+4)}$ eventually. The good errors sum to $O(V(\log V)^{-H-4})$ per dyad. On the at most $Q'(\log V)^{-H-4}$ exceptional moduli, use the raw bound $V/q+1$. The principal centers for the good moduli are negligible after summation by Davenport at zero and $\sum_{q\le V}1/\varphi(q)\ll\log(2V)$. This covers the center $\sum_{n\le V}\mu(n)/\varphi(q)$ in the quoted formulation. The reduced-mean variant would work as well. Indeed $\mu(n)1_{(n,q)=1}=(\mu*1_{s\mid q^\infty})(n)$, where the second function selects integers all of whose prime factors divide $q$. For $s\le\sqrt V$ Davenport at zero costs a harmonic factor $q/\varphi(q)\ll\log V$. For $s>\sqrt V$ and $z=1/\log\log V$, the harmonic tail is at most $V^{-z/2}\prod_{p\mid q}(1-p^{-1+z})^{-1}$. The product is $(\log V)^{O(1)}$ uniformly for $q\le V$, by splitting primes at $(\log V)^2$, using $p^z\le e^2$ on the smaller range and $O(\log V)$ possible larger divisors each of weight $O((\log V)^{-2})$. Thus the reduced center also saves every log power after summation. Summation of the dyads and the modulus-one estimate give the asserted raw bound. Endpoint lengths $V$ may be real.

Truncate the smooth convolution at $s\le\sqrt R$ and write
\[
 H_R(m)=\sum_{\substack{s\mid m,\ s\le\sqrt R\\P^+(s)\le W}}\mu(m/s).
\]
At a reduced class modulo $q$ only $(s,q)=1$ contributes, and the inner sum is the raw $\mu$ sum at size $V=R/s\ge\sqrt R$ in a reduced class. Here $R^{1/5}\le V^{2/5}$. Take absolute values after summing over the inner variable and apply the fixed-$\mu$ estimate for each $s$ before summing its harmonic cost $\ll\log W$. Since $\log V\gg L^{\beta+\delta}$, the resulting bound is $\ll R L^{-P}$ for any prescribed $P$ by increasing $H$.

The exceptional set $\mathcal T$ where $F(m)$ and $H_R(m)$ can differ for $m\le R$ consists of integers with either a prime square above the roughness cutoff ($p^2\mid m$, $p>W$) or a smooth divisor $s>\sqrt R$. By Rankin and square counting,
\[
        |\mathcal T|\ll R\big(W^{-1}+L^{O(1)}e^{-c L^\delta}\big).
\]
The tail cannot in general be paid by multiplying this count by the number of moduli. Instead choose an arbitrary residue $a_q$ at each $q\le Q=R^{1/5}$ and set $B(m)=\sum_{q\le Q}1_{m\equiv a_q\bmod q}$. CRT gives
\[
 \sum_{m\le R}B(m)^2\le R\sum_{q,r\le Q}\frac1{[q,r]}+O(Q^2)
                 \ll R(1+\log Q)^3+O(Q^2).
\]
The last inequality follows by writing $q=du,r=dv$ with $d=(q,r)$ and summing $1/(duv)$. Incompatible residues only decrease the counts. Since $|F-H_R|\le2\tau$ on $\mathcal T$, Hölder gives
\[
 \sum_{m\in\mathcal T}|F(m)-H_R(m)|B(m)
 \le 2|\mathcal T|^{1/4}
       \left(\sum_{m\le R}\tau(m)^4\right)^{1/4}
       \left(\sum_{m\le R}B(m)^2\right)^{1/2}
 \ll_{P,\beta,\delta} R L^{-P}
\]
using $\sum_{m\le R}\tau(m)^4\ll R(1+\log R)^{15}$. The residues may be chosen to maximize each absolute error separately. This proves (D) and hence the unconditional divisor statement directly from the bracket argument of §3. This cross-check does not purport to recover the full near-square-root auxiliary level in (A).
