# R96-L1 · Either orientation of the rough modulus, charging only the lost ratio

## 1. Price and input status

Keep [LD32](../../round95/long-divisors/coarse.md) and [LD34](../../round95/long-divisors/clip-phase.md) notation:
\(h=2,-2\) separately, \(L=\log X,\ H=2\prod_{p>2}(1-(p-1)^{-2})\,X/L^2\),
\([f]=H^{-1}\sum_{X<n\le2X}f(n)1_{\mathbb P}(n+h)\),
\(F(n)=\sum_{d\mid n}\mu(d)(1-2\log_n d)_+^2,\ B=[1_{\mathbb P}]\).
Let \(V=75,80,100,\ a=1/V,\ Y=X^a,\ G=[1_{P^-(n)>Y}F]\) and \(V_j(I)=[F1_{\mu^2(n)=1,\Omega(n)=j,\log_X P^-(n)\in I}]\).
With \(\rho\) Dickman's function and \(J(u)=2\int_u^\infty(t-u)\rho(t)dt\) our replacement for LD33 (1) is
\[
 \limsup_X\left|G-(4-8a+4ae^{-\gamma}J(V/2))\right|\le E.            \tag{1}
\]
Here and below each row is an **alternative** on exactly the same integer sample; the differences cannot be added together.

|input|V|E upper|lower for \(\liminf(B+V_2((a,1])+V_3((a,1]))\)|double-mark lower, either|double-mark lower, minus + R93r-A|
|:--|--:|--:|--:|--:|--:|
|M|75|.010573261|3.80613906|2.50274006|2.50345738|
|I|75|.008147087|3.80856523|2.50516623|2.50588356|
|II|75|.003277004|3.81343532|2.51003631|2.51075364|
|M|80|.008364123|3.81263107|2.50923207|2.50994940|
|I|80|.006438444|3.81455675|2.51115775|2.51187507|
|II|80|.002536573|3.81845862|2.51505962|2.51577695|
|M|100|.003573344|3.82912319|2.52572419|2.52644151|
|I|100|.002872196|3.82982434|2.52642534|2.52714266|
|II|100|.001181467|3.83151507|2.52811607|2.52883339|

The last two columns concern
\(\liminf\{B+V_2((a,1])-J_2(\lambda_0)+V_3((a,1/7])\}\)
in [LD34 (1)](../../round95/long-divisors/clip-phase.md), with \(J_2(\lambda_0)\) already including its weight, not a further factor F. They use (1), drop its nonnegative baseline tail, pay once the LD34 respective high positive costs .076621007, .07900480, .08730346, then the [batch 30 double mark](../../community/batch30/double-mark.md) cost 1.303399003 less the optional .0007173255 **only** with R93r-A on minus. No witness-credit adjustment included. These are sufficient thresholds, not proof the actual composite contributions fall below threshold.

* **M** uses only [Maynard I v2 (1.3)–(1.5), Theorem 1.1](https://arxiv.org/pdf/2006.06572v2#page=3) as in [LD33 §1](../../round95/long-divisors/truncate.md) plus the earlier sieve inputs. Gains here arise from the **incremental error** in §3.
* **I** and **II** use the two distinct statements of [Li v2, Theorem 1.1 (I), (II), equations (7),(8)](https://arxiv.org/html/2611.29075v2#S1.SS2), as preprint inputs. These are not the v1 statements; [record](https://arxiv.org/abs/2611.29075v2) dates v2 to 2026-12-05. We checked the quantifiers and where the claims enter [§9](https://arxiv.org/html/2611.29075v2#S9), not the full upstream proofs. Specifically (I) uses §9.1 Lemma 9.1, Props. 8.1–8.2 and extensions of Maynard Props. 7.1–7.4; (II) uses §9.2 Props. 9.2–9.5 via Theorem 1.3 for the central bilinear part, Lemma 9.6 for small factors, Maynard's Harman decomposition and Lichtman Prop. 12.2 for the terminal ternary case. Several transfers in §9 refer to previous arguments, not self-contained reproofs. We keep both rows separate from M, and do not infer a claim of priority, formal verification, or twins from any of them.

## 2. Absolute inputs versus a bilinear input

Expand F on the rough sample; d is odd squarefree with \(P^-(d)>Y\). For \(d\le\sqrt X\) put
\[
 r=\tfrac12-\log_X d,\quad A=\prod_{\ell\mid d,\,\ell\le X^\lambda}\ell,
 \quad \alpha=\log_X A,\qquad
 z_*=\min(r+\delta,2r+\alpha).
\]
For the linear sieve of small primes in \(n/d\), e is an odd squarefree product of primes \(\le Y\) with upper exponent \(z<z_*\), subject to the minor modifications for II below. Our parameters are
\[
\begin{array}{c|ccc}
 &\delta&\lambda&c_1\\\hline
 M&.0227&.068 &.286\\
 I&.0254&.0643&.286\\
 II&.0333&.1314&.302
\end{array}
\]
Here \(c_1\) handles the short distribution tail, not a distribution exponent.

For M and I set \(T=\log_X(de)=.5+\theta\), and w the exponent of the small factor of de (Maynard's first variable, **Li's second**). Use BV if \(\theta<-\sigma/4\), where \(\sigma>0\) is a fixed sufficiently small margin in \(z\le z_*-\sigma\). Otherwise first take A to reach \(m=(2\theta+\sigma/2-\log_X e)_+\): one factor if sufficient, else greedily use \(<2m\le 2\theta+\sigma\) when \(m>0\), using \(\alpha+\log_X e\ge2\theta+\sigma\). Then take e-primes one by one to reach \(2\theta+\sigma/2\) if needed. Thus \(2T-w\le1-\sigma/2,\ w\le\lambda\) since \(2\delta+a<\lambda\). In M use \(7T+5w<4,\ 19T+w<10\); in I use \(7T+5w<4,\ 17T+w<9\). Factorization into d and e is unique. This yields a sum of absolute progression errors on a sufficiently fine fixed mesh as in LD33.

**II: do not take the absolute value on each modulus.** Here require
\[
 2T-w<1,\qquad 16T+91w<41/2,\qquad T<8/15.                           \tag{2}
\]
When \(r>.09\) just use BV to \(z=r\) in the limiting sense. For \(0\le r\le .09\), write
\[
 \delta_r=\begin{cases}.0328&.0314\le r<.0333,\\ .0333&\text{otherwise},\end{cases}
 \qquad \eta=\min(\delta_r,r+\alpha),
\]
and use any \(z<r+\eta\). At the upper endpoint of e take \(T=.5-r+z<.5333\) (strict margin). One of these factorizations works **for the whole e range**:
1. If d contains a prime \(\ell\) with \(\log_X\ell\in[2\delta_r,\lambda]\), take \(q_2=\ell,\ q_1=(d/\ell)e\). Then \(w\ge2\eta\), so (2) holds.
2. Otherwise let \(A'\mid A\) reach \(m=(\eta-r)_+\): take 1 if zero, one prime if sufficient, and otherwise cross m greedily with exponent below \(2m\). Put \(q_1=d/A',\,q_2=A'e\). At the test endpoint \(w=\log_X A'+z\),
\[
 2T-w=1-2r+z-\log_X A'<1,\quad
 w\le\begin{cases}
 .09+.0333&m=0,\\
 r+3\delta_r&m>0\ \text{and one prime},\\
 3\delta_r-r&m>0\ \text{and greedy}.
 \end{cases}
\]
The middle case is \(<.1314\): if \(r<.0314\) use \(.0314+3(.0333)\); otherwise \(m>0\) forces \(r<.0328\), so use \(4(.0328)\). On both orientations \(w\le.1314,\ 16(.5333)+91(.1314)<20.5\). All tests are increasing in the two individual modulus exponents. In the first orientation the upper \(Q_2\) does **not** include e. In the second orientation \(Q_1\) does not.

To justify the use of (2), first group d by the ordered exponent cells of **all** its prime factors, with mesh small relative to the distribution margin. There are at most \(V/2\) factors. Drop cells with two primes in the same interval or meeting a switching boundary, keeping \(d=1\) separately; the limiting upper cost tends to zero with the mesh by the independent integer upper sieve below and ordinary prime-product harmonic integration. Equivalently choose a single representative and placement per full interior cell, keeping the strict exponent margins by continuity. Within a retained cell, each factor belongs to a separate interval above Y; a chosen subproduct and its complement thus have independent box supports. The sign \(\mu(d)\) is fixed. Apply the linear sieve to the **sum** of the nonnegative sequences \(1_{d\mid n}1_{\mathbb P}(n+h)\) over that cell, before charging either direction. Its required error, at a common endpoint, has form
\[
 \sum_e \left|\sum_{d\ \mathrm{in\ cell}}
    \{\pi(\cdot;de,h)-\pi(\cdot)/\phi(de)\}\right|.
\]
Select an arbitrary sign for each e by duality. It belongs wholly to the variable containing e, since all its other factors exceed Y. Ordered interval indicators factor across the two variables; hence their coefficients have modulus \(\le1\). In particular there is no sign depending jointly on the two variables. This is exactly the bilinear assertion in II with fixed residue h. Apply it at the common endpoints \(X+h,2X+h\) with margins preserved; sum over finitely many cells. The F weight on d can be bounded above and below using the cell edges with vanishing loss, or approximated by step functions. Thus all required remainders have arbitrary logarithmic saving in the stated order of limits. This is not an application to arbitrary individual d errors.

## 3. Charging only deterioration from the normal allowance

Follow LD32 §§3–4 for the prime-product limits and [L4 §§2–3](../../round95/literature/least-tv.md) for the integer upper bound (here no prescribed prime mark). The unit for each d is \(1/(a\phi(d))\); the common baseline is \(e^{-\gamma}\). For each ratio \(v=z/a\) the two nonnegative upward and downward expenses have sum \(2g_0(v)\), where
\[
 g_0(v)=\begin{cases}
 6/5&v\le5/6,\\
 1/v&5/6<v\le1,\\
 \rho(v-1)/v&v>1.
 \end{cases}
\]
Indeed for the very short range use integer sieve radius \(X^{.249}\) on \(n/d\), roots 1 at 2, 2 at odd \(\ell\le Y\), 1 above Y except for factors of d (0). Length \(\gg\sqrt X\) permits this even for \(d\le\sqrt{2X}\). As in L4 (4) the relative upper multiplier is at most \(e^{-\gamma}/(.249-a)+o(1)<2.4\); enlarge to 2.4 and use zero lower. This also bounds all cell-edge and \(\log_n\) to \(\log_X\) errors, including dropping \(d>\sqrt X\). At higher ratios use the [linear sieve, Tao Supplement 5 Thm 2](https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/) as in LD32: multipliers \(e^{-\gamma}\mathcal F(v), e^{-\gamma}f(v)\), including the continuation to \(5/6<v\le1\) by sifting at ratio 2 to the reduced cutoff. Each of the two expenses is nonincreasing in v: the usual monotonicities follow from the delay equations since \(f(v-1)\le1\le\mathcal F(v)\) and \(\mathcal F(v-1)\ge1\ge f(v)\). The continuations join continuously.

Set \(U=V/2,\ D=\delta V,\ t=r/a,\ c_0=.286\). In \(\log_Y d=U-t\), signed measure \(d\rho\) gives the baseline in (1) by LD32 §3. Its absolute companion \(\delta_0+\omega_{\mathcal B}(u)du\) uses Buchstab's function. For \(u\ge6\) each sign density is at most \(c_0\). First assign the **formal** allowance for \(v=t+D\) to all d. It is an accounting reference only; it does not use this distribution level where unavailable. For \(u\ge6\), one sign takes the upward expense and the other the downward one; using \(4a t^2\) after the base unit, the total is at most \(8ac_0J(D)\), since \(g_0=-\rho'\) beyond 1. For \(0\le u<6\), including \(d=1\), use the actual available price directly. All rows there have \(v\ge t\) and \(t>U-6\); total unsigned mass \(\le7\), \(t^2g_0(t)=t\rho(t-1)\), so at most \(28/\lfloor U-7\rfloor!\) is required.

In II only add the following transition and far charges, over all d with \(u\ge6\):
\[
 8ac_0\left(\int_{.0314V}^D t^2(g_0(t+.0328V)-g_0(t+D))\,dt
    +\int_{.09V}^\infty t^2g_0(t)\,dt\right).
\]
The second pays the entire BV expense again as a safe overestimate. On the short part \(r+\alpha<\delta\), take \(s=\alpha/a\). The ratio loss from \(t+D\) to \(2t+s\) is
\(g_0(2t+s)-g_0(t+D)\) in the half-sum of expenses. In the transition band the actual loss is bounded by the sum of this positive part and the preceding transition loss. Crucially this decomposition is valid for each direction of discrepancy before the two signs are combined, by monotonicity. The residual \(d/A\) has exponent \(>.5-\delta\); both sign densities per unit of \(\log_X(d/A)\) are at most \(c_1/\lambda\). For M and I use \((.5-\delta)/\lambda>6\). For II this ratio exceeds 3.55. Beyond 3, \(\omega_{\mathcal B}\le.566\): on \([3,4]\) compare \(t\omega_{\mathcal B}(t)\) with \(1+\log2+.57(t-3)\) by LD32 and then use the delay average. Beyond 3.55, \(|\rho'|\le\rho(2.55)/3.55<.038\) since
\(\rho(2.55)\le1-\log2-3\log(2.55/2)+.55\), by \(1-\log(t-1)\ge3-t\) on \([2,2.55]\). This proves \(c_1=.302\) suffices.

Use \(a\,dt\) for the residual exponent at fixed A, and \(\delta_0+1_{s\ge1}ds\) as the absolute A majorant. The additional short charge is at most
\[
 \frac{8c_1a^2}{\lambda}
 \left\{\int_0^D t^2\big(g_0(2t)-g_0(t+D)\big)\,dt
 +\int_0^{D-1}t^2\left[\rho(1+2t)-\rho(t+D)-(D-1-t)g_0(t+D)\right]dt\right\}.       \tag{3}
\]
The first integral is the A=1 atom. The second integrates \(1\le s<D-t\) at fixed t. This is where the older all-short expense would charge the same reference allowance twice.

## 4. Reproduction

[two_sides.py](two_sides.py) checks the exponent margins and 163110 finite one-prefix witness endpoints, and rounds every cost up and every final threshold down in units \(10^{-12}\). For the Dickman grid \(N=10^4\) use \(t\rho(t)=\int_{t-1}^t\rho\). The upper recursion at i sums the N preceding entries and divides by i, rounding up. The lower recursion sums the preceding \(N-1\) entries and divides by \(i-1\), rounding down (move the right-endpoint term to the left). Thus every signed difference in (3) can be bounded by left and right rectangles with rigorously directed values, since \(\rho,g_0\) are nonincreasing and the bracket is nonnegative. At 14 the J tail is at most \(32/14!\), and for the far integral use \(\sum_{j\ge14}(j+1)/(j-1)!<18/13!\). No numerical integration of the actual primes is used to infer a distribution estimate.
