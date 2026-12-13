# Short progressions for the actual C3 section after narrow convolution

12 December 2026, dioph. Batch 19. Paper derivation for independent review, under global primitive Dirichlet GRH including RH. Uses [C2 §§2–4](c2.md) and [its review](audit-c2.md), the spatial upper sieve of [the direct test §§2–3](c3-direct.md), and the transfer of [the strip test §§2,5](c3-strip.md). No new ratios or prime-pair hypothesis. No Lean execution. I checked the five batch input hashes.

## 1. Statement and costs

Let $N=M_0+bD\in[Y,2Y]$ for $1\le b\le H$, with $Y,H,D$ positive integers and $DH\le Y$. Sum over **even** terms only. Write
\[
 L=\log(8Y),\quad B=\log L,\quad \kappa_n=n/\varphi(n),\quad
 g_0=(M_0,D),\quad P=1+BDH/Y,\qquad
 \mathcal E=\frac{\kappa_D}{\kappa_{g_0}^2}\sqrt H\,L^3 B\sqrt P .
\]
We take $H\ge L^5$ below, sufficient for every nontrivial application since $\kappa_D\ll B$. The observable uses the original $N$-dependent parameters $B_N=\log\log N$, $\alpha_N=2/\log N$, $R=\exp(10B_N^2/\log B_N)$ and $T=B_N+\log(100B_N)$ of [the moving section](c3-moving.md). In particular $B_N=B+O(1/L)$. No frequency offset is changed.

Fix a real even $C^\infty$ function $\chi$, supported on $[-1,1]$, bounded by one and equal to one on $[-1/2,1/2]$. For $1\le h\le(\log Y)/4$ set $K=e^h$,
\[
 K_h(x)=\frac h{2\pi}\int\chi(t)e^{ihxt}dt,\qquad
 S_{N,h}=K_h*\left(N^{\alpha_N+i\,\cdot}\,f_N\right).
\]
This kernel has mass one and width of order $1/h$ with rapid tails. The oscillatory phase is **inside** the convolution. Without it the time cutoff would be centered at a different location.

For each fixed $A>0$ there is a common $\eta_Y\ll L^{-2+o(1)}$ such that
\[
 \boxed{\displaystyle
 \sum_N\frac1B\int_{-2B}^{2B} (|S_{N,h}(u)|-\eta_Y)_+^2\,du
 \ll_{A,\chi}\mathcal E\,\frac{K+K^2/B}{(1+h)^A}.}                   \tag{1}
\]
The bound holds uniformly in the displayed range of $h$. The constant depends on $A$, with no optimization over growing exponents. Consequently the count of terms with root mean square on any fixed interior band of length $\gg B$ exceeding $t\ge2\eta_Y$ is at most the right side of (1) times $O(t^{-2})$, with the constant depending on the relative length. Even an interval selected individually for each $N$ is allowed.

For any $h\to\infty$ in the stated range, a sequence with this mean square tending to zero must have central prime representations at **every fixed multiple** $kN$ on scale $kN/B$. In particular such an upper estimate for each sufficiently large even $N$ suffices for eventual Goldbach under the hypothesis above. More precisely the same implication works on any one interior interval of length at least $C\log B$ as in §5. In (1) a shorter test of length $s$ costs the ratio $B/s$ when obtained from the integral over the whole band.

There is a separate, cheaper consequence. For each fixed $k\ge1$ there are absolute $c,C>0$ such that apart from $O_k(\mathcal E)$ terms,
\[
 \#\{(p,p'):\ p+p'=kN,\quad |p-kN/2|\le C kN/B,\quad p,p'\ {\rm prime}\}
 \ \ge\ c\,\frac{(kN)^2}{B\varphi(kN)\log^2(kN)}.                    \tag{2}
\]
The constants for the exceptional count may absorb a finite list of fixed $k$. The proof uses the same frequency estimate before paying for the smoothed spectrum.

## 2. A vector estimate on a subprogression

For any fixed $k$ put $X=4kY$, $M=kN$, $D'=kD$, $L_k=\log(8kY)$ and $w=M/X=N/(4Y)$. Use the measure $\nu_M$ of C2, with $(n,M)=1$ and model $\mathfrak S(M)\,dr$. Write
\[
 d_j(M)=\int e(jwr)\,d\nu_M(r),\qquad e(t)=\exp(2\pi i t).
\]
Use a block of $n$ consecutive progression terms with $nD'\le kY$. Form the $F,P_{\rm arc},R_{\rm arc}=F-P_{\rm arc}$ of C2 for this block, with $J_n=\lfloor n^{1/4}/4\rfloor$ and the unchanged common $X$. Subscripts $j$ translate by $j/X$. For $1\le T_1\le J_n$ and fixed complex coefficients supported on $|j|\le T_1$, put $C(t)=\sum c_j e(jt)$. Then
\[
 \left\|\sum c_j F_j\right\|_2^2+
 \left\|\sum c_j P_{{\rm arc},j}\right\|_2^2\ll X L_k\sum|c_j|^2.          \tag{3}
\]

For the first term Parseval gives $\sum_m\Lambda(m)^2e^{-2m/X}|C(m/X)|^2$. Restrict first to $m\le X L_k^2$. Split each period of length $X$ into $O(T_1)$ intervals of comparable length $X/T_1$. Each costs $O((X/T_1)L_k)$ in squared Mangoldt weight. Indeed sieve primes on an interval of length $U\asymp X/T_1\gg X^{3/4}$ with squarefree Selberg radius $U^{1/12}$ and one forbidden residue per prime. The denominator is $\sum_{d\le U^{1/12}}^{\rm sf}1/\varphi(d)\gg\log U$ by including the squarefree harmonic sum, and the $O(U^{1/2})$ rounding bound follows from the same coefficient bound $|\lambda_d|\le d$ as in [the interval sieve](../audit-dilation.md). Prime powers through $X L_k^2$ cost $O(\sqrt X L_k^4)$ in total. The sum of squared suprema of $C$ over the partition is $\ll T_1\|c\|_2^2$ by the derivative estimate in C2 §3. Sum the exponential weights over periods. Beyond the truncation $\|C\|_\infty^2\ll T_1\|c\|_2^2$ suffices.

For the second term, the unions of all shifted arcs belonging to different centers are disjoint by the spacing in C2 §4, since
$D'(2J_n\sqrt n+2J_n^3)/X<1$ for large $n$. At a center of denominator $d$ put $q=d/(d,D')$, $w_q=\sqrt n/(qX)$. For $|\beta|\le w_q/2$ all shifts are active. With $Z(\beta)=(X^{-1}-2\pi i\beta)^{-1}$,
\[
 \int_{\mathbb R}\left|\sum c_j Z(\beta+j/X)\right|^2d\beta
 =X\int_0^\infty e^{-2t}|C(t)|^2dt\ll X\|c\|_2^2 .
\]
Outside this inner interval the shifted arc contribution costs $O(\|c\|_1^2/w_q)\ll X\|c\|_2^2$ since $|j|/X\le w_q/16$ and $T_1 q\ll\sqrt n$. Summing with the squared rational coefficients costs $O(\sum_{d\le D'J_n}1/\varphi(d))=O(L_k)$.

By C2 (4), Cauchy against a progression polynomial, and (3), each of the maps from $c$ to the block vector
\[
 \sum_j c_j\widehat{R_{\rm arc} F_j}(M),\qquad
 \sum_j c_j\widehat{R_{\rm arc} P_{{\rm arc},-j}}(M)
\]
has norm $\ll\sqrt{\kappa_{D'}}X n^{1/4}L_k^{3/2}$ from $\ell^2$ to $\ell^2$. Indeed the residual times the dual polynomial has squared integral $\ll\kappa_{D'}X\sqrt n L_k^2\|v\|_2^2$ by C2. The same bound holds on any subset of output coordinates. A varying vector $c_b$ can therefore be used at cost
\[
 \|c_{\rm first}\|_2+\sum_{b\ {\rm consecutive}}\|c_{b+1}-c_b\|_2
\]
in place of $\|c\|_2$, by summing increments on suffixes.

One must pay for this variation even if the original coefficients were fixed. In the identity $FF_j-P_{\rm arc}P_{{\rm arc},j}=R_{\rm arc}F_j+P_{\rm arc} R_{{\rm arc},j}$ the second term becomes $e(jw)\widehat{R_{\rm arc}P_{{\rm arc},-j}}(M)$ at coefficient $M$. This explains the subdivision below.

Finally, the explicit main-term computation in C2 (6)–(8), **before** estimating the completed main multiplier, gives
\[
 d_j(M)=
 \frac{\widehat{FF_j-P_{\rm arc}P_{{\rm arc},j}}(M)}{M e^{-M/X}}
 +T_M^{\rm err}\int_0^1 e(jwr)\,dr
 +O\left(\frac{\log(2L_k)}{J_n}+\frac{L_k^4}{X}\right),                \tag{4}
\]
where $\|T_M^{\rm err}\|_{\ell^2({\rm block})}\ll\kappa_{D'} n^{1/4} L_k^{3/2}$. This is the omitted Ramanujan tail including the factor at primes dividing $D'$. Only this scalar is common to the modes. The remaining error is charged with the absolute coefficient sum. In particular no general vector-norm estimate for a freely varying family is assumed.

## 3. Narrow physical windows

Denote by $\nu_{N,k}^{*}$ the signed measure in [direct §2](c3-direct.md), so the atomic mass is $\varphi(N)/(kN^2)$ times the pair weight with $(mn,N)=1$, and the comparison is $a_{N,k}\,dr=(\varphi(N)/N)\mathfrak S(kN)\,dr$. It differs from $\nu_{kN}/\kappa_N$ by a positive atomic measure of total mass $O(L_k^4/(kN))$, since any extra $m$ is a power of a prime divisor of $kN$. Put
\[
 \psi_{N,v}(r)=v W_N(vr)W_N(v(1-r)),\quad
 A_{N,k}(v)=\int_0^1\psi_{N,v}(r)\,d\nu_{N,k}^{*}(r)
\]
and define
\[
 R_B(v)=
 \begin{cases}
 v^3 &0<v<1/4,\\
 1+B/(1+B^2(v-1)^2)&1/4\le v\le2,\\
 v^{-1.04}&v>2.
 \end{cases}
\]
The estimate needed for smoothing is
\[
 \boxed{\displaystyle
 \left(\sum_N |A_{N,k}(v)|^2\right)^{1/2}
 \ll \frac{\sqrt{\kappa_D B}}{\kappa_{g_0}}
          P^{1/4} H^{1/4}\kappa_k L_k^{3/2} R_B(v).}                 \tag{5}
\]

Here are the details. For $1/4\le v\le2$, the $L^1(dr)$ norms of $\psi$ and its first and second derivatives in $r$ are respectively
\[
 \ll R_B(v),\quad B R_B(v),\quad B^2 R_B(v).
\]
The first two bounds also hold with one derivative in the window parameter $B_N$. To verify them, for derivative orders $m\le2$ the bounds on $W_N^{(m)}(x)$, also after one parameter derivative, are
\[
 \ll
 \begin{cases}
 B^m B/(1+B^2(x-1/2)^2)&1/4\le x\le 2,\\
 B^{m-1}x^{-m}\min(x^{1.04},x^{-2.04}) &x\le1/4\ \text{or}\ x\ge1 .
 \end{cases}
\]
In the second range use the shifted estimate when the ranges overlap. For the defining Fourier weight $e^{-e^{-B_N}\cosh(2t)}$, each spatial logarithmic derivative inserts a power of $t$ and a parameter derivative inserts $e^{-B_N}\cosh(2t)$. On the real or $0.77$ shifted line, the absolute integral after one integration by parts in $t$ costs $O_m(B^m)$ for an insertion $t^m$. Indeed derivatives of the exponential factors have bounded absolute integral against $(1+|t|/B)^m$ by the substitution $e^{2|t|-B_N}$, and differentiating the polynomial itself costs $O_m(B^m)$ upon integration. Without integration by parts the cost is $O_m(B^{m+1})$. The normalizer is $\asymp B$ with bounded derivative. This proves the stated estimates after squaring and applying the chain rule. For the product on the middle range use $x=vr$ and the inverse-square convolution envelope in $x,v-x$. The possible second derivative at $x<1/4$ costs $O(B x^{-0.96})$ before multiplication by the other factor of size $O(B)$, hence $O(B^2)$ in integral, covered by the added one in $R_B$. Both function and first derivative vanish at the endpoints.

Extend $\psi(t/w)$ by zero on $w<t\le1$ and periodically. Its coefficients
\[
 c_j(w)=w\int_0^1\psi_{N,v}(r)e(-jwr)\,dr
\]
satisfy, putting $R_v=R_B(v)$,
\[
 |c_j|\ll R_v\min(1,B^2/(1+|j|)^2),\qquad
 |\partial_w c_j|\ll R_v(1+|j|)\min(1,B/(1+|j|)).
\]
For the second estimate integrate the differentiated product once by parts and use $dB_N/dw=O(1/L)$ on $N=4Yw$. It also holds for $e(jw)c_j$. The Fourier series converges absolutely, yielding the desired test of $d_j$.

Take first the single group $|j|\le\lfloor B\rfloor$, with scale $T_1=\lfloor B\rfloor$. Then take dyadic groups $T_1/2<|j|\le T_1$ up to the first $T_1\ge B^2$. For each group split the progression into $P_T=\lceil 1+T_1 DH/Y\rceil$ comparable consecutive blocks of size $n\asymp H/P_T$. For large $Y$, $T_1\le J_n$ since $T_1\ll B^2$ and $H\ge L^5$. On each block $w$ varies by $O(1/T_1)$. The variation cost of either coefficient vector in §2 is at most
\[
 O\big(\sqrt{T_1} R_v\min(1,B/T_1)\big).
\]
The contribution of the first term of (4) in the whole progression norm is therefore
\[
 \ll \sqrt{\kappa_{kD}} H^{1/4}L_k^{3/2}
       P_T^{1/4}\sqrt{T_1}\min(1,B/T_1) R_v.
\]
The sum over groups costs $O(P^{1/4}\sqrt B)$ in the last scale factors since $P_T\ll P\max(1,T_1/B)$. These bounds use $e^{M/X}/M\ll1/X$.

The common main scalar in (4) is multiplied on the first group by $O(R_v)$. In fact $\int_0^1\sum_{|j|\le T_1} c_j e(jwr)\,dr$ is bounded by a constant times the $L^1$ norm of the periodic extension. An interval integral of the Dirichlet kernel is uniformly bounded by the bounded partial sums of $\sum_{j\ge1}\sin(2\pi jx)/j$ (split at $1/\|x\|$ and use the geometric sum thereafter). In later groups use $\int_0^1 e(jwr)dr=O(1/|j|)$, giving cost $O(R_v B/T_1)$. Thus their total scalar contribution is $\ll\kappa_{kD}P^{1/4}H^{1/4}L_k^{3/2}R_v$. The absolute errors in (4) cost at most $O(B^2 R_v)$ times the displayed scalar errors per group and per coordinate. After taking norms, $P_T^{1/4}\ll B^{1/2}$, $J_n\asymp n^{1/4}$ and $B^{O(1)}\log(2L_k)\ll L_k^{3/2}$ absorb these terms.

For $B^2\lesssim |j|\le J_H=\lfloor H^{1/4}/4\rfloor$ left over, use C2 (8) on the full progression and the sum of the coefficient bounds, $O(R_v)$. Beyond $J_H$ that sum is $O(B^2R_v/J_H)$, so the direct mass bound $O(\kappa_k)$ after normalization suffices. The extra nonunit mass times $\|\psi\|_\infty\ll B^2$ is negligible in the progression norm. Since $\kappa_{kD}\le\kappa_k\kappa_D$, $\kappa_N\ge\kappa_{g_0}$ and $\kappa_D\ll B$, these estimates prove (5) in the middle range.

For $v<1/4$, all three spatial norms are $O(v^{3.08})$ by the endpoint powers, hence the summed absolute coefficients are $O(R_B(v))$ and the tail beyond $J_H$ is $O(R_B(v)/J_H)$. C2 (8) suffices. For $v>2$ the same norms are respectively
\[
 \ll B^{-1}v^{-2.04},\qquad v^{-1.04},\qquad B v^{-0.04}.
\]
Use $x=vr$, take a tail bound on the coordinate $\ge v/2$, and use $\|W_N^{(m)}\|_1\ll B^m$ for the other. The smaller of the zeroth bound and the second bound divided by $j^2$ has sum $O(v^{-1.04})$ over $j$, splitting at $Bv$. A pointwise Fourier remainder via the second bound would lose summability in $k$. Instead convolve the periodic test with a normalized square of the Fejér kernel of order $\lfloor J_H/2\rfloor$. Its degree is at most $J_H$, coefficient multipliers have modulus at most one and its first absolute moment in circle distance is $O(1/J_H)$ by the bound $O(J_H/(1+J_H\|t\|)^4)$. The original positive and model measures pushed to $t=wr$ have combined mass on any arc $I$ at most
\[
 C\kappa_k\big(|I|+(kY)^{-1/2}L_k^3\big)
\]
by the interval sieve above. The integrated error of a translation by $s$ is bounded by the same expression with $\|s\|$ replacing $|I|$, times the first derivative norm, by integrating the derivative along each translated arc and changing order. Thus the smoothing error is $O(\kappa_k v^{-1.04}/J_H)$ per term. Apply C2 (8) to the remaining modes. The extra nonunit mass is harmless even multiplied by the supremum $O(v^{-1.04})$. This finishes (5).

## 4. Time integration and separation of multiples

Let
\[
 V_{N,h}(u)=\frac1{2\pi}\int
 \chi(\tau/h)e^{(\alpha_N+iu)\tau}(\mathscr D-\mathscr P)_N(\tau)d\tau .
\]
I claim $\sup_u|S_{N,h}-V_{N,h}|\ll h L^{-3+o(1)}$. The hard-cutoff error in the frequency $L^1$ norm at the original offset is $\ll L^{-50+4+\pi+o(1)}$ by [strip §2](c3-strip.md). For $|\tau|\le h$ the same proof as strip (6) applies. Indeed $X_j=Ne^{-\tau}/j$ lies between $N^{3/4}/2$ and $N^{5/4}$. Its $1/\log N$ power is bounded. Inducing each nonprincipal character costs $L^{O(1)}/\sqrt{X_j}$ in the normalized sum and the principal product error is $O(\sqrt{X_j}L^{O(1)}/N)$. The shifted conductor-one error is at most $N^{-3/4+1/16+o(1)}$. The principal terms still cancel and the omitted conductor bound $L^{-3+o(1)}$ is on the original lines. Integration on $[-h,h]$ proves the claim. In particular one may take a common $\eta_Y\ll L^{-2+o(1)}$ in (1).

The time discrepancy is precisely $\sum_{k\ge1}(A_{N,k}(ke^\tau)-A_{N,k}(2ke^\tau))$. By (5), after factoring out $\sqrt{\mathcal E}$, its progression norm at $\tau=-\log s$ costs at most
\[
 C\sum_{j=1,2}\sum_{k\ge1}\kappa_k (L_k/L)^{3/2} R_B(jk/s).
\]
For $s<1/2$ this is $O(s^{1.04})$. For $s\asymp U$ in a dyad between $1/2$ and $K$ the nonconcentrated terms together cost $O(U)$ by dyadic summation, using $\sum_{k\le x}\kappa_k^2\ll x$ by the squarefree divisor expansion. For $k\gg U$, the extra factor $(L_k/L)^{3/2}\ll (1+\log(k/U))^{3/2}$ is summable against the dyadic decay of exponent $0.04$. The remaining terms have $k\asymp U$ and are bounded by $CB\kappa_k d_k(s)$ with $d_k(s)=(1+(B/U)^2(s-jk)^2)^{-1}$. Here
\[
 \sum_{k\asymp U} d_k(s)\ll 1+U/B,\qquad
 \int_{s\asymp U} d_k(s)\,\frac{ds}s\ll1/B .
\]
Cauchy with weights $d_k$ and the second moment of $\kappa_k$ give a squared integral cost $O(BU+U^2)$ on that dyad. This is the saving over taking absolute values of all the separately transformed multiples in frequency.

The exponential multiplier $e^{\alpha_N\tau}$ is bounded. For negative times, the cutoff squared on this dyad is $\ll_{A,\chi}((1+\log(K/U))/(1+h))^A$ by its vanishing derivatives at $-1$, taking dyads starting from $K$ downwards. The geometric sum costs $O_{A,\chi}((BK+K^2)/(1+h)^A)$. The bounded contribution on $s<1$ including the unit-scale pulse costs $O(B)$ and fits the same bound with a larger constant. Plancherel thus gives
\[
 \sum_N\int_{\mathbb R}|V_{N,h}|^2\ll_{A,\chi}
                \mathcal E\,(BK+K^2)/(1+h)^A.
\]
This proves (1).

## 5. What small values force

The time cutoff produces an entire $V_{N,h}$ bounded on each closed horizontal strip for fixed $N,h$. Uniformly on compact substrips of $1<\sigma<1.04$,
\[
 V_{N,h}(u-i(\sigma-\alpha_N))=D_N(\sigma+iu)+O(e^{-\eta h})
\]
for some $\eta>0$, where $D_N$ is the direct transform of [strip §5](c3-strip.md). Indeed on the omitted parts $|\tau|\ge h/2$ use the uniform absolute integrals at exponents $\sigma\pm 2\eta$ within the same open strip. No power saving in $L$ is required on the right line. On the top boundary the error against the actual convolution is $o(B^{-3})$ by §4. Also $\log^+|V_{N,h}|\ll\log L$ there by the bounded kernel $L^1$ norm and the original-section bound.

Here is the precise use of [the strip review §§4–6](audit-c3-strip-hardy.md). If a fixed multiple $kN$ has too few pairs in (2), the direct coefficient
\[
 \int v^{1.01+iu}\int W_N(vr)W_N(v(1-r))\,d\nu_{N,k}^{*}(r)\,dv
\]
is bounded away from zero on $|u|\le(2-\delta)B_N$. The model is $-a_{N,k}((1-|u|/(2B_N))^2+o(1))$ by direct (7). The part of the positive measure outside $|r-1/2|\le C/B_N$ costs $O(a_{N,k}/C+a_{N,k}/B_N)$ by the interval sieve and inverse-square profile. Inside this interval, $O(B_N)$ bounds the radial integral per unit mass. Take $C$ sufficiently large and the required count constant sufficiently small in terms of $\delta$. The proper powers have negligible mass.

In more detail, for any sequence of such $N$ and unit-interval centers $u_N$ in the band, $V_{N,h}(u_N-i(z-\alpha_N))$ admits a subsequential limit on compact subsets of $1<\Re z<1.04$. The coefficients with the phases $l^{-iu_N}$ converge along a diagonal subsequence for each $l$. Changing the radial exponent from $1.01+iu_N$ to $z+iu_N$ costs $O_{\rm compact}(\kappa_l\log B/B)$ by direct (5) with an extra $|\log v|$. The limit is $(1-\xi 2^{-z})\sum b_l l^{-z}/(2\pi)$, $|\xi|=1$, $|b_l|\ll\kappa_l$ and $b_k\ne0$. The least nonzero coefficient shows the limit is nonzero as an analytic function. Factoring zeros in small disks by Rouché yields a uniform lower bound on each unit-interval integral of $\log|V|$ at depth $1.01-\alpha_N$. Each zero costs at most 2 in integrated negative logarithm by projection onto the line.

Apply the strip inequality with lower boundary at depth $1.02-\alpha_N$, where the absolute bound is uniform. The normalized top kernel has uniformly exponential tails and its original mass is $0.01/(1.02-\alpha_N)$. Thus its convolution with $\log(|S_{N,h}|+B^{-3})$, integrated over each interior unit interval of centers, is bounded below by a constant. Trim $O(\log B)$ at each end of a proposed interval to absorb the positive log tail $O(\log L)=O(B)$. Jensen with exponent 2 over each remaining unit interval of centers and the restricted kernel, followed by summation, forces a positive lower bound on the mean square there. This proves the stated sufficient test. The same tiling without trimming gives for $0\le\theta<2$ on misses
\[
 \liminf\frac{1}{B\log B}
 \int_{\mathbb R}\log^+\big((1+u^2)|S_{N,h}(u)|/B^\theta\big)\,du
 \ge 8-4\theta ,
\]
using the top $o(B^{-3})$ error on $[-3B,3B]$ and the exponential kernel tails as in strip §6. No real-axis smallness follows by unsmoothing this convolution.

## 6. Direct comparison and ranges

For (2) there is no need to sum over spectral multiples. Take $v=1$ in (5). The model contributes $a_{N,k}F_N(1)\gg a_{N,k}B$. Outside $|r-1/2|\le C/B$ the positive integral is $\ll a_{N,k}B\sum_{n\ge C-1}(1+n^2)^{-2}$ by partition into intervals of length $1/B$ and the upper sieve. Inside, the profile is $O(B^2)$. After removing proper powers, a failure of (2) for suitable absolute constants gives $|A_{N,k}(1)|\gg a_{N,k}B$. Since $R_B(1)\asymp B$, (5) and Chebyshev prove (2).

For the spectral test a vanishing exceptional fraction follows as soon as
\[
 \frac{\kappa_D}{\kappa_{g_0}^2}
 \frac{L^3 B\sqrt P}{\sqrt H}\,
 \frac{K+K^2/B}{(1+h)^A}=o(1)                                  \tag{6}
\]
for some fixed $A$, by choosing the tolerance tending to zero sufficiently slowly. For neighboring integers with $D$ bounded and $DH\ll Y/B$, (2) gives a vanishing fraction if $H/(L^6B^2)\to\infty$. The spectral estimate also works then with suitably slowly growing $h$ (for instance take $K$ the smaller of $B$ and $(H/(L^6B^2))^{1/4}$). For $H\ge L^{6+\epsilon}$ even arbitrary allowed steps admit $K=H^{1/4}/L^{3/2}$, since $h\gg_\epsilon B$, $P\ll B$, $\kappa_D\ll B$ and $A$ can be large and fixed. If $H\ge Y^\epsilon$ one can instead take $K=H^{1/4}$ and $A>4$. The frequency width is then $O_\epsilon(1/L)$. Statements about vanishing fractions use $H$ as denominator, so only progressions containing a comparable number of even terms give a relative statement among even terms.

The original macroscopic C2 test costs $O((\kappa_D/\kappa_{g_0})^2\sqrt H L^3)$ after normalizing by the local singular factor. At width $1/B$ the direct C2 mode-by-mode triangle bound would cost $O((\kappa_D/\kappa_{g_0})^2\sqrt H L^3 B^2)$, because the coefficient sum of the normalized central bump is $O(B)$. Estimate (5) reduces that cost to $\mathcal E$, and (1) separately controls a narrow convolution of the actual critical spectrum. For the original macroscopic representation question the extra spectral cost in (6) is unnecessary. Neither estimate supplies propagation from a single exceptional modulus or an upper bound at that prescribed modulus. The fixed-even conjecture remains open.
