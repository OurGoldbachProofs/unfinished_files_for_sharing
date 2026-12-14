# R97m · A sharp order threshold for the square of a linear divisor ramp on the genuine shifted-prime sample

**Scope.** This is a positive-measure estimate plus a conditional Gram identity, not an estimate of the signed Liouville correlation in the accompanying [second test](parity-square.md). No priority claim. In addition to the classical prime number theorem and Bombieri–Vinogradov, we invoke the elementary two-linear-form upper bound and the odd-modulus Möbius moment already recorded in this project. The order of the second-moment threshold itself does not require any dispersion theorem beyond BV.

## 1. The cutoff at 3/2

Fix \(h=+2\) or \(-2\) separately, \(X<n\le2X,\ L=\log X,\ \mathfrak S_2=2\prod_{p>2}(1-(p-1)^{-2})\) over primes, \(H=\mathfrak S_2X/L^2\), and use
\[
 [f]=H^{-1}\sum_n1_{\mathbb P}(n+h)f(n),\qquad
 \langle f\rangle=(L/X)\sum_n f(n).
\]
Write \(v_d=\log_X d,\ \omega(n)=\#\{p:p\mid n\}\) without multiplicities, and
\[
 D_n f=\sum_{d\mid n}\mu(d) f(v_d),\qquad
 f_a(t)=(1-t/a)_+,\qquad R_a(n)=D_n f_a .
\]
The **base X**, not n, is fixed throughout this note. In particular, the real support condition in the companion paper is exact. This is the **square of a sum**; it is not LD12's sum with a squared coefficient. Then

* At each fixed \(0<a<1\) and \(0\le \rho<3/2\),
\[
         [\rho^\omega R_a^2]+\langle\rho^\omega R_a^2\rangle
                             \ll_{a,\rho}1.                         \tag{1}
\]
The same holds for any fixed finite linear combination of these ramps in place of \(R_a\). The limiting contribution of repeated factors is zero; the order tails decay exponentially when measured without the multiplier, and still do after inserting any fixed subcritical multiplier.
* At **every** fixed \(0<a<1/4\),
\[
      [\rho^\omega R_a^2]\longrightarrow+\infty
                  \qquad(\rho\ge3/2).                              \tag{2}
\]
The ordinary average has this divergence on the full \(0<a<1\). We do not assert (2) on the translated prime sample at \(a\ge1/4\).
* More precisely, as \(\rho\uparrow3/2\), the liminf and limsup at each of the indicated a in (2) are each comparable to \((3-2\rho)^{-1}\); the order of limits is X first, then \(\rho\). This last comparison on the prime sample uses the fixed-shape upper transfer [LD12 (6)](../../round89/long-divisors/riesz.md).

## 2. The two frequencies must stay coupled

This adapts the free prime method of [LD14 §§2–4](../../round90/long-divisors/linear.md), but the sharper square price here does **not** follow from its estimate for a single absolute value. Increase the parameter if necessary and fix \(1<\rho<\eta<3/2\). The costs of \(\omega>30\log L\) or \(n/\mathrm{rad}(n)>X^{1/10}\) tend to zero in (1): use \(|R_a|\le2^\omega\), the first-moment estimate \(\sum_{n\le 2X}C^{\omega(n)}\ll_C X L^{C-1}\) for fixed \(C>1\), and respectively \(2^{-30\log L}\) with \(C=8\rho\), or Cauchy with \(C=(4\rho)^2\) and the power saving from a square divisor \(b^2\mid n,\ b>X^{1/20}\). For the first-moment estimate expand \(\prod_{p\mid n}(1+(C-1))\) and use Mertens.

For all remaining n with \(l=\omega(n)\), choose q the largest prime dividing n exactly once and write \(n=qM\). Such q exists since the product of the prime-power components of multiplicity at least two is at most \((n/\mathrm{rad}(n))^2\). Thus \(q\ge X^{1/(2l)}\). With M fixed, the two-root upper sieve for \(q,Mq+h\) used in [LD12 (3)](../../round89/long-divisors/riesz.md) costs \(\ll l^3X/(ML^2)\) actual pairs, uniformly here. In detail \(X/M\ge X^{1/(2l)}/2\); the elementary sieve through \((X/M)^{1/1024}\) pays \(\ll l^2/L^2\) times \(\prod_{p\mid M,p>2}(p-1)/(p-2)\le l+1\), with power-small rounding cost on the \(X/M\) scale. On the ordinary side just count primes q, at cost \(O(lX/(ML))\). Absorb \(l^3\rho^l\ll_{\rho,\eta}\eta^{l-1}\). It now suffices to take the square norm of an upper bound for \(|R_a(qM)|\), uniform over these q, on M with measure
\[
                 d\nu(M)=\eta^{\omega(M)}M^{-1},\quad P^+(M)\le2X
\]
including \(M=1\), with no other restrictions.

Let \(T_a(t)=(1-|t|/a)_+\). For \(y=(v_p:p\mid M)\), use \(\Delta_y f(t)=\sum_{S}(-1)^{|S|} f(t+\sum_{i\in S}y_i)\). Then
\[
 R_a(qM)=\Delta_y T_a(0)-\Delta_y T_a(1+\xi-v_M),\qquad
                            0<\xi\le(\log2)/L .
\]
The second difference uses \(v_M\) with **all** powers. The Fourier transform in radians of \(T_a\) is bounded by \(C_a(1+|t|)^{-2}\). For each of the two terms restrict the Fourier integral first to \(J\subset[T,2T]\) or its negative, \(1\le T\le L^6\). The integral has form
\[
 I_M(\xi)=\int_J \widehat T_a(t)e^{i\theta t(1+\xi-v_M)}
                    \prod_{p\mid M}(1-e^{itv_p})\,\frac{dt}{2\pi},
                   \quad\theta=0,1 .
\]
For \(\theta=0\) the exponential is 1. Squaring and summing over M, the inner kernel up to a phase is
\[
 B_\theta(t,s)=\prod_{p\le2X}
 \left(1+\eta(1-e^{itv_p})(1-e^{-isv_p})
           \sum_{j\ge1}p^{-j}e^{-i\theta(t-s)jv_p}\right).
\]
The product expansion is absolutely convergent at each X. Since
\(\log|1+z|\le\Re z+O(|z|^2)\) (also valid as an upper bound at a zero), higher powers and quadratic errors cost \(O_\eta(1)\) in an upper bound for its log. For both values of \(\theta\) the first-order real part is
\(\eta(1+\cos((t-s)v_p)-\cos(tv_p)-\cos(sv_p))/p\).

Put \(Q=\min(T,L),\ d=1+|t-s|\). Uniformly on these bands,
\[
 |B_\theta(t,s)|\ll_{\eta,\epsilon}
       E_T Q^\eta(1+Q/d)^\eta,\qquad
 E_T=\begin{cases}1&T\le L,\\L^\epsilon&T>L.\end{cases}               \tag{3}
\]
Indeed the cosine sum at \(|\tau|\le4L\) is \(\log L-\log(1+|\tau|)+O(1)\). Use the prime number theorem with the classical exponential-in-square-root remainder, partial summation in \(\log p\) (frequency \(|\tau|/L\le4\)), then the integral of \(\cos(\tau v)/v\) from \((\log2)/L\) to \(1+(\log2)/L\), split at \(1/(1+|\tau|)\). For \(4L<|\tau|\le4L^6\) the sum is \(O(1+\log\log L)\): primes with \(\log p\le(\log L)^4\) cost this much absolutely, and on the rest the same PNT argument absorbs every fixed power of L; the integral is bounded by parts. This proves (3). On the low band \(|t|,|s|\le1\) the kernel is bounded.

At fixed \(\xi\), (3) gives
\[
 \sum_M |I_M(\xi)|^2 d\nu(M)
       \ll E_T T^{-3} Q^\eta(T+Q^\eta),
\]
since \(\eta>1\); for the squared derivative multiply by \(O(T^2)\). By the fundamental theorem of calculus on \(|I_M|^2\), then Cauchy, putting the supremum over \(\xi\) **inside** this sum costs a further \(O(1+T/L)\). Hence the squared price is
\[
 \ll \begin{cases}T^{2\eta-3},&T\le L,\\
               L^{2\eta-3+\epsilon} L/T,&T>L.\end{cases}
\]
The square roots are dyadically summable for small enough \(\epsilon\). The low band is harmless by the same derivative argument. Frequencies past \(L^6\) cost pointwise \(O_a(2^{\omega(M)}L^{-6})\), with squared \(\nu\)-norm \(O_a(L^{4\eta-12})\) by the Euler product. Minkowski gives (1). The power of T here uses the phase of the **product** of the two frequencies, not absolute values of each prime factor.

For repeated factors first truncate to \(\omega\le K\) by (1) at a larger multiplier. On the remaining good n, if \(P^-(n)=p\le X^\epsilon\) for fixed sufficiently small \(\epsilon\), pair at p for \(|R_a|\ll_{a,K}v_p\); the chosen q is not p. The same free-q estimate and \(\sum_{p\le X^\epsilon}v_p^2/p\ll\epsilon^2\) by log dyads give limiting price \(O_{a,K}(\epsilon^2(1+|\log\epsilon|)^K)\). Indeed the other primes are at least p and their unrestricted harmonic cost with powers is \(O(1+\log(1/v_p))\) per prime, and the same bound with the log factor follows by splitting in log dyads below \(\epsilon\). Above that cutoff repeats are negligible by integer counting. This proves the assertion after (1) and permits taking fixed-order compact simplex limits in the ordinary average, or transferring upper estimates on fixed boxes to the entire moment in the actual average.

## 3. The slice isometry including all exceptional slices

On lists of j positive coordinates with sum s let \(d\mu_j^s\) have density \(1/(j!\prod y_i)\) in the first \(j-1\), including a mass \(1/s\) at \(y_1=s\) for \(j=1\). For real \(h_1\in L^2[0,s]\) put
\[
             T_y h_1=\sum_A(-1)^{|A|}\int_{y_A}^s h_1(v)\,dv,
                  \qquad y_A=\sum_{i\in A}y_i .
\]
Then, **for every** \(s>0\),
\[
 \sum_{j\ge1}\int |T_y h_1|^2 d\mu_j^s=\int_0^s|h_1|^2,\qquad
 T_y(J h_1)=(-1)^{j+1}T_y h_1,\quad Jh_1(v)=h_1(s-v).                \tag{4}
\]
For the first equality start with [R97k (3)](bulk.md). Slicing and Laplace uniqueness give the equality a.e. in s for differences of a fixed compactly supported Lipschitz f and integrand \(h_1=-f'\); only s in \([1,2]\) will be needed. Choose one such s simultaneously good for all rational polynomials f on \([0,2]\) continued linearly to zero on \([2,3]\), and hence by polarization for all real polynomials there. Rescaling to the unit simplex (the measure scales as \(1/s\)) gives the equality for every polynomial primitive on that simplex. Approximate any derivative in \(L^2\), obtaining uniform convergence of the anchored primitives by Cauchy. The images converge in the Hilbert direct sum and separately pointwise in each component, which identifies the limit there. Rescale back to arbitrary s. Reflection follows by replacing each subset by its complement; the constant term cancels for \(j>0\). In particular for \(h_1\) supported on \([0,s/2]\) the even and odd sums in (4) **each** equal half the total by polarization. At \(s=1\) the first component of \(h_1=a^{-1}1_{[0,a]}\) contributes exactly 1.

## 4. A conditional Gram at fixed real labels

Here are details because the ordinary isometry by itself does not imply (2). Let t be any product of i distinct primes, i fixed, of exponents \(\ge\epsilon>0\), with \(\beta=v_t\le b\); allow \(t=1\) for \(i=0\). Let \(F_t,G_t\) be real continuous piecewise linear functions on \([0,\infty)\), zero beyond A and B respectively, with uniformly bounded slopes and number of pieces. They may depend arbitrarily on t. If \(b+A+B<1/2\), then
\[
 \sum_t\left|
 [1_{t\mid n}D_{n/t}F_t D_{n/t}G_t]
       -\frac1{\phi(t)}\int_0^\infty F_t'(v)G_t'(v)\,dv
                 \right|=o(1).                                    \tag{5}
\]
Here \(D_{n/t}\) uses the same base X. The brackets are on the original genuine sample. Any subcollection of t is allowed.

Expand the two divisor sums. Each modulus \(t[d,e]_{\rm lcm}\le X^{b+A+B}\) costs \(O(\tau^3)\) multiplicity, with the bracket here denoting least common multiple. Only odd moduli matter. BV controls the total error: remove these divisor factors by Cauchy with the single-modulus bound \(O(X\tau(q)/q)\) and a fixed divisor moment. The main term uses the common prime count on \((X+h,2X+h]\), divided by H. It is \((1+o(1))L/\mathfrak S_2\), multiplying the model with density \(1/\phi(t[d,e]_{\rm lcm})\). One can replace this density by \(1/(\phi(t)\phi([d,e]_{\rm lcm}))\) at negligible cost. They agree unless \((de,t)>1\), the former being smaller otherwise. In the exceptional model sum group by the lcm m, and bound \(\sum_{m\ll X,\ p\mid m}\tau(m)^2/\phi(m)\ll L^C/p\) for \(p\mid t\) by Euler products. Use \(\sum_t1/\phi(t)=O_{i,\epsilon}(1)\). This reasoning does not remove repeat terms silently in the actual sum.

For the remaining model use
\[
 \frac1{\phi([d,e]_{\rm lcm})}
 =\frac1{\phi(d)\phi(e)}
       \sum_{r\mid(d,e)}\ \prod_{p\mid r}(p-2)
\]
on squarefree odd d,e. It suffices to evaluate the bilinear model for ramps \((a-v)_+\) by superposition, uniformly for their breakpoints. Put \(C_r=\prod_{p\mid r}(p-1)/(p-2)\) on odd squarefree r. The sum on one leg after dividing out \(\mu(r)/\phi(r)\) is
\[
 \sum_{(d,2r)=1}\frac{\mu(d)}{\phi(d)}(a-v_r-v_d)_+
   =\frac{C_r}{L}\big(\mathfrak S_2\,1_{v_r<a}+o(1)\big)
\]
uniformly away from the breakpoint, and \(O(C_r/L)\) everywhere. Indeed use [LD1 (3)](../../round86/long-divisors/ledger.md) for the odd sum without the exclusion of r: the sum with the positive log \(\log^+(Y/d)\) is uniformly bounded in \(Y>0\) and tends to \(\mathfrak S_2\). Excluding \(p\mid r\) convolves this with coefficients \(\prod_{p^j\Vert d'}(p-1)^{-j}\) on \(d'\mid r^\infty\). Their sum is \(C_r\), and the mean of \(\log d'\) after normalization is \(\sum_{p\mid r}\log p/(p-2)=O(1+\log L)\), by splitting at L. Thus any fixed positive gap suffices, by Markov's inequality.

The two legs with \(C_r^2\) leave the weight \(\prod_{p\mid r}(p-2)^{-1}\). On odd squarefree r its measure in \(v_r\), divided by L, converges on bounded intervals to \(dv/\mathfrak S_2\), uniformly on subintervals: convolve \(1/n\) with the absolutely summable correction having Euler factors \(1-1/2\) at 2 (at frequency zero), and \((1-1/p)(1+1/(p-2))\) at odd primes. Their product is \(1/\mathfrak S_2\); absolute convergence follows from the \(O(p^{-2})\) coefficients at p and \(p^2\) for odd p. This also discards the breakpoint strips uniformly. Multiplying by \(L/\mathfrak S_2\) yields (5).

## 5. The lower blowup and its matching order

Write \(\rho=1+\theta,\ \theta>0\), and define
\[
 N(y)=\int_{\mathbb R}\left|\sum_S(-1)^{|S|}1_{\{z\ge y_S\}}\right|^2 dz
 \quad (j=\#y>0),\qquad
 C(\theta)=\frac1\pi\int_0^\infty
        \frac{(1+\xi^2)^\theta-1}{\xi^2}\,d\xi .
\]
The step difference is supported on \([0,\sum y_i]\). Exactly as in [R97k (7)](bulk.md), by Plancherel and the exponential series,
\[
 \sum_{j\ge1}\frac{\theta^j}{j!}
 \int_{\sum y_i<d} N(y)\prod_i\frac{dy_i}{y_i}
                          = d C(\theta) \quad (d>0).                \tag{6}
\]
Indeed the same integral weighted instead by \(e^{-\sum y_i}\) over the full cone gives \(C(\theta)\): use Tonelli on squared moduli, with \(\int_0^\infty e^{-t}|1-e^{-i\xi t}|^2dt/t=\log(1+\xi^2)\). By homogeneity \(N\) has degree one and the log volume has radial element \(dr/r\) for \(r=\sum y_i\). Thus sharp restriction multiplies each coefficient by d. The equality is valid including infinity. In particular \(C(\theta)=\infty\) from \(\theta=1/2\) on, and \(C(\theta)\asymp(1-2\theta)^{-1}\) just below that point by integration on \([2,\infty)\).

First consider the true sample \(a<1/4\). Choose any fixed \(0<d<\min(a,1/2-2a)\). Expand \(\rho^\omega\) by marking a subset of distinct prime factors of n, weight \(\theta^j\) on subsets of size j. Keep only \(0\le j\le J\) marks, all exponents \(y_i\ge\epsilon\), of total below d. This is a lower bound by nonnegativity. With t the product of these marks we have \(R_a(n)=D_{n/t}(\Delta_y f_a)\) except when some marked prime divides \(n/t\), a negligible case by integer counting (all weights for fixed J are \(X^{o(1)}\)). Use (5) with both legs \(\Delta_y f_a\), and Mertens for the marks. At \(j\ge1\) the model integral of the squared derivative equals \(N(y)/a^2\) by \(z=a-v\), since \(\sum y_i<a\). The empty marks give \(1/a\). First remove the lower cutoff, then increase J. This proves
\[
 \liminf_X[\rho^\omega R_a^2]\ge \frac1a+\frac d{a^2}C(\theta).           \tag{7}
\]
It does not presume distribution at a growing number of marks.

On the ordinary sample, mark a subset directly in the shape integral of \({\cal W}_a(y)=|\Delta_y f_a(0)|^2\) on sum one. The contribution with no unmarked coordinates is bounded by \(\theta/a\) for \(0<\theta\le1\) by (4). With nonempty unmarked coordinates, fixing marked y of total \(r<1\) leaves their ordinary slice of sum \(1-r\), the factorials separating by the number of ways to mark. By (4) the remaining integral is exactly the squared derivative integral of \(\Delta_y f_a\) **over \([0,1-r]\)**. For \(j>0\) this is at most \(N(y)/a^2\); it equals that bound if \(r<\min(a,1-a)\). For \(j=0\) it is \(1/a\). Thus the ordinary moment lies between
\[
       \frac1a+\frac{\min(a,1-a)}{a^2}C(\theta)
       \quad\text{and}\quad
       \frac{1+\theta}{a}+\frac1{a^2} C(\theta) .                      \tag{8}
\]
Justify this interpretation at finite X by the fixed-order compact exhaustion of §2 and ordinary PNT first, then (1) below the critical point; for divergence it suffices to use Fatou on finite partial sums. For \(\theta>1\) use monotonicity for the lower conclusion, not the stated upper estimate.

Finally, on compact simplexes of any fixed order \(l\ge3\), the actual measure is bounded in limsup against any nonnegative continuous test by 3.243310 times the ordinary one, using exactly the fixed-box transfer of LD12 (6) (a true smallest-prime axis with exponent at most \(1/3\); prime powers were removed). Fixed orders 1 and 2 have bounded cost by (1), for example at \(\rho=1\). Therefore (1), taking X first then the order cutoff to infinity for each fixed \(\rho<3/2\), bounds the prime-sample moment by an \(O_a(1)\) term plus 3.243310 times (8). Together with (7) this proves the stated comparison.

The elementary sharpness comes from marking **many** factors of small total degree, not from giving a large coefficient to a single tiny factor. In (7) the room \(1/2-2a>0\) is real. In particular (7) cannot be invoked to infer a lower bound for the square at a longer radius by continuity in a.
