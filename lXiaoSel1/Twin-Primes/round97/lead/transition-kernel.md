# R97p · A resolved two-break kernel, through the first transition correction

**Scope.** This paper evaluates an **ordinary simplex** correlation and transfers it to an upper bound on true prime-neighbour squares. It does not assign the ordinary value to the true sample. Positive integer degree only. The leading normal transition was also obtained independently in the literature lane by a relative-coordinate transform, including a sharp-step case. Here we use a two-frequency calculation and complex Laplace inversion to obtain the first correction and an additive uniform error. Inputs for the arithmetic application only: [R97o](jumps.md), [R97m](moment.md), [LD12 (6)](../../round89/long-divisors/riesz.md). No priority claim.

## 1. Statement

Fix an integer \(r\ge1\), put \(\lambda=2r+1,\ \alpha=\lambda/2,\ \beta=1/\alpha\) (the letter \(\lambda\) here is **not** the Liouville function). For a list x let
\[
 D_x(a)=\sum_{A\subseteq[\#x]}(-1)^{|A|}(a-x_A)_+^r,\qquad
 K_l(a,b)=\int D_x(a)D_x(b)\frac{dx_1\cdots dx_{l-1}}{l!\prod_i x_i},
 \quad x_i>0,\quad \sum x_i=1 .
\]
In the definition of D, \(x_A=\sum_{i\in A}x_i\). Let \(\varphi,\Phi\) be the standard normal density and distribution. For \(0\le d<1\) define
\[
 t_l(d)=\frac{\lambda\log(1/d)-l}{\sqrt l},\qquad
 h_r=\sum_{m=1}^r\frac1{2m-1},\qquad
 P_r(a,t)=\frac{1-t^2}{3}+\alpha(\log(16a(1-a))-4h_r)-1 ,
\]
\[
 F_l(a,d)=\Phi(t_l(d))+\frac{\varphi(t_l(d))}{\sqrt l}P_r(a,t_l(d)),
 \qquad
 B_r(a)=\frac{(r!)^2[a(1-a)]^{\alpha-1}}{2\pi\Gamma(\alpha)\Gamma(\alpha+1)}.
\]
Take \(t_l(0)=+\infty,\ F_l(a,0)=1\). For each \(0<\delta<1/2\), uniformly for \(a,b\in[\delta,1-\delta]\), as \(l\to\infty\),
\[
 \boxed{\displaystyle
 \beta^{-l}K_l(a,b)
 = B_r(a)\left\{F_l(a,|a-b|)+(-1)^{l+r+1}F_l(a,|a+b-1|)\right\}
        +O_{r,\delta}(l^{-1}).}                                    \tag{1}
\]
The asymmetric writing of a on the right is intentional; a and b may also be interchanged. Thus two breakpoints that are separated on a fixed scale become orthogonal after normalization unless they are reflected. The limiting **diagonal** density is \(B_r(a)\) for \(a\ne1/2\); at \(1/2\) it doubles or vanishes. In a window with \(\lambda\log(1/|2a-1|)=l+O(\sqrt l)\) neither of these two extreme diagonal descriptions suffices. The error in (1) is additive, particularly when the two terms nearly cancel.

For finite real signed measures c,d on this compact interval, integrate (1) in \(dc(a)\,dd(b)\). The error is bounded by the product of their variations times the same error constant. For **fixed** measures, the leading term is
\[
 \sum_a B_r(a)c(\{a\})\{d(\{a\})+(-1)^{l+r+1} d(\{1-a\})\}+o(1),      \tag{2}
\]
by dominated convergence separately in each parity. For c=d the corresponding true \(\limsup_X\) of the order-l square in R97o, divided by \(\beta^l\), is at most \(3.243310\) times the ordinary quantity, for all sufficiently large l. This follows at each fixed l by R97o §2; hence (1) applies for c depending on l but fixed as X tends to infinity. For instance for the LD49 curve at fixed \(a<1/2\), writing its endpoint jump as \(J=1/(a+r_*)\), one gets
\[
 \limsup_X[1_{\omega(n)\ge l}R^2]\le
  3.243310\,\beta^l\left\{\frac{J^2 B_1(a)}{1-\beta}+O_a(l^{-1})\right\},
                    \qquad \beta=2/3
\]
by the faster-decaying continuous part in R97o. A mixed signed correlation on the actual primes cannot be replaced by (1) or bounded by applying the cap to a signed integrand.

## 2. The coupled Laplace transform

Set \(j=l-1>r,\ d\nu_j=\prod_{i\le j}dy_i/y_i\,/j!,\ u=\sum y_i\). Introduce the signed measure
\[
 dM_j^{a,b}(u)=\beta^{-j}\int_{\sum y_i=u}D_y(a)D_y(b)\,d\nu_j(y)
\]
where the notation denotes pushforward (the density in u uses the usual reciprocal slice). Its variation after multiplication by \(e^{-u}\) is bounded independently of a,b,j by R97o (6) and Cauchy. Let \(s=1+i\sigma\), and use principal logarithms throughout. Its Laplace transform is
\[
 {\cal L}_j(s)=\frac{(r!)^2\beta^{-j}}{4\pi^2 j!}
   \int_{\mathbb R^2} e^{i(a\xi-b\tau)}
       \frac{L_s(\xi,\tau)^j}{(\xi\tau)^{r+1}}d\xi d\tau ,
 \qquad
 L_s=\log(s+i\xi)+\log(s-i\tau)-\log s-\log(s+i(\xi-\tau)).
                                                                    \tag{3}
\]
As in R97o §3, integrate each coordinate with its phase; absolute Fubini before this step uses real part 1 and \(j>r\).

We give a uniform reduction of (3) for \(|\sigma|\le l^4\). Put \(\theta=\xi-\tau,\ z=\log s+\log(s+i\theta)\). Then
\[
 {\cal L}_j(s)=\frac{(r!)^2}{2\pi^2\lambda}
  \int_{|\theta|\le l^{40}} e^{ia\theta}
     \int_0^\infty p_l(t)\left(1-\frac{\alpha z}{t}\right)^j
                   \cos((a-b)e^{t/\lambda})\,dt\,d\theta
                +O_r(l^{-5}),                                     \tag{4}
\]
where \(p_l(t)=e^{-t}t^{l-1}/(l-1)!\). Here are details justifying the reduction.

* If either absolute frequency is at most \(l^{100}\), the part after normalization is \(O_{r,A}(l^{-A})\) for each fixed A. For the smaller frequency \(q\le1\) use the integral in R97o §3 to bound \(|L_s|\ll q\min(1,\max(|\xi|,|\tau|))\); for \(1<q\le l^{100}\) it is \(O(\log l)\), by integrating \(\min(2,qy)e^{-y}/y\). The two denominators then give the claim with \(j!\).
* If both are larger and \(|\theta|>l^{40}\), the band argument of R97o §3 now uses the absolute bound 1 for both Fourier factors. The real part of \(L_s\) differs by \(O(1)\) from \(\log|\xi|+\log|\tau|-\log|\theta|-\log|s|\), and is positive here for large l; the imaginary part is bounded. Thus the separated-band bound still saves \((\alpha/(2r))^j\), while in comparable bands \(1+|\theta|\asymp e^m\) one retains the saving \(e^{-(2r-1)m/2}\) after summing in the larger scale. Since \(m\ge40\log l-O(1)\) these terms are \(O_r(l^{-19})\).
* In the remaining region set \(\tau=\pm e^v\), so that
\[
 L_s=2v-z+O(l^{-60}),\qquad
 (\xi\tau)^{-r-1}=e^{-2(r+1)v}(1+O_r(l^{-60})).
\]
Here \(v\ge100\log l\); the two opposite arguments in the first pair of logs cancel. The restriction on \(|\xi|\) can be dropped in this calculation since this only adds a portion with \(|\tau|\le 2l^{100}\), negligible as in the first bullet. Both \(|2v-z|\) and \(|L_s|\) are bounded by \(2v+C\) with an absolute constant since \(\Re z\ge0,\ |\Im z|\le\pi\) and \(\Re z\ll 44\log l+1\). The normalized error is \(O_r(l^{-60}l^{40})\) by integrating \(e^{-\lambda v}(2v+C)^j\), or \(j e^{-\lambda v}(2v+C)^{j-1}\) for the difference of powers, against \(\beta^{-j}/j!\). After summing both signs extend v down to zero at cost \(O_{r,A}(l^{-A})\) as \(|z|\ll\log l\). Setting \(t=\lambda v\) proves (4).

## 3. The transition calculation and the sign of the correction

Set \(c=t_l(|a-b|)\). Denote Euler's constant by \(\gamma_E\). The t-integral in (4) equals
\[
 e^{-\alpha z}
   \left[\Phi(c)+\frac{\varphi(c)}{\sqrt l}
       \left(\frac{1-c^2}{3}-\lambda\gamma_E-\alpha z\right)\right]
 +O_r\left(\frac{e^{-\alpha\Re z}(1+|z|)^2}{l}\right) .              \tag{5}
\]
For this claim \(z\) ranges as in (4), and the estimate is uniform in c. To verify it, put \(x=(t-l)/\sqrt l\). In \(L^1(dx)\) the density including the complex tilt, before multiplication by the cosine, is
\[
  e^{-\alpha z}\varphi(x)
    \left[1+\frac1{\sqrt l}\left(\frac{x^3-3x}{3}+\alpha z x\right)\right]
\]
up to the error in (5). Indeed on \(|x|\le l^{1/12}\) Stirling with remainder and the Taylor expansion of \(\log(1+x/\sqrt l)\) give the unweighted factor with error \(O(l^{-1}(1+|x|^6)\varphi(x))\). The extra exponent is
\(j\log(1-\alpha z/t)=-\alpha z+\alpha z x/\sqrt l+
O_r((1+|z|)^2(1+x^2)/l)\); expanding gives the asserted integrated error. Outside this range, absolute value before centering is bounded by \(e^{-t}(t+\alpha|z|)^j/j!\). Translation by \(\alpha|z|\) loses at most a fixed polynomial in l, absorbed by the Gamma tails \(O(e^{-c_0 l^{1/6}})\) from exponential Markov with tilts \(\pm c_1 l^{-5/12}\) for suitably small fixed \(c_1>0\). Likewise the normal tails. This works even at \(t\) close to zero.

For any of the fixed polynomial times Gaussian weights \(W(x)\) occurring here,
\[
 \int W(x)\cos(e^{(x-c)/h})dx
  =\int_{-\infty}^c W(x)dx-\gamma_E h W(c)+O_W(h^2),
                      \quad h=\lambda/\sqrt l.                     \tag{6}
\]
In fact \(D(v)=\cos(e^v)-1_{v<0}\) has integral \(-\gamma_E\), with the positive tail understood as an improper integral. The constant follows, for example, by subtracting \(1/z'\) from
\(\int_0^\infty t^{z'-1}\cos t\,dt=\Gamma(z')\cos(\pi z'/2)\), \(0<z'<1\), and letting \(z'\downarrow0\) (insert a positive exponential damping, evaluate the Gamma integral, then remove damping by parts; tails are uniform for \(0\le z'\le1/2\)). The negative primitive from \(-\infty\) is \(O(e^{2v})\), and the positive tail primitive is \(O(e^{-v})\) by integration by parts. Thus in the difference integral \(h\int D(v) W(c+hv)dv\) one can replace W by its central value at a cost \(O(h^2\|W'\|_\infty)\) by parts on both half-lines. The limit \(c=+\infty\) is immediate. Since the two incomplete polynomial moments are \((1-c^2)\varphi(c)\) for \(x^3-3x\) and \(-\varphi(c)\) for x, this proves (5).

## 4. Inversion at a sharp total, not just a smoothed test

Write \(C_r=(r!)^2/(\pi\lambda)\) and, with \(\zeta\) a real parameter near \(\alpha\), set
\[
 dQ_\zeta^a(u)=
 C_r\,\frac{a^{\zeta-1}(u-a)_+^{\zeta-1}}{\Gamma(\zeta)^2}\,du .
\]
The normalizing \(C_r\) is held constant on differentiation. In (4)–(5), extending the main \(\theta\)-integrals to all real numbers costs \(O_r(l^{-15})\) by \(\alpha\ge3/2\). Fourier inversion gives
\[
 (2\pi)^{-1}\int e^{ia\theta}e^{-\zeta z}d\theta
 =s^{-\zeta} e^{-sa}\frac{a^{\zeta-1}}{\Gamma(\zeta)} .
\]
Hence \({\cal L}_j(s)\) is the Laplace transform of
\[
  dN_l(u)=
 \left[\Phi(c)+\frac{\varphi(c)}{\sqrt l}
       \left(\frac{1-c^2}{3}-\lambda\gamma_E+\alpha\partial_\zeta\right)\right]
                   dQ_\zeta^a(u)\big|_{\zeta=\alpha}               \tag{7}
\]
up to error, for \(|\sigma|\le l^4\),
\[
 \ll_r l^{-5}+\frac{1}{l}
         \frac{(1+\log(2+|\sigma|))^2}{(1+|\sigma|)^\alpha}.
\]
Indeed integrate the bound in (5) in \(\theta\), translating \(\theta+\sigma\). The factor \((1+|\sigma|)^{-\alpha}\) makes the error integrable. For all larger \(|\sigma|\) both transforms are bounded uniformly by the weighted variation in §2 and the integrability of \(e^{-u}|dN_l|\).

To justify a sharp cutoff at \(u=1\), let \(\epsilon=1/l\). Use smooth real approximants \(W_\pm\) on \([0,\infty)\) sandwiching \(1_{[0,1)}\), between zero and one, equal to it outside the \(\epsilon\)-strip about 1, and continue them smoothly to vanish below \(-1\). Choose them by scaling fixed smooth transitions so the \(L^1\)-norm of the second derivative of \(e^u W_\pm(u)\) is \(O(l)\). Fourier inversion of this test against the difference of the measures weighted by \(e^{-u}\) costs \(O_r(1/l)\): for the low frequencies use its bounded transform, and for \(|\sigma|>l^4\) integrate \(O(l/\sigma^2)\). The model density in (7) is uniformly bounded on the strip for \(a\in[\delta,1-\delta]\). On each diagonal \(a=b\) the true measure \(M_j^{a,a}\) is positive, so its integral of \(W_+-W_-\) is \(O_{r,\delta}(1/l)\). Cauchy for the defining y-integral gives the same bound in absolute variation tested by \(W_+-W_-\) for any pair a,b. This removes the smoothing in (7) with the claimed \(O_{r,\delta}(1/l)\), without imposing positivity on the mixed transform.

Since
\[
 Q_\zeta^a([0,1))=C_r
   \frac{a^{\zeta-1}(1-a)^\zeta}{\Gamma(\zeta)\Gamma(\zeta+1)},
\]
the coefficient after differentiation in (7) is
\[
 \frac{1-c^2}{3}-\lambda\gamma_E+\alpha\{\log(a(1-a))
               -\psi(\alpha)-\psi(\alpha+1)\}=P_r(a,c).
\]
Here \(\psi\) is the logarithmic Gamma derivative; use the recurrence and the half-integer identity from duplication, \(\psi(\alpha)=-\gamma_E-2\log2+2h_r\). In particular retaining the oscillatory smoothing correction in (6) is essential: **no** Euler constant remains in (1).

We have proved \(M_j^{a,b}([0,1))=Q_\alpha^a([0,1))F_l(a,|a-b|)+O_{r,\delta}(1/l)\). Finally size bias \(1=\sum_i x_i\) on the original simplex leaves the free y-integral of the product
\[
 \{D_y(a)+(-1)^{l+r+1}D_y(1-a)\}
 \{D_y(b)+(-1)^{l+r+1}D_y(1-b)\}.
\]
The two direct terms have the same distance argument, as do the two reflected terms. Also \(P_r(a,c)=P_r(1-a,c)\) and \(\beta^{-1}(Q_\alpha^a+Q_\alpha^{1-a})([0,1))=B_r(a)\). This proves (1).
