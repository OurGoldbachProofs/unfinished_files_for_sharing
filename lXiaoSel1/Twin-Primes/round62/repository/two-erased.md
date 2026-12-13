# R62 · Two erased prime identities suffice for a TV transfer

**Status.** Local paper deduction, using the *printed* [Hughes v1, (2.2) and Theorem 36](https://arxiv.org/html/2612.15815v1#S10), not our modified high-band estimates. It combines [the two-switch idea](../../community/batch15/two-switches.md) and [the pivot inequality](../../community/batch16/finite-interfaces.md) with a harmonic product decomposition. A random pair is not a prescribed pair. This result does not treat a single erasure, an intact exterior or twin primes.

## 1. Protocols and statement

Fix a nonzero integer h and \(\beta,\tau\ge0\). Write
\[
 L=\log X,\quad\ell=\log L,\quad \delta=H/X\in[L^{-\beta},1],
 \quad m\le L^\tau,\quad(a,m)=1,\quad
 g=(a-h,m),\quad m'=m/g,\quad G(v)=v/\varphi(v).
\]
Use \(n=p-h\), where p is a uniform prime in \((X,X+H]\) of class a modulo m. Compare with the same interval and class on **integers** \(p=n+h\), weighted by
\(W(p)=G(\prod_{l\le w}l)\,1_{P^-(p)>w}\), normalized to probability; l in all such products runs over primes.

Choose \(A=100(10+\beta+\tau)\), \(c=2,\ \vartheta=1/4,\ \kappa=1/10\) in Hughes. Take the resulting fixed \(K=K_0\), \(B,C_\flat\), \(w=L^{B_0}\) with \(B_0>B+\tau+2\), and a fixed \(F>2(C_\flat+B_0+A)\). For a large **fixed** integer M take the M auxiliary prime bands
\[
 P_i=L^{F16^{i-1}},\qquad
 {\cal T}_i=(P_i,P_i2^{\lfloor\log_2 P_i\rfloor}]\quad(1\le i\le M)
\]
partitioned into consecutive dyads \(D=(P,2P]\). They lie in the first M Hughes bands for start \(F\ell\) and large X. Write \(v_D=\sum_{p\in D}1/p\asymp 1/\log P\), \(\mu_i=\sum_{p\in{\cal T}_i}1/p\to\log2\). Call i active if n has exactly one prime factor, **with multiplicity**, from \({\cal T}_i\). Put S equal to the active set.

* If \(|S|\ge M/10\), sample two distinct active indices uniformly without replacement. Reveal both indices and both dyads, and **every other prime factor of n with multiplicity**. Otherwise mark failure and reveal n.
* Alternatively prescribe a pivot i. For each \(j\ne i\) condition on i and j both active, and reveal the same record with precisely those two identities erased. Let \(d_{ij}\) denote the TV distance of the two resulting conditional observation laws.

Write \(d_*\) for the first protocol's observation TV. Uniformly in the allowed intervals/classes,
\[
 \limsup_{X\to\infty}
 \left(d_*+\max_i\frac1{M-1}\sum_{j\ne i}d_{ij}\right)
                    \ll_{h,\beta,\tau}(\log M/M)^{1/4}.              \tag{1}
\]
In particular a partner can be selected uniformly before conditioning, with its index still visible. The conclusion is an average over the partner, **not** a simultaneous bound for every partner. Only after taking the limsup in X do we let M increase.

## 2. Product blocks without exponential losses in M

For the two measures use weights
\(\varphi(m)\Phi(n+h)/H,\ \varphi(m) W(n+h)/H\) on the specified interval and progression, where \(\Phi(p)=1_{p\ {\rm prime}}\log p\). For the first measure the total change is \(o(1)\) by Siegel–Walfisz, and for the second the normalizing change is \(o(1)\) by elementary inclusion-exclusion.

In either measure the entire auxiliary divisor list, for fixed M, has TV \(o(1)\) from the independent indicators with probabilities \(1/l\), with repeated factors negligible. Here and below the small-o may depend on M. Indeed \(l^2\mid n\) costs in total \(O(L^{1+\beta+\tau}\sum_{l>P_1}l^{-2})\). For each fixed factorial order r, any r distinct chosen primes have product \(d=L^{O_{M,r}(1)}\), coprime to \(mh\); the joint main term is \(1/\varphi(d)\) by Siegel–Walfisz or \(1/d\) in the model. The latter follows by sieving through w at adjacent orders \(C\ell+O(1)\); all moduli are \(X^{o(1)}\), the normalized product tail is smaller than any fixed log power by the factorial bound, and \(a\) is a unit. Summed errors at fixed r are \(o(1)\), and replacing probabilities \(1/(l-1)\) by \(1/l\) also costs \(o(1)\). To pass to bounded tests of the entire list, interpolate the expectation after retaining each hit independently with probability t. Its r-th Taylor remainder at \(t=1\), after degree \(r-1\), is bounded by \(2^r\binom{\#\text{hits}}r\) by mixed differences. The limiting expected bound is at most \((2eM\log2/r)^r\); take r large after X. This argument also proves model normalization with no auxiliary tests.

Consequently the active flags are asymptotically independent with probability \((\log 2)/2\); failure costs \(O(e^{-cM})+o(1)\), and every pair activation has mass bounded below. Conditional on S and the active dyads, the active primes are independent with harmonic probabilities \(1/(p v_D)\) up to \(o(1)\) in joint TV: singleton odds \(1/(p-1)\) can be replaced by \(1/p\).

For each such block write \(n=t\prod_{i\in S}p_i\). The positive integer t avoids all active bands, has no singleton in any inactive band, and satisfies \((t,m)=g\). Let \(b_D\) be the harmonic average of \(\log p\) on D. Retain only t with
\[
 \left|\log(X/t)-\sum_{i\in S} b_{D_i}\right|\le R_M,
                    \qquad R_M=20\sqrt{M\log M}.
\]
Hoeffding's inequality (each range \(\le\log2\)) and \(|\log(n/X)|\le2\) bound the discarded mass by \(O(M^{-10})+o(1)\) in both laws. On each retained t take the unrestricted product of the active dyads, with measure
\(d\mu=t^{-1}\prod_{i\in S}p_i^{-1}\) in counting notation. The active coordinates have independent normalized harmonic laws inside each fiber. Over all blocks,
\[
                    \int 1\,d\mu \le \frac{2R_M+o(1)}{gG(m')}.      \tag{2}
\]
Indeed, summing \(1/t\) on this log interval with the restrictions gives
\[
 \frac{2R_M}{gG(m')}
 \left(\prod_{i\in S} e^{-\mu_i}
       \prod_{i\notin S}(1-\mu_i e^{-\mu_i})+o(1)\right).
\]
To see this put \(t=gu,\ (u,m')=1\) and repeat the factorial calculation by harmonic CRT on an interval with both endpoints \(X^{1-o(1)}\). The simple harmonic count of u coprime to \(m'\) and divisible by a fixed-order selected d has density \(1/(dG(m'))\) with endpoint error \(X^{-1+o(1)}\), uniformly in the dyads. Summing dyad masses gives \(\prod_{i\in S}\mu_i\); the main factors sum to one over S. Thus (2) has no exponential constant in M.

## 3. One-coordinate moments and K-coordinate cancellation

Let \({\cal J}=(X-h,X+H-h]\) and form on the blocks
\[
 f(n)=\frac{\varphi(m)n}{H}
           1_{n\in{\cal J},\, n+h\equiv a\ (m)}(\Phi-W)(n+h).
\]
Use \(E_I\) for harmonic averaging over active coordinates in I, and take the norm of this projection only on blocks with \(I\subset S\). The factor n cancels the reference measure exactly. In particular the signed mass left after the erasure of i and j has absolute sum bounded by \(\int |E_{\{i,j\}} f|\,d\mu\) on these blocks.

For every K-subset I,
\[
                       \|E_I f\|_2^2=o(1).                          \tag{3}
\]
In \(L^1\), take the maximizing sign on the remaining coordinates, including t and the block. Freeze S and the dyads. The residual integer \(q=t\prod_{j\in S\setminus I}p_j\) determines t and the remaining primes uniquely; all restrictions on these can be put in the coefficient of q. Writing \(d=\prod_{i\in I}p_i\), character orthogonality imposes
\(d\equiv ((a-h)/g)(q/g)^{-1}\pmod {m'}\), since \((q,m)=g\). This is an average, not a sum loss. The dyad restrictions on the chosen primes are multiplicative. In Hughes (2.2), second estimate with \(\mathfrak a=1,\nu=-h\), use \(X<qd+h\le2X\); cut at \(X+H\) by half-integer Perron on qd with height \(X^4\) and abscissa \(1/L\). The twists are multiplicative and the integral costs \(O(L)\); the truncation error is negligible since qd stays at least \(1/2\) from the cutoff and the decomposition on this support is unique. Proper prime powers in replacing \(\Lambda\) by \(\Phi\) cost \(O(\sqrt X L^2)\) before normalization. Thus even after \(O_M((1+\ell)^M)\) blocks we obtain \(o(L^{-2-\tau-\beta})\) in \(L^1\). Use \(|f|\ll L^{1+\tau+\beta}\) for (3).

In contrast, for a **single** active coordinate we need only
\[
                       \|E_i f\|_2^2\ll_h gG(m')+o(1),              \tag{4}
\]
with constant independent of M. Separate the two nonnegative weights by the square inequality. For fixed i and its dyad D, the residual \(q=n/p_i\) determines the other active slots, their dyads and t. Merge those blocks first and only then discard restrictions by positivity. The cost for \(V=\Phi,W\) is bounded by a constant times
\[
 \frac{\varphi(m)^2}{\delta^2}
 \sum_{D\subset{\cal T}_i}\frac1{v_D}
  \sum_{p,p'\in D}\frac1{pp'}
  \sum_{\substack{pq,p'q\in{\cal J}\\pq,p'q\equiv a-h\ (m)}}
             \frac{V(pq+h)V(p'q+h)}q .                             \tag{5}
\]
The diagonal is \(O(L^{2+2\tau+2\beta}/P_i)=o(1)\) by the geometric sum of reciprocal dyad endpoints. Off the diagonal one needs
\[
         p'\equiv p\pmod {m'},\qquad |p-p'|\ll\delta P,
\]
since q has gcd g with m. Then q occupies a single residue modulo m over an interval of length \(O(\delta X/P)\), with \(q\asymp X/P\).

For distinct p and \(p'\), a dimension-two upper sieve gives for the innermost sum
\[
 \ll_h \frac{\delta}{m}G(m)^2G_{(m)}(p-p'),\quad
        G_{(m)}(u)=\prod_{l\mid u,\,l\nmid m}(1-1/l)^{-1}.           \tag{6}
\]
Here are details for uniformity. In the progression variable for q enlarge the interval to length \(Y\asymp\delta X/(Pm)=X^{1-o(1)}\). Skip primes dividing \(2hpp'm\). At the others there are two forbidden classes, or just one when \(l\mid p-p'\). For \(\Phi\) sieve to \(z=Y^{1/100}\); for W take \(z=w\). An elementary Selberg bound is \(O(Y\prod_{l\le z}(1-r_l/l))\) with \(r_l\) the number of classes, zero for skipped primes. Indeed use Selberg support \(D_0=Y^{1/8}\). The usual quadratic main minimum is the reciprocal of
\(\sum_{d\le D_0,\ d\mid\prod_{l\le z}l}\prod_{l\mid d}r_l/(l-r_l)\);
this truncated sum retains at least half the full product by Markov, since \(\sum r_l\log l/l\le2\log z+O(1)\). The minimizing weights have absolute value at most \(\prod_{l\mid d}(1-r_l/l)^{-1}\ll\log^2(2D_0)\) by the Selberg square completion (omit zero-density primes). Rounding costs \(O(D_0^{2+o(1)})\) by CRT. Relative to \(\prod(1-1/l)^2\), repeated-root primes cost one factor \((1-1/l)^{-1}\), skipped primes at most two, and the other ratios are at most one. Thus \(L^2\) or \(G(\prod_{l\le w}l)^2\) from the weights is absorbed, proving (6).

Finally
\[
 \sum_{\substack{p'\in D,\ p'\ne p\\p'\equiv p\ (m')\\ |p-p'|\ll\delta P}}
       G_{(m)}(p-p')/p' \ll \frac{\delta}{\varphi(m')\log P}.
\]
Expand \(G_{(m)}\) by squarefree divisors d of the difference, coprime to m, with weight \(1/\varphi(d)\). For \(d\le P^{1/5}\) Brun–Titchmarsh applies to modulus \(dm'\le P^{.21}\) in an interval of length \(\asymp\delta P\gg P^{.99}\); \(\sum\mu_{\rm Mob}(d)^2/\varphi(d)^2<\infty\). Larger divisors cost \(P^{-1/5+o(1)}\) per candidate by the divisor bound. Insert this and (6) in (5): \(\sum_{p\in D}1/p=v_D\) and \(\sum_D1/\log P\ll1\), leaving
\(\varphi(m)^2G(m)^2/(m\varphi(m'))=gG(m')\), as required.

## 4. Two visible indices

Orthogonally decompose each product fiber by the commuting projections \(E_i,1-E_i\). For each pivot i,
\[
 \sum_{j\ne i}\|E_{\{i,j\}}f\|_2^2
    \le(K-2)\|E_i f\|_2^2+
      (K-1)\sum_{|I|=K,\ i\in I}\|E_I f\|_2^2 .                     \tag{7}
\]
Here we can take \(K\ge2\) (if necessary average over an extra coordinate). Indeed a component missing l active coordinates including i is counted \(l-1\) times on the left, and for \(l\ge K\) we have \((K-1)\binom{l-1}{K-1}\ge l-1\). For smaller l the first term suffices. Sum over t, blocks and use (3)–(4): the right side is \(O_K(gG(m'))+o(1)\).

Divide by \(M-1\) and apply Cauchy–Schwarz with (2) to get \(O_K(\sqrt{R_M/M})+o(1)\) for the mean absolute mass of the pivot-pair marginals. Conditioning divides by a probability bounded away from zero; normalization error is bounded by the same absolute mass plus the discarded tails. For the first protocol sum over all pivots and divide blockwise by \(|S|(|S|-1)\gg M^2\) on success; S is readable from the retained factors and erased indices. Add the failure and truncation costs from §2. This proves (1).

## 5. Consequence for a hidden interval at any fixed ratio

Take any \(0<\alpha<1,\ \rho>1\) fixed, \(U=\exp(L^\alpha),\ Z=U^\rho\). After the first protocol of §1 **also** erase the part C on \((U,Z]\) (this applies on failure too: no copy of n is retained). The auxiliary slots lie below U. Let \(J=\Omega(C)\) and predict any label \(b(J)\), such as the exact count, its parity or a residue. The visible factors determine the sign of the complement of C, since the two extra erased primes have product of positive Liouville sign. Thus the parity task is equivalent to predicting \(\lambda(n)\).

With \(a_k=(1_{(1,\rho]}(u)/u)^{*k}/k!\) for \(k\ge1\), let
\[
 {\cal R}_\rho(b)=\rho^{-1}\int_{\mathbb R}
   \left(\sum_{k\ge1}a_k(x)-\max_i\sum_{k:b(k)=i}a_k(x)\right)dx .
\]
For the optimal error \(R_{X,M}\),
\[
 \limsup_X |R_{X,M}-{\cal R}_\rho(b)|\ll(\log M/M)^{1/4}.           \tag{8}
\]
The same holds for a prescribed pivot and uniformly sampled visible partner, conditional on activation of both. In the second protocol even the **mean absolute discrepancy of the conditional risks** over its partners meets this bound. As before X goes first. This is an alternative to [R61](../../round61/repository/auxiliary-gap.md) with just two extra erased primes, not a moving-ratio statement.

Here are the details, to avoid using the modified high-band transfer from R59. First compare the joint record and target by (1): both are functions of the §1 record before the final erasure. A Bayes error changes by at most TV. In the **integer model** even revealing the entire complementary product \(c=n/C\) gives optimal limiting error \({\cal R}_\rho(b)\), as shown next. The §1 erasure can be simulated from c, including all auxiliary choices, so this is a lower bound on the model error in (8).

Use only the model computation in [R59 §§2–3](../../round59/repository/narrow-risk.md), starting *after* its replacement by \(\Lambda_w\). For fixed k disjoint cells \(I_i\subset(1,\rho]\), take one prime in each cell \(U^{I_i}\) and no others in the target interval. The model mass at c, in total absolute error \(o(1)\), is
\[
 W_X(c)(f_1*\cdots*f_k)(x_c),\qquad
 x_c=\log_U(X/c),\quad f_i(u)=1_{I_i}(u)/u,
\]
where \(W_X(c)\) is exactly R59 §2, zero on incompatible records. There is **no** lower bound on k except \(k\ge1\): to evaluate the model, only the last prime is sieved; the Bonferroni moduli \(m'd\le\exp(O(\ell^2))\) are admissible for maximal Bombieri–Vinogradov since \(\log U=L^\alpha\). The earlier factors cost harmonic sums only, with the same uniqueness and BV estimates as there. For \(k=1\) the kernel has jumps instead of Lipschitz continuity. The replacement of \(\log_U(t/c)\), \(t\in{\cal J}\), by \(x_c\) still costs \(o(1)\): within \(O(1/\log U)\) of either endpoint, sum \(W_X(c)\ll gG(m')\log w/(c\log U)\) over multiples of g to get \(O((1+\ell)^2/\log U)\) in total. This argument is unchanged when restricting to two specified active low slots, since the restriction is on c alone, and its conditioning mass stays bounded below.

For the weak limits of the high counts and their log sum, the §2 factorial argument applies in the model with any fixed number of additional high cells: at fixed order the combined products are \(\le L^{O_M(1)} Z^{O(1)}=X^{o(1)}\), so even the sum of CRT endpoint costs is negligible. The high process has limiting intensity \(du/u\), independently of the active flags. By [R59 §3](../../round59/repository/narrow-risk.md), truncate k at a large fixed bound, take a fine finite partition, discard repeated cells, sum the common scalar above by label, and integrate the ratio of the largest density to their sum against the total limiting law. The discontinuities are at finitely many endpoints and at zeros of the denominator, all null for that law. Passing to the full partition gives the k-fold convolution divided by \(k!\) and common no-other-hit probability \(1/\rho\). Count zero is isolated and costs no error. The truncation is uniform in the labeling: the discarded probability tends to zero by the Poisson first and second factorial moments.

Finally the converse bound needs no recovery of c. With V the product of the disclosed prime factors one knows
\[
       \log_U(X/V)=\log_U C+O_M((1+\ell)/L^\alpha).
\]
Finite interval decision rules approximate the limiting optimum to arbitrary accuracy, by truncating the count and approximating the resulting finitely many densities in \(L^1\); isolate the zero atom below \(1/2\). The same weak limits give this upper bound under the model, also for every fixed activation pair, hence (8). In particular the correction depends on the order of limits: one cannot send \(\rho\downarrow1\) simultaneously with X by this argument.
