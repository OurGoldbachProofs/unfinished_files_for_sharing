# R58 · Exact leading term for the full hidden-count comparison

A local paper deduction using [R57 interlaced §§1–4](../../round57/correlation/interlaced.md), hence the **printed** second estimate of [Hughes v1, Theorems 12 and 36](https://arxiv.org/html/2612.15815v1#S10), and classical prime estimates. The probabilistic part is given below. This is not an assertion about upstream verification or priority.

## 1. Result and comparison measure

Keep the interval and progression parameters of R57, with \(0<\alpha<\theta<1/2\) fixed. Take the **entire** window \(S=(U,Z]\cap\mathbb P\), with \(U=\exp(L^\alpha), Z=\exp(L^\theta), L=\log X,\ell=\log L\). Let
\[
 V=\log Z,\quad \epsilon=\log U/V,\quad s=\log(1/\epsilon)=(\theta-\alpha)\ell,\quad
 \sigma=\sum_{l\in S}1/l.
\]
The comparison coordinates are independent: \(B_*\) from [R56 §1](../../round56/lead/exterior.md), \(T(N)\) the full \(>Z\) part of a uniform ordinary integer in \(\mathcal J=(X-h,X+H-h]\), and \(\Pi_\sigma\) of Poisson law with mean \(\sigma\). With \(B,T,K_S\) the small record, large record and hidden count with multiplicity, respectively, we obtain
\[
 \mathrm{TV}\big((B(p-h),T(p-h),K_S(p-h)),(B_*,T(N),\Pi_\sigma)\big)
 =\frac{2e^{-\gamma}}{\sqrt{2\pi\sigma}}
    +O\left(\frac{\log^2(2+\sigma)}{1+\sigma}\right).                 \tag{1}
\]
Here \(\gamma\) is Euler's constant and TV is the supremum over events. The result is uniform in the stated interval and progression ranges. One can drop B from **both sides** with the same main term and error. The constant is for this specified comparison law, not for an optimization over possible independent comparison laws.

We first give an absolute-error reduction for the joint law. Let \(\mathcal P_s\) be a Poisson point process of intensity \(dy/y\) on \((\epsilon,1]\). Equivalently its point count \(J_s\) is Poisson of mean s and conditional on it the points are iid with density \(1/(sy)\) there. Let \(D_s\) be their sum. Write
\[
 \Pr(D_s\in dx,J_s=k)=h_{s,k}(x)\,dx\quad(k\ge1),\qquad
 h_{s,0}=0,\quad h_s=\sum_{k\ge1}h_{s,k}.
\]
There is also an atom \(e^{-s}\) at \((0,0)\). Use the particular versions of the densities below, zero for \(x\le0\). Write \(D_R^*=\prod_{l\le R}(1-1/l)^{-1}\) over primes and put
\[
 x_t=\frac{\log(X/t)}V,\quad
 w_t=\frac{D_Z^*}{Vt}\,1_{\{\sqrt X\le t\le3X,\ P^-(t)>Z\}},\qquad
 \pi_b=\Pr(B_*=b).
\]
Throughout, \(\|\cdot\|_1\) on signed measures denotes absolute mass (twice TV for differences of probability measures). For a fixed \(A_0\) depending on the fixed parameters, put \(\eta_X=e^{-s}(1+\ell)^{A_0}\). We prove
\[
 \begin{aligned}
 \sum_{b,t,k}\left|\Pr(B(p-h)=b,T(p-h)=t,K_S(p-h)=k)
                         -\pi_b w_t h_{s,k}(x_t)\right| &\ll\eta_X,\\
 \sum_t\left|\Pr(T(N)=t)-w_t h_s(x_t)\right|&\ll\eta_X .              \tag{2}
 \end{aligned}
\]
This is a comparison on the original discrete t's. It does not identify a discrete law with a continuous law in TV.

## 2. A continuous kernel with bounded variation

Use the bands of R57 including the two possible boundary pieces. In the coordinate \(y=\log l/V\) their intersections with \((\epsilon,1]\) are consecutive intervals \(I_i=(a_i,b_i]\), where \(b_i/a_i\le2\). Empty intervals are omitted. Let \(g_i(y)=1_{I_i}(y)/y\), zero outside. For a fresh process on \((\epsilon,b_i]\) let \(J^{(i)},D^{(i)}\) denote count and sum, and \(R_i\) the count in \(I_i\). The density versions are
\[
 h_{s,k}(x)=\sum_i b_i\,
       \mathbb E\left[\frac{1_{\{1+J^{(i)}=k\}}}{1+R_i}
                          g_i(x-D^{(i)})\right]\quad(k\ge1).          \tag{3}
\]
Indeed mark one of the points in the highest occupied band, with weight the reciprocal of the number of points there. Expanding the iid Poisson series, the marked point contributes \(dy/y\), leaving an independent process on the rest of the range including that same band; absence of points above \(b_i\) contributes \(e^{-\int_{b_i}^1dy/y}=b_i\). This also proves the formula directly without invoking a point-process identity.

For any division into bands of ratio at most two with \(O(1+s)\) intervals (as here),
\[
 \sum_{k\ge1}\big(\|h_{s,k}\|_\infty+\mathrm{Var}(h_{s,k})\big)
                 \ll1+s.                                               \tag{4}
\]
Here Var denotes variation on the real line, not variance. In fact \(\|g_i\|_\infty+\mathrm{Var}(g_i)\le 3/a_i\); sum over k inside the expectation. Also \(\mathbb E\exp D_s=\exp(\int_\epsilon^1 (e^y-1)\,dy/y)=O(1)\).

The arithmetic sampling measure for these kernels satisfies
\[
 \sum_{t:\ x_t\in I} w_t=|I|+O_A(L^{-A})                             \tag{5}
\]
for every interval I in \([-\log(3)/V,L/(2V)]\), including any endpoint conventions, for every fixed A. Indeed uniformly for \(\sqrt X\le Y\le3X\), the count of Z-rough integers up to Y is \(Y/D_Z^*+O_B(YL^{-B})\) for arbitrary fixed B by the two adjacent Bonferroni orders at \(C_B\ell+O(1)\). The reciprocal sum is \(O(\ell)\), the moduli are at most \(Z^{C_B\ell+3}=X^{o(1)}\), and \(C_B\) can be taken large enough for the factorial tail. Partial summation with \(1/t\) then gives (5). In particular (4)–(5) allow integrating the kernels or absolute differences of them with arbitrary log-power accuracy; the upper missing x-tail of \(D_s\) costs \(O(e^{-L/(2V)})\). The weight in (5) is not itself a probability measure on t.

## 3. Passing from the marked prime to (2)

In [R57 interlaced](../../round57/correlation/interlaced.md) use (3)–(5) and §4, retaining the true intersections with \((U,Z]\) including any last tiny partial interval. The marked-prime kernel there is now \(V^{-1}g_i\) evaluated at the corresponding argument divided by V. The factor \(\log b\) has been removed there at cost \(O(\eta_X)\); remove \(\log(z/X)=O_h(1)\) in exactly the same way by the second line of (5) there. Replace \(\pi'\) by \(\pi\) and keep only \(\sqrt X\le t\le3X\). All these errors are \(O(\eta_X)\) on taking, for example, \(A_0=4K+10\) with K the fixed Hughes slot count.

Write \(Z_i=\exp(V b_i)\). The v and r harmonic weights in that integral have product mass exactly \(D_{Z_i}^*/D_U^*\). After normalization they are the law of independent geometric counts
\[
       \Pr(M_l=j)=(1-1/l)l^{-j},\qquad U<l\le Z_i.
\]
Write \((J_i^d,D_i^d,R_i^d)\) for the total count, sum of all \(\log l/V\) with their multiplicities, and top-band count. Since \(1/(b\pi_b^0)=D_U^*\), the discrete comparison in (2) at this stage has \(h_{s,k}\) replaced by
\[
 \sum_i \frac{D_{Z_i}^*}{D_Z^*}
      \mathbb E\left[\frac{1_{\{1+J_i^d=k\}}}{1+R_i^d}
                           g_i(x_t-D_i^d)\right].                    \tag{6}
\]
For the ordinary integer law of T one simply sums the same kernels over k. The ratio in (6) is \(b_i(1+O_A(L^{-A}))\) for every fixed A by the prime number theorem with arbitrary log power and \(\log U=L^\alpha\). These estimates include \(s-\sigma=O_A(L^{-A})\). They follow by partial summation on prime reciprocal sums; the prime-square remainder above U is \(O(1/U)\).

For detail on the passage to (3), couple the geometric counts to independent Poisson counts of means \(1/l\); the probability of any discrepancy is \(O(1/U)\). For each of the two subintervals \((\epsilon,a_i]\), \((a_i,b_i]\), the resulting Poisson process on the discrete logarithms has intensity whose cumulative masses differ from those of \(dy/y\) by at most \(O_A(L^{-A})\), uniformly over endpoints. Use the **same** unit-rate Poisson process on the cumulative-mass coordinate up to the smaller total mass in each subinterval, then independent excess. The exceptional probability is \(O_A(L^{-A})\). Otherwise both counts agree, and paired positions differ by at most \(O_A(L^{-A})\) since the inverse for the continuous measure has derivative at most one (use both one-sided cumulative values at a discrete atom). Counts above \(\ell^2\) have negligible probability to all log powers by the Poisson tail bound. Thus after increasing A one can arrange simultaneously equal J and R and \(|D_i^d-D^{(i)}|\le L^{-A}\) off a set of probability \(O_A(L^{-A})\).

This replacement is valid **before** making any regularity assumption on the test on t. For every two fixed shifts z and \(z'\), (5) of this file and bounded variation give
\[
 \sum_t w_t |g_i(x_t-z)-g_i(x_t-z')|
           \ll (|z-z'|+O_A(L^{-A}))/a_i ,
\]
by the integral translation inequality for BV functions. The same sum with either kernel alone is \(O(1+L^{-A}/a_i)\). Here \(a_i\ge\epsilon\) and \(b_i\le2a_i\); the exceptions and the displacements therefore cost arbitrarily little in any fixed log-power scale after summing k and i. This proves (2).

Use (2), then (4)–(5) on
\(\sum_k|h_{s,k}(x)-\Pr(\Pi_s=k)h_s(x)|\), which has total variation and supremum \(O(1+s)\). The Poisson parameters s and \(\sigma\) can be interchanged at cost \(|s-\sigma|\). The omitted \(J_s=0\) atom costs at most \(e^{-s}\) in the disparity. Consequently the left side of (1) equals
\[
 \mathrm{TV}\big(\mathcal L(D_s,J_s),\mathcal L(D_s)\otimes
                      \mathcal L(\Pi_s)\big)+O(\eta_X).              \tag{7}
\]
The same reduction holds after summing b out of (2).

## 4. First variation of the Poisson count

For \(t>0\) write \(\nu_t=\mathcal L(D_t)\), with lower cutoff \(e^{-t}\). In the following calculation s tends to infinity. Set \(T_0=3\log s,\ \lambda=s-T_0\). Removing the **size only** of all points below \(e^{-T_0}\) changes the joint law of the sum and count in absolute mass by
\(O((1+T_0)e^{-T_0})\). Indeed, condition on the lower process; the mean omitted size is \(\le e^{-T_0}\). Translation of the remaining count-indexed density costs at most that size times the summed variations (4) at \(T_0\); the atom costs at most \(2e^{-T_0}\). The same bound applies to the product comparison. The omitted points still supply an independent count of law \(p_\lambda=\mathcal L(\Pi_\lambda)\).

For a mass function p on the integers write \(\Delta p(j)=p(j-1)-p(j)\). For \(k\ge0\),
\[
 \|p_\lambda(\cdot-k)-p_\lambda-k\Delta p_\lambda\|_1
 \le {k\choose2}\|\Delta^2p_\lambda\|_1
 \le 2{k\choose2}/\lambda,
\]
by telescoping twice and
\(\Delta^2p_\lambda(j)=p_\lambda(j)((j-\lambda)^2-j)/\lambda^2\) for \(j\ge0\). Since \(J_{T_0}\) is Poisson of mean \(T_0\), the resulting difference of the joint and product laws equals, up to an error \(O((1+T_0)e^{-T_0}+T_0^2/\lambda)\) in absolute mass,
\[
 \eta_{T_0}\otimes\Delta p_\lambda,\qquad
 \eta_t(dx)=\mathbb E[(J_t-t)1_{\{D_t\in dx\}}].
\]
For the product law we used an independent copy of \(J_{T_0}\) for the shift. Unimodality and Stirling give
\[
 \|\Delta p_\lambda\|_1=2\max_j p_\lambda(j)
                   =\frac{2}{\sqrt{2\pi\lambda}}(1+O(1/\lambda)).   \tag{8}
\]

## 5. Computing the signed mass

Let \(D_\infty\) be the sum for intensity \(dy/y\) on \((0,1]\). This exists almost surely by finite expectation. The largest point is uniform on \((0,1)\), and the process below it, divided by that point, is an independent copy of the full process. This follows also by writing the negative logarithms as the times of a unit-rate Poisson process. Thus \(D_\infty\) has the law of \(U_1(1+D_\infty')\) with independent uniform \(U_1\) and independent copy \(D_\infty'\). Its density
\[
 f(x)=\mathbb E\left[\frac{1_{\{0<x<1+D_\infty'\}}}{1+D_\infty'}\right]
\]
is bounded, nonincreasing on the positive axis, zero on the negative axis and constant on \((0,1)\). That constant is \(e^{-\gamma}\): indeed
\[
 \lim_{u\to\infty}u\,\mathbb E e^{-uD_\infty}
   =\lim_{u\to\infty}u\exp\!\left(\int_0^u\frac{e^{-v}-1}v\,dv\right)
   =e^{-\gamma}.
\]
The last equality follows by integrating by parts and \(\int_0^\infty e^{-v}\log v\,dv=-\gamma\).

Write \(\tau_y\) for translation by y. Marking a point in the Poisson series gives
\[
 \eta_t=\int_{e^{-t}}^1 (\tau_y\nu_t-\nu_t)\frac{dy}y .
\]
The same translation estimate as in §4, now for the whole lower tail, gives
\(\|\nu_t-f\,dx\|_1\ll(1+t)e^{-t}\). Since
\(\|\tau_y f-f\|_1\le2y\) by monotonicity on the positive axis, we obtain
\[
 \|\eta_t-g\,dx\|_1\ll(1+t)^2e^{-t},\qquad
             g(x)=\int_0^1\big(f(x-y)-f(x)\big)\frac{dy}y .
\]
The integral is absolutely integrable over both variables. For \(0<x<1\) it equals \(e^{-\gamma}\log x\); for \(x>1\) it is nonnegative. Its integral is zero by translation, hence
\[
                        \|g\|_1=2e^{-\gamma}.                       \tag{9}
\]
Combining (7)–(9), dividing the absolute mass of the signed difference by two, and replacing \(\lambda=s-3\log s\) by \(\sigma\) proves (1).

**An attaining event to first order.** Take either \(x_t>1,\ k>\lfloor s\rfloor\), or \(x_t\le1,\ k\le\lfloor s\rfloor\), where k is the observed count. This uses only t and k. In (7) restricting the integrand to this event is valid by (4)–(5), adding just the boundary at 1. The first-order signed law in §§4–5 assigns it
\(2e^{-\gamma}p_\lambda(\lfloor s\rfloor)\) by telescoping \(\Delta p_\lambda\). As \(|s-\lambda|=3\log s\), this is \((2e^{-\gamma}+o(1))/\sqrt{2\pi s}\). Thus a single threshold on the size of the visible large part, compared with the sign of the deviation of the hidden count, detects the whole first-order effect. This is not a test that detects a twin-prime pair.
