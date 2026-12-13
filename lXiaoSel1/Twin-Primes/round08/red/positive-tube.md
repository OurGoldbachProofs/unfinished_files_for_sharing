# R8b | Positive smoothing and sparse **two-sided** support: narrow packets and a fourth-moment identity

**Paper derivation for audit.** This is a separate refinement of [the reweighted tube](signed-single-tube.md), not a bound for its original unmodified complement. A nonnegative kernel gives a one-sided test in §1. Putting compatible fixed-power rough cutoffs on both sides then yields an asymptotically exact fixed-shift identity in **every prescribed packet**, without a prime-correlation conjecture (§2). The mixed fourth moment has a simple asymptotic (§3). It gives necessary conditions for the no-twin scenario, not an upper bound proving twins. The numerical budget in §4 uses [the R6 lower calculation](../../round06/red/cap-and-biparity.md); the kernel and moment arguments do not require its analytic inputs.

Use \(I=(X,2X]\) with X integral, \(L=\log X\), \(S=2\prod_{p>2}(1-(p-1)^{-2})\), \(H=SX/L^2,\ M_0=X/L,\ R_a(m)=1_{P^-(m)>X^a}\). Set \(a=.175,\ E=E_2(a)\cup E_3(a)\) as in R6 and
\[
 f(m)=1_E(m)R_{.25}(m+2),\qquad b(m)=R_a(m)1_{\mathbb P}(m+2),\qquad
 r=H^{-1}\sum_{m\in I}f(m)b(m)=N(E)/H.
\]
Neither f nor b tests both prime conditions. In particular f retains composite outputs, and b does not test the two- and three-factor signature of E. They **do** both involve a rough restriction at the fixed shift, so the bounds below are not assertions of independence. Write \(F=H^{-1}\sum f^2,\ G=H^{-1}\sum b^2=T_a/H\).

## 1. A positive additive test at the shorter single-sieve scale

Write \(\psi(x)=(\sin(\pi x)/(\pi x))^2\), continuously at zero. Put \(T=L/40,\ e(x)=e^{2\pi ix}\), \(A(\alpha)=\sum_{m\in I}f(m)e(\alpha m)\), \(B(\alpha)=\sum_{n\in I}(L1_{\mathbb P}(n+2)-1)e(\alpha n)\). Then
\[
 r\ \le\ F/40+
 \frac{T}{L H}\operatorname{Re}\int_{-1/T}^{1/T}
            (1-T|\alpha|) A(\alpha)\overline{B(\alpha)}\,d\alpha .    \tag{1}
\]
Indeed the inverse triangular kernel is \(\psi((m-n)/T)\), nonnegative with unit diagonal. In the uncentered sum all off-diagonal contributions are nonnegative. For the subtracted constant, \(\sum_{n\in\mathbb Z}\psi((m-n)/T)=T\) for \(T>1\), by periodizing the triangular kernel (its translates give an absolutely convergent Fourier series); restriction to I can only lower it. This argument uses L times the prime indicator, not \(\log(n+2)\), so there is no prime-power or variable-log error.

For later use the following crude true rough budget suffices:
\[
 F\le \frac{10}3 C+\int_{.4}^{.5}\left(\frac2{1-u}-\frac{10}3\right)
                \frac{du}{u(1-u)}+o(1)<7.309+o(1),                  \tag{2}
\]
where \(C<2.154884\) is the R6 mass of E in \(M_0\) units. Use the [R4 joint upper argument](../../round04/lead/handoff.md) with \(u=\log_X P^-(m)\) in each fixed band; its Rosser majorant also covers **every** rough output here, since \(p_1^3<D<X^{.6}\) and the separate small primes are below \(X^{.25}\). Only the ordinary semiprime mass occurs for \(u>.4\). At the upper endpoint one may stop a fixed distance short of .5 and use the ordinary product BV upper sieve, or the elementary two-form upper sieve for \(h,qh+2\) at fixed q in the remaining band, giving \(O(\text{width})H+o(H)\). For the latter count h in the full interval \(X/q<h\le 2X/q\) and sum \(O(X/(qL^2))\) over q from \(X^{.5-\epsilon}\) to \(\sqrt{2X}\). Then shrink the endpoint gap. The integral equals \(2/3-(4/3)\log(3/2)\); the stated strict bound follows, e.g. from six positive terms of the atanh series for the logarithm.

Thus a normalized upper bound 2.519 on the integral term in (1) would suffice, since \(2.519+7.309/40<2.70230\). It is **open**; the modified first operand is correlated with the prime output. Shrinking the Fourier width is not itself the desired bound.

## 2. A different, asymptotically exact identity at the double-sieve scale

We may now take **any** two real bounded arrays f and b supported on
\[
              \mathcal S=\{m\in I:R_a(m)R_a(m+2)=1\}. 
\]
Use the definitions \(r=H^{-1}\sum fb,\ F=H^{-1}\sum f^2,\ G=H^{-1}\sum b^2\) for these arrays. In addition to the opening example this permits
\(f=R_{.265}(m)(\lambda(m)-.14)R_{.25}(m+2),\ b=R_{.265}(m)1_{\mathbb P}(m+2)\), yielding exactly \((D_{.265}-.14T_{.265})/H\).

Two sparsity facts are needed. For any interval of length \(1\le Y\le X\),
\[
 \#(\mathcal S\cap J)\ll Y/\log^2(2Y).
\]
For \(0<|h|\le X\),
\[
 \#\{m,m-h\in\mathcal S\}
 \ \ll\ \frac X{L^4}\mathcal D(h),\quad
 \mathcal D(h)=
 \begin{cases}
 0,& h=\pm2,\\
 \displaystyle\prod_{\ell\mid h(h-2)(h+2),\ \ell\ {\rm prime}}(1+C_0/\ell),
           & h\ne\pm2 ,
 \end{cases}
 \quad \sum_{0<|h|\le Y}\mathcal D(h)\ll Y .                      \tag{3}
\]
The first bound is the elementary two-root sieve on \(m,m+2\) to \(Y^{.01}\). In the second estimate \(h=\pm2\) cannot occur by the three consecutive odd terms modulo 3; otherwise sieve \(m,m+2,m-h,m-h+2\) to \(X^{.01}\), deleting 2,3 and the prime divisors of the indicated discriminant. There are four distinct roots per remaining prime. The [four-root elementary upper estimate](../../round07/red/multiple-erasures.md) §4 gives the bound with a fixed \(C_0\): the Selberg square rounding loss \(O(X^{.06})\) is negligible. To average \(\mathcal D\), apply Hölder to the three factors associated to \(h,h-2,h+2\) respectively. For one such factor cubed the squarefree divisor expansion has coefficients \(\ll_\epsilon e^{-1+\epsilon}\) at divisors e. Each \(1\le e\le Y+2\) divides \(O(Y/e+1)\) of the nonzero shifted integers, giving \(O(Y)\) after summation. This proves (3).

For \(1\le s\le2,\ y_m=s+m/X\), let
\[
 A_s(\tau)=H^{-1/2}\sum_{m\in I}f(m)y_m^{i\tau},\quad
 B_s(\tau)=H^{-1/2}\sum_{n\in I}b(n)y_n^{i\tau}.
\]
For any positive \(1\le T=o(L^2)\), any real \(\kappa\), and each s individually,
\[
 \boxed{\displaystyle
 \frac{T}{2\pi X}
 \int_{|\tau-X\kappa|\le 2\pi X/T}
 \left(1-\frac{T|\tau-X\kappa|}{2\pi X}\right)
       A_s(\tau)\overline{B_s(\tau)}\,d\tau
 =r+O(T/L^2).}                                                   \tag{4}
\]
The estimate is uniform even if the center is chosen separately at each s. Indeed the kernel after expansion is exactly
\[
 e^{iX\kappa\log(y_m/y_n)}\psi\left(\frac XT\log(y_m/y_n)\right).
\]
Its modulus at \(h=m-n\ne0\) is \(O(\min(1,T^2/h^2))\), since \(|\log(y_m/y_n)|\ge |h|/(4X)\). By (3) and dyadic summation the total off-diagonal after normalization is \(O(T/L^2)\). The diagonal has unit weight. This proves (4). Thus \(T=L^2/\omega(X)\) with \(\omega\to\infty\) arbitrarily slowly gives a packet of width \(O(X\omega/L^2)\). The proof has not interchanged this center with the prime gap. It has paid **all nonzero differences of the Fourier indices**, not the original equal-index arithmetic.

## 3. An exact mixed fourth moment on every fixed smooth high-frequency law

Fix nonnegative smooth probability density \(v(s,z)\) compactly supported on \(1<s<2,\ 0<A<z<B<\infty\). Write expectation against this law, \(A_*=A_s(Xz), B_*=B_s(Xz)\), and \(Y=\operatorname{Re}(A_*\overline{B_*})\), \(Z'=\operatorname{Im}(A_*\overline{B_*})\). We claim, uniformly over the bounded real arrays fixed before the average,
\[
 \mathbb E Y=r+o(1),\qquad
 \mathbb E Y^2=(FG+3r^2)/2+o(1),\qquad
 \mathbb E (Z')^2=(FG-r^2)/2+o(1).                                \tag{5}
\]
The mean follows by integrating by parts in z, bounding the off-diagonal by (3) with \(O((1+|h|)^{-2})\). The same proof gives \(\mathbb E Z'=o(1)\). In particular **any** deletion of \(o(1)\) measure in this fixed probability space costs \(o(1)\) in the mean by Cauchy and the second moments. This means \(o(X)\) ordinary area for bounded densities in \((s,\tau)\) on a full comparable-to-X band. It is not a relative \(o(1)\) deletion theorem on every moving narrow packet of (4).

To prove the two second moments, expand with positive-frequency indices i,j and negative indices k,l. In the [R8 lead fourth-moment argument](../lead/averaged-window.md) the integral for each fixed tuple has absolute value
\[
 \ll_v (1+X\Delta)^{-5},\qquad
 \Delta=|i+j-k-l|/X+|ij-kl|/X^2.
\]
The nonstationary phase proof applies because z is bounded away from zero; separation of the density into two factors is unnecessary. At \(\Delta=0\) the unordered pairs coincide and the integral is exactly one. We show that all nonpermutation tuples in \(\mathcal S^4\) cost \(o(H^2)\) in total.

For \(D\ge1\) and \(X\Delta\le D\), the near-product constraints are
\[
 |i+j-k-l|\le D,\qquad |(k-i)(k-j)|\le3XD.
\]
When \(i=j\) the count is \(O((X/L^2)^2D)\) trivially, and for fixed D it is \(O_D(X^{3/2})\) by the k constraint. Otherwise at \(U\le|i-j|<2U\) dyadic, i has \(O(X/L^2)\) choices, j has \(O(U/\log^2(2U))\) choices, k has \(O(XD/(U\log^2(2X/U)))\) choices since k is within \(O(XD/U)\) of i or j, and l has \(O(D)\) choices. These estimates also hold when an interval exceeds X by using the total count. Thus the contribution at U is at most
\[
 \ll \frac{X^2D^2}{L^2\log^2(2U)\log^2(2X/U)}.
\]
Splitting at \(\sqrt X\) proves an \(O(D^2H^2)\) total count, and the **middle range** \(U_0<U<X/U_0\) costs \(O(D^2H^2/\log(2U_0))\).

For fixed D and \(U_0\), the small range \(U\le U_0\) gives \(O_{D,U_0}(X^2/L^6)\) by (3) applied to the nonzero bounded difference \(i-j\), followed by the total count for k. In the large range \(U\ge X/U_0\) the k constraint forces k within \(O_{D,U_0}(1)\) of i or j. If distinct, apply (3) to that close pair and take the free third index from \(\mathcal S\); l has \(O_D(1)\) choices. If k equals i or j, l differs by at most D from the other index, and the nonpermutation case forces a nonzero difference there. The same bound follows. Taking X large and then \(U_0\to\infty\) proves \(o(H^2)\) nonpermutations for each fixed D. The \(O(D^2H^2)\) bound permits summing the dyadic tail against fifth-power decay. This proves the assertion.

It follows that
\[
 \mathbb E|A_*\overline{B_*}|^2=FG+r^2+o(1),\qquad
 \mathbb E(A_*\overline{B_*})^2=2r^2+o(1).
\]
In each formula the all-equal overcount costs \(O(1/H)\) by boundedness. Taking half the sum and half the difference of the real parts proves (5). These are identities up to fourth order, **not** a Gaussian limit or a factorization of independent prime events.

## 4. Explicit forced phase asymmetry and limits

For the opening f,b, if \(B_{\rm twin}/H=o(1)\) along a sequence then [R6 §1](../../round06/red/cap-and-biparity.md) gives
\[
 r\ge 2.70230+o(1),\quad G\ge 2.88049+o(1),\quad
 G-r\le .178193+o(1),\quad r\le F\le 7.309+o(1).
\]
Consequently on **every fixed** smooth probability law of §3,
\[
 \mathbb E Y^2\ge14.8456+o(1),\qquad
 \mathbb E Y^2-\mathbb E (Z')^2\ge14.6048+o(1).
\]
Also \(r\le\mathbb E(Y1_{Y>0})+o(1)\) and Cauchy give
\[
 \Pr(Y>0)\ge\frac{2r^2}{FG+3r^2}+o(1)
 \ \ge\ \frac{2(2.70230)^2}{7.309(2.70230+.178193)+3(2.70230)^2}
           +o(1)>.3399+o(1).
\]
The second comparison uses monotonicity after substituting \(G\le r+.178193+o(1)\). Thus a proved upper bound, for instance \(\mathbb E Y^2\le14.84\) or \(\Pr(Y>0)\le.339\) along unbounded scales, would contradict the no-twin scenario. **Neither is established.** In particular the moment difference in (5) already encodes \(2r^2\); merely writing the identity does not reduce the arithmetic task. The genuinely estimated pieces here are the nonzero displacements in (4) and all nonpermutation fourth-order interactions in (5).
