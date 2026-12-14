# R97-L29 · Heavy unsigned clusters but no escaped Möbius energy

**Two different levels of statement.** Sections 1–3 are about the limiting point process in [L28](cluster.md), without any prime-distribution theorem. Section 4 is about *actual rows* in the same growing-order range, taking L28 and [L27](moving-kernel.md) as inputs. In particular, an infinite mean for a witness-biased multiplicity is not a numerical prediction for a fixed finite dyad.

## 1. Finite horizon identities

Use independent fair marks \(\sigma_i\) on Poisson points \(s_i\ge0\) of rate 1, set \(u_i=e^{s_i}\), and take an independent uniform w in \((0,1)\). For \(s_i<T\) let \(n_T\) be the number of marks, \(N_T\) the number of subsets F with \(\sum_{i\in F}\sigma_i u_i\in(w-1,w)\), and \(R_T\) their alternating count with sign \((-1)^{|F|}\). They stabilize almost surely to \(N,R\) by L28 §3. We prove
\[
 {\bf E}N=\infty,\qquad
 \boxed{\quad {\bf E}\frac{R^2}{N}={\bf E}R=\frac{2e^{\gamma_E}}{\pi}.\quad}    \tag{1}
\]
In particular the middle expression is the full signed-square mass and is not just a Fatou upper bound.

Write \(\tau_y f(x)=f(x-y)\), \(b=1_{(0,1)}\) and form
\[
   D_T=\prod_{s_i<T}(1-\tau_{u_i})b,\qquad
   U_T=\prod_{s_i<T}(1+\tau_{u_i})b.
\]
Given the locations, select the subset S of negative signs uniformly and put \(x=\sum_{i\in S}u_i+w\). Each flip of F replaces S by \(S\triangle F\). Thus \(N_T=U_T(x),\ R_T=(-1)^{|S|}D_T(x)\). Conditional expectations over marks and w are
\[
  {\bf E}_{\sigma,w}N_T=2^{-n_T}\|U_T\|_2^2,\qquad
  {\bf E}_{\sigma,w}(R_T^2/N_T)={\bf E}_{\sigma,w}R_T
                         =2^{-n_T}\|D_T\|_2^2.                       \tag{2}
\]
Indeed x has density \(2^{-n_T}U_T\), and for signed averaging of \((-1)^{|S|}\) the corresponding signed density is \(2^{-n_T}D_T\).

Let \(J_T(\xi)=\int_1^{e^T}\cos(\xi y)\,dy/y\). With \(F_T=U_T\) for + and \(D_T\) for −, Plancherel and the Poisson series give, for real \(z>0\),
\[
 {\bf E}\,z^{n_T}2^{-n_T}\|F_T\|_2^2
 =\frac2\pi\int_0^\infty \frac{1-\cos\xi}{\xi^2}
           \exp((z-1)T\ \pm zJ_T(\xi))\,d\xi .                       \tag{3}
\]
Indeed the multiplier per mark after squaring and halving is \(1\pm\cos(\xi e^s)\). All spectral expectations here are of nonnegative quantities. For \(0<a<b\), \(\int_a^b\cos y\,dy/y\ge-C\), by positivity up to 1 and integration by parts thereafter. In particular the minus-sign integral is \(O_z(e^{(z-1)T})\).

For \(\xi>0\) use \({\rm Ci}(\xi)=-\int_\xi^\infty\cos y\,dy/y\), so \(J_T={\rm Ci}(e^T\xi)-{\rm Ci}(\xi)\). We use \({\rm Ci}(\xi)=\gamma_E+\log\xi+O(\xi^2)\) at zero: the constant follows, for example, by inserting \(e^{-a y}\) and taking real parts of \(\int_0^\infty y^{s-1}e^{-(a-i)y}dy=\Gamma(s)(a-i)^{-s}\), subtracting \(1/s\) on \((0,1)\) and letting \(s\downarrow0,\ a\downarrow0\); the tail is uniform by integration by parts. Now (2)–(3) imply
\[
 \lim_{T\to\infty}{\bf E}(R_T^2/N_T)=
   \frac2\pi\int_0^\infty\frac{1-\cos\xi}{\xi^2}e^{{\rm Ci}(\xi)}d\xi
   =\frac{2e^{\gamma_E}}\pi,
\]
by dominated convergence and the antiderivative \(-e^{{\rm Ci}(\xi)}/\xi\). For the other sign,
\[
 {\bf E}N_T=\frac{e^{-\gamma_E}}\pi T+O(1).                           \tag{4}
\]
Indeed the range \(\xi<e^{-T}\) costs \(O(1)\) by \(J_T\le T\), the range \(\xi>1\) is bounded, and in between \(e^{J_T}=e^{-\gamma_E}\xi^{-1}(1+O(\xi^2+e^{-T}/\xi))\). This proves the infinity in (1) by monotone convergence. In particular \(N\) cannot be used as an integrable envelope for the signed square.

## 2. An energy estimate for changes at large scales

Fix an integer \(M\ge1\), \(T\ge M\). Let \(B_T(x)\) equal \(D_T(x)\) where two subsets covering x differ at some location \(s_i\ge M\), and zero elsewhere. Write \(\mathcal E_{M,T}\) for the event that some admissible flip uses such a mark. When x comes from S, a pair of this kind exists if and only if at least one covering subset differs from S on the high locations. Thus
\[
 {\bf E}\!\left[(R_T^2/N_T)1_{\mathcal E_{M,T}}\right]
     ={\bf E}\,2^{-n_T}\|B_T\|_2^2\ll e^{-.02 M}.                       \tag{5}
\]
We prove the estimate; the equality follows from (2).

At an arrival \(s\ge M,\ u=e^s\), use subscripts − and + just before and after it. At points where the old support and its new translate overlap there is a new high choice. Elsewhere the old classification carries forward. Hence, **before** taking any absolute values,
\[
 B_+=(1-\tau_u)B_-+H_s,\qquad
 H_s=\big((1-\tau_u)(D_--B_-)\big)\,
                  1_{\{U_-(x)U_-(x-u)>0\}}.
\]
In particular
\[
 \|H_s\|_2^2\le2\int |D_-(x)|^2
           (1_{\{U_-(x-u)>0\}}+1_{\{U_-(x+u)>0\}})\,dx.              \tag{6}
\]
Here \(D_--B_-\) is just a restriction of \(D_-\). Since \(B_M=0\), \(B_T\) is the sum of these sources each propagated by the later differences. For any deterministic square-integrable source f at s, propagation normalized by \(2^{-(n_T-n_{s+})/2}\) costs at most an absolute constant in expected squared norm: the spectral multiplier in expectation is \(\exp(-\int_s^T\cos(\xi e^v)dv)\le e^C\). This remains true with a factor equal to the number of later arrivals before \(m+1\), \(m=\lfloor s\rfloor\): marking one arrival adds a factor \(\int_s^{\min(T,m+1)}(1-\cos(\xi e^v))dv\le2\).

Group sources by \([m,m+1)\cap[M,T)\). In each bin use Cauchy on the sum of propagated sources, costing the number of arrivals there. Marking one source and integrating \(ds\) leaves independent processes before and after s; this elementary insertion formula follows from the Poisson series by selecting the distinguished point. The preceding future estimate and \(n_{s+}=n_s+1\) bound the expected squared norm of the normalized bin contribution by a constant times
\[
   \int_m^{\min(T,m+1)}
       {\bf E}(n_s+3)2^{-n_s}\|H_s\|_2^2\,ds,                          \tag{7}
\]
where the process in \(H_s\) is its prefix strictly before an inserted s.

When \(n_s>1.25(m+1)\), bound (6) trivially by \(4\|D_s\|_2^2\), tilt by \(z^{n_s}\) with \(z=1.25\), and use (3). The factor \(n_s\) at cost \(O(1+m)\) follows by marking one point and using \(z(1-\cos)\le 2z\). The charge in (7) is
\[
        \ll(1+m)\exp\{-(1.25\log1.25-.25)m\}.
\]
For \(n_s\le1.25(m+1)\) realize every prefix using a common process on \([0,m+1)\). Between consecutive old arrivals inside this bin the prefix is fixed. At each x, integration in s over such a subinterval of either indicator in (6) costs at most \(e^{-m}2^{n_s}\): a union of at most \(2^{n_s}\) intervals each of length 1 is swept with speed at least \(e^m\). This gives a factor \(e^{-m}2^{1.25(m+1)}\) times the sum of the prefix energies \(2^{-n_s}\|D_s\|_2^2\), besides \(O(1+m)\). That sum has bounded expectation. Indeed if K points arrive during the bin then it is at most \((K+1)2^K 2^{-n_m}\|D_m\|_2^2\), by the deterministic cost per difference; K has mean 1, is Poisson and is independent of the prefix at m. Use (3) at \(z=1\). Thus the second contribution is
\[
        \ll(1+m)\exp\{-(1-1.25\log 2)m\}.
\]
Taking square roots and summing by the triangle inequality in joint \(L^2\), then squaring, proves (5). The two exponents exceed .028 and .13 respectively. Merely bounding the unweighted chance of overlaps would not prove (5).

## 3. Passage to the infinite process

By Fatou, (5) bounds the corresponding limiting ratio on \(\mathcal E_{M,\infty}\). Off \(\mathcal E_{M,T}\), the ratio equals its horizon-M value and is bounded by \(2^{n_M}\), which has finite expectation at fixed M. Letting T tend to infinity and then M tend to infinity therefore gives convergence of expectations of \(R_T^2/N_T\). The signed variables themselves converge in \(L^1\) too: if the largest location in any admissible flip is in \([m,m+1)\), then \(N_T=N_{\min(T,m+1)}\). On this event Cauchy, (4) and (5) bound the absolute first moment of \(R_T\) by \(O((1+m)^{1/2} e^{-.01m})\). Sum over \(m\ge M\) and use the same finite-horizon argument. This proves (1).

## 4. Consequence for actual shifted primes

Take the genuine growing-order dyad of L28 with its \(A^\#,A\) and \(I_j\), and let \(C=e^{-\gamma_E}/\pi\). For **any** tests on pairs of integers satisfying \(|f(a,b)|\le a+b^2\) for \(a\ge1\), uniformly,
\[
  2^{-j}[I_j1_{A^\#>0} f(A^\#/2,A/2)]
     =\frac C2\,{\bf E}\frac{f(N,1_{j\ {\rm odd}}\epsilon R)}{N}+o(1).           \tag{8}
\]
Indeed L28 already handles the first weight. On odd j, the limiting mass of \(b^2\) on the right equals \(C{\bf E}(R^2/N)/2=1/\pi^2\), exactly the limit on the left by L27 at the centre. For fixed \(a\le K\), \(|b|\le a\) on both measures and hence bounded tests transfer. Subtracting from the total and then taking K large gives uniform summability of the \(b^2\)-weighted tails. On even j both b's vanish. In contrast, on **both** parities,
\[
           2^{-j}[I_j(A^\#)^2]\longrightarrow\infty,
\]
by testing \(a^2 1_{a\le K}\) in L28 and then using (4) and monotone convergence. Thus a signed-square estimate here loses essential information if majorized by the unsigned square. The divergence does not assert a specific rate. Neither (8) nor L27 is an extrapolation to \(j=1\).

Run `cluster-energy97.py` for finite exact checks of (2), the overlap recursion, the source representation and the constants. The probabilistic estimate is analytic and does not rely on simulated tails.
