# R8 | Averaging a transform, not the shift: a near-product fourth moment

**Paper theorem for review.** This isolates a dense, approximately square-root-sized spectral overlap. It does **not** bound its signed integral. The moment estimate below uses elementary real-variable arguments; it does not appeal to the marked operator. Use [R7's notation and true target coefficients](../../round07/lead/curved-window.md). In particular \(g\) is either P or E, \(\Theta(m)\) is the centered true prime weight at **\(m+2\)**, and \(Z(g)=(SM_0)^{-1}\sum g(m)\Theta(m)\). The row selector is arbitrary subject to its bound, but it must be fixed as a function of the data **before** the auxiliary center average. It may not be changed when the center changes.

## 1. Exact identity and quantifiers

Fix nonnegative \(v\in C_c^\infty(1,2)\) of integral one and even real \(\psi\in C_c^\infty(-1/5,1/5)\) with \(\psi(0)=1\). Put
\[
 F_{f,s}(\tau)=X^{-1}\!\sum_{X<m\le2X} f(m)\exp(i\tau\log(s+m/X)),
 \qquad \widehat\psi(t)=\int_{\mathbb R}\psi(r)e^{-itr}\,dr .
\]
For **each** \(1\le s\le2\), with exactly the same \(Z(g)\), Fourier inversion gives
\[
 Z(g)=\frac L{2\pi S}\int_{\mathbb R}\widehat\psi(\tau/X)
            F_{g,s}(\tau)\overline{F_{\Theta,s}(\tau)}\,d\tau.       \tag{1}
\]
Indeed two distinct input indices have log-coordinate separation at least \(1/(4X)\). The kernel \(\psi(X\log((s+m/X)/(s+n/X)))\) is exactly \(1_{m=n}\). Integrating (1) against \(v(s)\,ds\) therefore leaves the prescribed **fixed** shift unchanged. There is no average over shifts and no claim about a moving population.

Let \(T=X^{13/15-\delta}\), \(0<\delta<1/30\) fixed. Use dyads \(U=2^j T\) meeting \(T<|\tau|\le XL\), \(j\ge0\), with the last one shortened as necessary; call their disjoint symmetric pieces \(I_U\). For each U, allow an arbitrary measurable deletion set
\[
 \mathcal B_U\subset[1,2]\times I_U,\qquad
 \int_1^2 v(s)\,|\{\tau:(s,\tau)\in\mathcal B_U\}|\,ds\le U L^{-12}.        \tag{2}
\]
These sets are allowed to depend on the centers, all the input data and both transforms. In particular a different set of this length may be selected for every s. Uniformly over all such choices, the following holds:
\[
 Z(g)=\frac{L}{2\pi S}\operatorname{Re}\sum_U
 \iint_{([1,2]\times I_U)\setminus\mathcal B_U}
    v(s)\widehat\psi(\tau/X) F_{g,s}(\tau)\overline{F_{\Theta,s}(\tau)}
    \,d\tau\,ds+o(1).                                                \tag{3}
\]
One may additionally impose both amplitude cuts
\[
   L^{-5}/\sqrt U\le |F_{f,s}(\tau)|\le L^8/\sqrt U,\qquad f=g,\Theta,    \tag{4}
\]
without changing (3) beyond \(o(1)\). The thresholds in the corresponding sufficient tests remain .373, .547 and 1.225. They are **still open**.

## 2. A fourth moment with no arithmetic hypothesis

For any fixed complex sequence on I of magnitude \(\le D\), and \(U\ge1\), we have
\[
 \int_1^2 v(s)\int_{U\le|\tau|\le2U}|F_{f,s}(\tau)|^4\,d\tau\,ds
 \ll_v D^4 L\left(\frac 1U+\frac{U}{X^2}\right).                     \tag{5}
\]
Use a fixed nonnegative smooth cutoff in \(z=\tau/U\), supported in \(1/2<|z|<3\) and at least one on the two indicated ranges. Expand the fourth power. For \(a,b,c,d\) in \(X^{-1}I\) on the \(1/X\)-grid define
\[
 P(s)=(s+a)(s+b),\quad R(s)=(s+c)(s+d),\quad
 \Delta=|a+b-c-d|+|ab-cd|,\quad h(s)=\log(P(s)/R(s)).
\]
The oscillatory integral in s,z has phase \(Uz h(s)\). All positive-order derivatives of h, and h itself, are \(O_j(\Delta)\) on this fixed compact range. This follows by writing \(P-R=\alpha s+\beta\), \(|\alpha|+|\beta|=\Delta\), and differentiating \(h=\log(1+(\alpha s+\beta)/R)\), where P and R are bounded above and away from zero. Conversely \(|h|+|h'|\gg\Delta\): recover \(P-R=R(e^h-1)\), then \(\alpha=R'(e^h-1)+Re^h h'\), then \(\beta\). Thus \(|\nabla_{s,z}(z h(s))|\gg\Delta\). For \(\Delta>0\), divide the phase function by \(\Delta\) and integrate by parts with its gradient divided by the squared gradient norm. The amplitude is compactly supported, so the double integral is \(O_A((1+U\Delta)^{-A})\) for every fixed A, also trivially at \(\Delta=0\). The change of variables in frequency supplies a factor U outside this estimate.

For clarity the integer near-collision count is
\[
 \#\{(a,b,c,d):\Delta\le r\}
      \ll X^2 L(1+Xr)^2,\qquad r\ge0.                               \tag{6}
\]
Indeed write the integer numerators as \(i,j,k,l\). Then
\[
 |i+j-k-l|\le Xr,\qquad |ij-kl|\le X^2r,\qquad
 |(k-i)(k-j)|\le3X^2r .
\]
The last inequality follows by substituting \(i+j=k+l+O(Xr)\). After fixing i,j,k there are \(O(1+Xr)\) choices for l. At difference \(t=|i-j|\ge1\), at least one of \(|k-i|,|k-j|\) is \(\ge t/2\); hence \(O(1+X^2r/t)\) choices for k. Each t has at most \(2X\) choices for i,j. For \(t=0\) the trivial \(X^2\) bound for i,j,k suffices. Summing proves (6), including exact equalities. With \(r=2^j/U,\ j\ge0\), summing the integration-by-parts bound with e.g. \(A=5\), and multiplying by \(D^4 U/X^4\), proves (5).

## 3. Uniform deletion and the square-root band

The low-frequency estimate and tail proof from [R7 sections 2--3](../../round07/lead/curved-window.md) are uniform in \(1\le s\le2\): the new inverse position is \(X(e^u-s)\), the Jacobian is comparable to X, the spacing lower bound is \(1/(4X)\), and the moving interval lengths are still \(\asymp X/T\). The only short-interval input remains [Guth--Maynard, Corollary 1.4](https://arxiv.org/pdf/2405.20552#page=3) on the prime output. The fixed grid of lengths may cover the entire range for every s. This leaves the disjoint \(I_U\)'s in (1).

For each U apply Holder with exponents 4,4,2 in \(v(s)\,ds\,d\tau\) to the two transforms and the indicator (2). Since \(|g|\ll1,\ |\Theta|\ll L\), (5) gives the following bound for the **absolute** error, including the normalizing factor L:
\[
 \ll L^2\sqrt{L(1/U+U/X^2)}\sqrt{U L^{-12}}
  \ll L^{-7/2}(1+U/X).
\]
This is \(o(1)\) after summing the \(O(L)\) dyads. The estimate is uniform over sets chosen after seeing both transforms. It controls the integral of an absolute error over s, not a favorable choice of the phase of this error.

For the additional upper cuts in (4), the spacing bound (2) of R7 gives \(\int_{I_U}|F_{f,s}|^2d\tau\ll (1+U/X)L^2\ll L^3\) for either f, **for each s**. Thus the removed length per dyad is \(O(U L^{-13})\), so the same estimate applies. For the lower cuts, the restricted norm of the small factor is \(O(L^{-5})\) and the unrestricted norm of the other factor is \(O(L^{3/2})\). Including L and summing dyads costs \(O(L^{-3/2})\). This proves (3)--(4).

## 4. Scope

The deletion \(U/L^{12}\) is a power-sized improvement over \(X^{1/6-\eta}\) on every stated dyad, but still a **vanishing fraction** of each dyad, not almost the entire frequency range. The argument applies to bounded deterministic coefficient tables, including artificial ones: by itself it is not a primality mechanism. It shows why a proof based only on a sparse set of coherent peaks will miss any fixed-size remainder. The unresolved input is the signed cross-correlation of the two transforms through the dense range (4). No small mean or random-phase assumption was used.
