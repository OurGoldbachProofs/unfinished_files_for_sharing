# R8 red: the same fixed shift in any one prescribed high-frequency tube

**Paper reduction for review.** The arithmetic inputs here are the actual support of the centered prime output, the sparsity of both rough supports, and the targets of [R7 §§1–2](../../round07/lead/curved-window.md). A local interpolation kernel and a sparsity improvement to [R8's fourth moment](../lead/averaged-window.md) are proved below. The new statistic uses a **reweighted** input transform. This is not a bound for the omitted pieces of the old unweighted integral. No sign bound on the new packet is claimed.

## 1. Result

Retain \(I=(X,2X]\), \(L=\log X,\ w=\log L,\ Q=\prod_{p\le w}p,\ S=\mathfrak S_2,\ M_0=X/L\), \(g\) equal to P or E of R7 and
\[
 \Theta(n)=\theta(n+2)-\frac Q{\varphi(Q)}1_{(n+2,Q)=1},
 \qquad Z=\frac1{SM_0}\sum_{m\in I}g(m)\Theta(m).
\]
Indices m and n are both **input** positions; the prime shift is always +2. For \(1\le s\le2,\ y_m=s+m/X\), let
\[
 F_{\Theta,s}(\tau)=X^{-1}\sum_{n\in I}\Theta(n)y_n^{i\tau},\qquad
 G_s(\tau)=X^{-1}\sum_{m\in I}g(m)a_m(s,\tau/X)y_m^{i\tau}.
\]
Let \(v\) be the fixed nonnegative smooth center density of integral one from R8. Fix \(0<\epsilon<1\). Prescribe **any** smooth center curve \(\kappa:[1,2]\to[A,B]\) with \(0<A<B<\infty\) and uniformly bounded first six derivatives. A fixed constant, say \(3/2\), is sufficient. There are explicit amplitudes \(a_m\) with derivatives through order six bounded by \(L^{\epsilon/8}\) for large X, supported in
\[
 \mathcal T_\kappa=\{(s,\tau):1\le s\le2,\ |\tau-X\kappa(s)|\le C_\epsilon X/\log w\}.
\]
Then, uniformly over measurable deletion sets \(\mathcal B\subset\mathcal T_\kappa\) with \(\iint_{\mathcal B}v(s)\,ds\,d\tau\le X/L^{2+\epsilon}\),
\[
 \boxed{\displaystyle Z=\frac L{2\pi S}\operatorname{Re}
       \iint_{\mathcal T_\kappa\setminus\mathcal B}v(s)
            G_s(\tau)\overline{F_{\Theta,s}(\tau)}\,ds\,d\tau+o(1).} \tag{1}
\]
This is one **positive-frequency** tube of fixed location or smoothly moving location, not a search over all signed windows to find a good one. Its width is \(o(X)\), slowly: \(\log w=\log\log\log X\). The constants can be large. Any one admissible choice suffices in (1); the data may be inspected before choosing the curve in this bounded class and the deletion set. As in R8, g itself must not change with s. No theorem on short intervals is used for (1).

A concrete consequence: if \(Z\ge z>0\) along a sequence, then for every such tube the region
\[
 \operatorname{Re}\big(G_s(\tau)\overline{F_{\Theta,s}(\tau)}\big)>
                 \frac{\pi S z\log w}{2 C_\epsilon X L}           \tag{2}
\]
inside it must have v-weighted area **greater than** \(X/L^{2+\epsilon}\) eventually. Otherwise delete that region in (1); the real part of the remaining contribution is at most \(z/2+o(1)\). If twins cease, E with \(\xi_q=1\) has \(Z\ge .547\) at every sufficiently large scale, by [the R6 lower count](../../round06/red/cap-and-biparity.md) and the model computation of R7. Thus a sufficiently sparse positive set (2) in even one such tube on unbounded scales would force twins. Only this implication, not that sparsity, is proved.

## 2. Short-support counts and the local interpolation polynomial

The following uniform fact will be used twice. An interval of length R in which the allowed integers avoid one prescribed residue per prime up to \(R^{.01}\) contains \(O(R/\log(2R))\) allowed integers for \(R\ge1\). Indeed in the [elementary Selberg bound](../../round05/literature/row-psd-radius.md) take one root per odd prime, \(g(p)=1/p\), \(D=R^{.01}\). The triangular weights have \(|\lambda_d|\le1\), the rounding error per pair of moduli is at most one, and the main denominator is \(\gg\log D\): restrict the Euler product to \(p\le D^{1/4}\) where the mean sampled log-divisor is \(\le(1/4+o(1))\log D\), then apply Mertens. Bounded R are trivial.

Take \(\rho=\epsilon/8\), and let
\[
 R=\lfloor c_\epsilon w\log w\rfloor,\quad k=2\lceil100w\rceil,\quad
 \mathcal A_m=\{h\in\mathbb Z:0<|h|\le R,\ (m-h+2,Q)=1\}.
\]
The small positive constant \(c_\epsilon\) is fixed below. For \(1\le T\le R\), the count of these h with \(|h|\le T\) is \(O(T/\log(2T))\), since \(T^{.01}\le w\). Partial summation therefore yields an absolute constant C such that
\[
 \sum_{h\in\mathcal A_m}\log(1+2R/|h|)
 \le C R/\log R :
\]
bound the endpoint by \(\log3\) times the count and the integral by \(O(\int_1^R dt/\log(2t))\). Choose \(c_\epsilon\) so small that the right side is at most \((\rho/4)w\) for large X. In particular \(N_m=|\mathcal A_m|< w\). Put
\[
 p_m(u)=\prod_{h\in\mathcal A_m}(1-u/h),\qquad
 \Psi_m(u)=p_m(u)\left(\frac{\sin(4u/R)}{4u/R}\right)^k,
\]
with continuous value at zero. The degree-\(N_m\) polynomial interpolates only **possible** nonzero output displacements in this short range, with no use of the true output labels. We have \(\Psi_m(0)=1,\ \Psi_m(h)=0\) on \(\mathcal A_m\). On \(|u|\le2R\) both \(|p_m(u)|\) and \(|p_m'(u)|/(1+\log R)\) are \(O(L^{\rho/4})\), by differentiating the product and summing \(1/|h|\). Thus \(\sup_{|u|\le2R}|\Psi'_m(u)|\ll L^{\rho/4}(1+\log R+k/R)\). For \(|u|\ge R/2\),
\[
       |\Psi_m(u)|\le L^{\rho/4}\max(1,|u|/(2R))^{N_m}
                                 (R/(4|u|))^k .                 \tag{3}
\]
In particular \(\int |u|^j|\Psi_m(u)|\,du\ll_j L^{\rho/4} R^{j+1}\) for \(0\le j\le 6\).

Using \(\widehat\Psi_m(t)=\int\Psi_m(u)e^{-itu}\,du\), its support is contained in \([-4k/R,4k/R]\). Indeed the sinc is the characteristic function of the uniform law on this interval divided in scale by k, i.e. on \([-4/R,4/R]\). Taking its kth power convolves the law k times, and multiplying by a polynomial only differentiates that convolution, without enlarging its support. Equivalently this argument may first be made in distributions, since the preceding integrable moments already show that the resulting transform is a \(C^6\) function. No nondecaying distributional boundary term is used.

## 3. Recentered curved inversion

Set
\[
           a_m(s,z)=y_m^{-1}\,\widehat\Psi_m((z-\kappa(s))/y_m).
\]
Since \(2\le y_m\le4\), its support in z has \(|z-\kappa(s)|\le16 k/R\le C_\epsilon/\log w\) for some fixed \(C_\epsilon\). Its derivatives through order six in s and z are at most \(L^\rho\) for large X by the moment bounds and the assumed derivative control. For each fixed s, expand the integral over \(\tau\) with no deletion. After division by \(2\pi X\), the kernel for m and n is exactly
\[
 \frac1{2\pi X}\int a_m(s,\tau/X)e^{i\tau\log(y_m/y_n)}\,d\tau
  =e^{i X\kappa(s)\log(y_m/y_n)}\Psi_m(Xy_m\log(y_m/y_n)).          \tag{4}
\]
For \(h=m-n\) and \(u=Xy_m\log(y_m/y_n)\), we have \(|h|/2\le |u|\le2|h|\) by the mean-value theorem. For \(|h|\le R,\ u=h+O(h^2/X)\) uniformly by Taylor expansion. When \(0<|h|\le R\) and \(\Theta(n)\ne0\), h belongs to \(\mathcal A_m\): the output model and primes are both supported on the unit classes. Hence by the derivative bound the absolute sum of the off-diagonal kernel at these h is \(O(L^{\rho/2}R^3/X)\), per m. At \(|h|>R\) use (3) to obtain an absolute sum at most
\[
 \ll L^{\rho/4}2^{-k}\!\sum_{|h|>R} (|h|/R)^{N_m-k}
 \ll L^{-130},
\]
using \(|u|\le2|h|\) in the polynomial product with reference radius \(2R\), and \(|u|\ge|h|/2\) in the sinc bound. The diagonal is one. Multiplication by the coefficient bounds \(|g|\ll1,\ |\Theta|\ll L\), summation over m, and the prefactor \(L/(SX)\) therefore give \(Z+o(1)\) uniformly in s. This proves (1) before deletion. In particular the near-diagonal linearization is only used for a polylogarithmic number of actual integer displacements, not on the full curved phase.

## 4. Sparse-support improvement of the fourth moment

For \(S_0\subset I\) with
\[
 \#(S_0\cap J)\ll T/\log(2T)\qquad(1\le T\le X,\ |J|=T),
\]
and coefficients supported on \(S_0\) whose s,z derivatives of orders zero through six are \(\ll D\), we have
\[
 \int_1^2v(s)\int_{A X/2}^{2 B X}
 \left|\frac1X\sum_{m\in S_0}a'_m(s,\tau/X)y_m^{i\tau}\right|^4
       \,d\tau\,ds
       \ll_{v,A,B} D^4\frac{\log L}{X L^2}.                         \tag{5}
\]
Take a smooth nonnegative z cutoff covering \([A/2,2B]\) and supported in \([A/4,3B]\); all coefficients under consideration extend to this range. The [R8 nonstationary argument](../lead/averaged-window.md) now gives decay \((1+X\Delta)^{-5}\) after expansion, with a factor \(O(D^4)\) from the four amplitudes. The phase is the same as there. The derivative bounds, not just pointwise bounds, on the variable amplitudes are what permit this step.

For \(\Delta\le B'/X,\ B'\ge1\), the four integer indices \(i,j,k',l'\) satisfy
\[
 |i+j-k'-l'|\le B',\quad |(k'-i)(k'-j)|\le3 XB'.
\]
At \(i=j\) count \(O((X/L)^2 B')\) choices directly. For \(T\le|i-j|<2T\) dyadic, the pair \(i,j\) has \(O(XT/(L\log(2T)))\) choices. The index \(k'\) lies within \(O(XB'/T)\) of i or j, giving \(O(XB'/(T\log(2X/T)))\) choices, also valid if the interval exceeds X by using the total count. Finally \(l'\) has \(O(B')\) choices. The dyadic sum of \(1/(\log(2T)\log(2X/T))\) is \(O(\log L/L)\), by splitting at \(\sqrt X\) and summing the harmonic series. Hence the count is \(O(X^2(B')^2\log L/L^2)\). Sum with \(B'=2^j\), \(j\ge0\), using the fifth-power decay, and multiply by \(X/X^4\), to get (5).

The g support and the true prime-output support obey the counting hypothesis by §2, as \(X^{.175}>X^{.01}\). Apply (5) with \(D\ll L^\rho\) to G and with \(D\ll L\) to the true prime output. The model part has no such sparsity but has magnitude \(Q/\varphi(Q)\ll\log w\) by Mertens, so R8 (5) gives \(O(L(\log w)^4/X)\), smaller than the true prime bound. Consequently the two fourth moments over the tube are respectively
\[
 \ll L^{4\rho-2}\log L/X,\qquad \ll L^2\log L/X .
\]
By Hölder \(4,4,2\) the deleted absolute integral including the factor L costs
\[
   \ll L^{1+\rho}\sqrt{\log L/X}\sqrt{X/L^{2+\epsilon}}
     =L^{\rho-\epsilon/2}\sqrt{\log L}=o(1).
\]
This proves (1), uniformly over the stated choices. The same sparse count independently strengthens R8's deletion on a fixed comparable-to-X dyad of its original transform; the new tube identity itself depends essentially on the different amplitude.

**Scope.** The interpolation forces a coherent signed overlap in every prescribed tube if the original discrepancy is large. It does not multiply the discrepancy by the number of disjoint tubes for free: the amplitude changes with the tube, and can grow. The test (2) is a new sufficient condition, not an observed area estimate or a proof of the desired sign.
