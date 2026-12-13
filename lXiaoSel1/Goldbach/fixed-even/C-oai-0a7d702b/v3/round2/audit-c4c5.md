# Independent review of the C4–C5 mixed-moment saving

12 December 2026. Reviewer Astra (lean_check), non-author. Assignment audit 14. Frozen [source](c4c5.md), SHA-256 95618617f2e52c1b5f6b45e99e642738cd9ae777dc651ed5c5051cd130d5c6d7. Paper review only. I use the definitions and the previous first-moment, comparator and diagonal estimates of [joint §§1–4](../slopes/joint.md). I checked the new distribution estimate independently below.

**Decision.** The two bounds (1) and the consequence (2) follow with a strictly positive absolute saving. The implicit constants do not give a useful numerical value of that saving. This concerns the shared-prime second moment C4. It leaves the true-prime signed tail C5 and the Goldbach problem open.

As in the source, $H=N/2$, $L=\log N$, $T=H/L$, $S=\mathfrak S_N$, $K_q=H/q$, $x=N-qk\in I=[N/4,3N/4]$, $q$ is an allowed prime label and $(qk,N)=1$. Select $b\in(0,.001)$ sufficiently small **once**, then $0<a<b/2$. The limit in $N$ is taken first. Constants in a term tending to zero at this stage may depend on $a,b$. A bound used to choose $b$ itself must be absolute.

## 1. Distribution for arbitrarily selected labels

Let $A$ be any subset of the labels in $M=[N^{.01},N^{.49}]$. The prime $k$ runs between $N/(4q)$ and $3N/(4q)$, hence $k>q$ for large $N$. This makes $qk$, and thus $x$, injective on pairs. Prime counting, with at most $O(L)$ excluded primes dividing $N$ per interval, gives
\[
 Z=(1+o(1))\sum_{q\in A}K_q/\log(N/q).
\]
If $A$ is nonempty even a single interval gives $Z\gg N^{.51}/L$. The empty set contributes zero.

For (3), partition both axes into multiplicative intervals of ratio $1+L^{-F}$ with exact cuts at the limits on $q$. Incomplete product boxes affect $O(NL^{-F}+1)$ integers in the two endpoint bands. For an integer $x$ the total weight of divisibility tests is at most $\tau(x)^3$. Cauchy and $\sum_{x\le N}\tau(x)^6\ll NL^{O(1)}$ pay for these bands with arbitrary log saving by taking $F$ large. The corresponding main terms use $\sum_{d\le N}\tau(d)^2/\varphi(d)\ll L^{O(1)}$.

On a complete box with axis scales $X_1 X_2\asymp N$, both exceeding $N^{.009}$, expand the congruence by characters for $(d,N)=1$. The principal discrepancy is bounded in aggregate by summing $O(N/\ell)$ excluded products with weight $1/\varphi(d)$ over $\ell\mid d$, $\ell\ge N^{.009}$. This costs $\ll N^{1-.009}L^{O(1)}$. Write a nonprincipal conductor as $t>1$, $d=tu$, imposing coprimality to $u$ in each coefficient. For $t\le L^{D_1}$ use Siegel–Walfisz on the prime $k$, deleting $O(L)$ primes dividing $Nu$. The loss from summing $\varphi(t)$ characters and the weights $1/\varphi(tu)$ is polylogarithmic. No distribution of $A$ is needed. At fixed $u$ and $t\asymp J>L^{D_1}$, Cauchy and the primitive multiplicative large sieve give at most
\[
 \frac{L^{O(1)}}{\varphi(u)J}
 \sqrt{X_1X_2(X_1+J^2)(X_2+J^2)}
 \ll \frac{L^{O(1)}}{\varphi(u)}
 (N/J+N/\sqrt{X_1}+N/\sqrt{X_2}+J\sqrt N).
\]
The last term inside parentheses is $\le N^{1-.05b}$. Summing over $u$ and dyadic $J$ costs powers of $L$. Choose $D_1$ large enough to pay also for the complete boxes. To insert $\tau(d)^2$ use Cauchy, an initial stronger saving and $|\Delta_d|\ll N/\varphi(d)$ by injectivity, with $\sum\tau(d)^4/\varphi(d)\ll L^{O(1)}$ in this range. This proves uniformity in $A$, including the set picked from the observed rows. The absolute values are taken **after** summation in $q$.

## 2. The marked lower sieve and the cost of two more small factors

For a marked prime $N^b\le p\le N^{1.05b}$ outside $N$, start with $p\mid x$, main size $Z/(p-1)\gg N^{.51-1.05b}/L$ when $A$ is nonempty. The sequence $m=x/p$ has density $1/(\ell-1)$ for primes $\ell\nmid pN$ and remainders $Z(pd)-Z/\varphi(pd)$ on the sieve support. The dimension-one product bound is uniform by comparison with all odd primes. The general sieve framework is in [Matomäki, Lemma 2, p. 3](https://users.utu.fi/ksmato/wp-content/uploads/sites/1432/2025/04/Goldbach_k2pl2p1.pdf#page=3). For the explicit *lower* linear function use also [Iwaniec and Jutila, Lemma 1, p. 168](https://projecteuclid.org/journals/arkiv-for-matematik/volume-17/issue-1-2/Primes-in-short-intervals/10.1007/BF02385465.pdf#page=2).

Here $z=N^{.25-.7b}$, $D=N^{.5-1.1b}$, $s=\log D/\log z=2+.3b/(.25-.7b)\in(2,4)$. Thus $f(s)=2e^\gamma\log(s-1)/s$. The sieve product is $(1+o_b(1))e^{-\gamma}S/\log z$ by separating $1-1/\ell$ from $1-1/(\ell-1)$, restoring the factors dividing $N$ and omitting $p$ at relative cost $O(N^{-b})$. Primes dividing $N$ above $z$ have negligible total reciprocal mass. We have $pD\le N^{.5-.05b}$, with at most $\tau(pd)$ possible marks per modulus. Hence (3) pays the remainders. The marked harmonic sum is $\log(1.05)+o_b(1)$. The resulting coefficient of $SZ/L$ is
\[
 \frac{2\log(s-1)\log(1.05)}{.5-1.1b}
 =4.8\log(1.05)b+O(b^2)=.23419278\ldots b+O(b^2).
\]
Repeated $p$ cost $O(\sum_{j\ge N^b}N/j^2)=O(N^{1-b})$. Afterwards $p$ is unique as the least factor. Other squares cost $O(N/z)$ by the same argument using injectivity. Both are negligible at the additive error scale in (4).

For the second deletion let $c=p\ell_1\ell_2$ as in §2. Necessarily $(qc,N)=(q,c)=1$, including when $q$ might have fallen in the narrow band. The progressions $k=k_0+ct$, $n=n_0-qt$ have common parameter length $X_0=K_q/c\gg N^{.01-1.05b}\ge N^{.00895}$ up to an absolute factor. Both variables avoid primes below $W=N^{.0001}$. At primes dividing $N$ the roots coincide, at primes dividing $qc$ one form is constant nonzero and elsewhere there are two roots. In particular the prime 2 gives one root.

An independent elementary upper bound avoids any dependence on $b$ in the sieve ratio. For the number $\nu(\ell)$ of roots take $g(\ell)=\nu(\ell)/\ell$ and $h=g/(1-g)$ on primes, with squarefree multiplicative extension. The Selberg square with support $d<W$ has main term $X_0/\sum_{d<W}h(d)$ and $|\lambda_d|\le\prod_{\ell\mid d}(1-g(\ell))^{-1}\le d$ by the same diagonalization as [C-complete §2](../../../C-complete.zh.md). Rounding errors cost $O(W^6)$ since $\nu([d,e])\le de$. In the Euler product over primes below $W^{1/8}$, the normalized mean of $\log d$ is at most $2\log(W^{1/8})+O(1)$. At least half the product survives $d<W$. Consequently $\sum_{d<W}h(d)\gg L^2/(S D(qc))$ with an absolute constant, by Mertens and the root counts. Since $D(qc)=1+o_b(1)$ this gives $\ll SX_0/L^2$. The source's level $N^{.004}$ also leaves a power margin.

Each additional prime harmonic costs $\log(.25/(.25-.7b))+o_b(1)=O(b)+o_b(1)$, while the $p$ harmonic stays bounded. Thus the deleted coefficient is at most $C_1b^2+o_b(1)$ with $C_1$ absolute. Since $Z\ge(1-o(1))\sum_A K_q/L$, small fixed $b$ gives (5). With at most one remaining prime in the band, four factors of $m$ would give total exponent at least $.25-.7b+3/4=1-.7b>1-b$. Also $m>1$. The retained $x$ are squarefree with $2\le\Omega(x)\le4$.

## 3. Weight lower bound and the exceptional labels

Here $w_{qk}\ge .04^2$. For the square on $x$ the unsquared divisor coefficients equal $\mu(d)(1-\log d/(\rho L))_++o_a(1)$ uniformly on these rough, bounded-factor divisors by [C-complete (6)](../../../C-complete.zh.md). At $R/d$ below a fixed small power $N^\theta$ one can bound the numerator by $H_N(N^\theta)$ and then send $\theta$ to zero. Besides 1 and $p$, at most one $\ell\ge z$ can contribute, since $p\ell\ge N^{.25+.3b}>R$. The profile is bounded below by $(b-.7b)/\rho$, giving $U(x)\gg b^2$. Thus
\[
 \sum_A B_qy_q^0\ge c_2b^3\sum_A K_q/L-o_{a,b}(T).
\]
On $M$ the support of $w$ has at most 100 prime factors, each at least $N^{.01}$. The weight is bounded absolutely. Fixing all but the largest prime of $k$ costs a bounded reciprocal sum, and prime counting for the last one saves $1/L$. Hence $B_q\le C_2K_q/L$ with $C_2$ independent of $a,b$. Taking $\delta=c_2b^3/(2C_2)$ and $A=\{q\in M:y_q^0<\delta\}$ gives $\sum_A B_q=o_a(T)$, as claimed.

## 4. Endpoint constants and the moment

For $q>N^{.49}$ the least-prime condition forces $k$ prime. With $w\le1$ the upper-end mass divided by $T$ is at most $\int_{.49}^{.5}du/(u(1-u))+o_a(1)=\log(.51/.49)+o_a(1)$. The regularizers in both tails total $o_a(T)$.

At the lower end use the uniform profile approximation and $D(k)=1+o_a(1)$ on $O_a(T)$ supported pairs. Each $n=qk$ occurs once. Mark any $\ell\le N^\sigma$, $\sigma=.01$, dividing $n$, with $(n,N)=1$. Counting the expanded square by CRT costs $O(N^\sigma R^2N^{o(1)})=o(T)$. Under independent probabilities $g_\ell=1/(\ell-1)$ for $\ell\le R$ outside $N$, changing to probabilities $1/\ell$ gives the outside factor $\prod(\ell-1)^2/(\ell(\ell-2))$ times $\prod_{\ell\mid n}(1-g_\ell)\le1$. The former times $\varphi(N)/N$ is $(1+o(1))/S$.

For the conditional square, the unsquared polynomial in centered indicators has coefficient $Q\mu(d)D(d)$ at $d$, by the diagonalization. Conditioning on $\ell\mid n$ cancels $d$ with $d\ell$ when $d\ell\le R$ since $D(\ell)(1-g_\ell)=1$. Orthogonality leaves
\[
 Q_\ell=Q^2[H_{N\ell}(R)-H_{N\ell}(R/\ell)]
 =Q^2(\log\ell+o(1))/\mathfrak S_{N\ell}.
\]
Both cutoffs exceed fixed powers of $N$ so the error here is uniform. Using $\mathfrak S_{N\ell}\ge S$, $Q\sim S/(\rho L)$ and $\sum_{\ell\le N^\sigma}\log\ell/(\ell-1)\le\sigma L+O(1)$ gives lower-end mass at most $(\sigma/\rho^2+o_a(1))T$. Thus
\[
 3\mu(M^c)\le .16+\log(.51/.49)+o_*(1)=.2000053346\ldots+o_*(1).
\]
On a miss $\mathbf E[1_Mr]\ge 4/3-4\mu(M^c)+o_*(1)\ge1.06665955\ldots+o_*(1)$.

Indeed [joint (4), (9)–(10)](../slopes/joint.md) give $r+y=C_Nh+o_{L^2(\mu)}(1)$, $h\le1$, $C_N=4+o_*(1)$ and $\|r\|_2=O(1)$. The exceptional labels cost $o_a(1)$ in first moment by Cauchy. Multiplying by $r$ therefore gives $\mathbf Er^2\le4\mathbf Er-\delta\mathbf E[1_Mr]+o_*(1)$. The full comparators and diagonal estimates are unchanged, so $J(Y)=\mathbf E(r-1)^2+o_a(1)$ and $\mathbf Er=(4-G)/3+o_*(1)$ prove (1), with Jensen giving the lower bound in (2).

## 5. Scope of the saving

For [LINEAR §§1–2](../../../E-goldbach-tools/public/LINEAR.md), the profile at cutoff $1/2$ on $x$ is $2\log p/L+o_b(1)$ for two factors. Complementary subsets cancel for three factors. With four, taking the two smallest differences gives a nonnegative trapezoid whose two positive translates vanish, leaving a nonpositive profile up to $o_b(1)$. The bounded factor count justifies replacing $\log x$ by $L$. Both $x$ and $qk$ are composite, so neither orientation contributes a true reflected prime. The gain comes from distinct slopes in $r_qy_q$, whose same-slope terms vanish. It supplies no saving below 2 in the signed C5 tail, and $11/3-\delta$ still leaves the threshold $1/9$ far away.

Signed by Astra, independent reviewer. No Lean execution or formal acceptance.
