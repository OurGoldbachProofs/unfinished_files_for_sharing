# R97-L17 · Heavy labels on both legs of the true annulus

**Scope.** Absolute localization, not a sign estimate. Inputs: [R97ℓ (1),(3)](../lead/annulus.md) on the actual shifted-prime sample and [R97m (4)](../lead/moment.md) on the ordinary simplex. No assumption of an ordinary shape law for actual primes, no growing-mark use of [L16](missing-marks.md), and no priority claim.

## 1. A sublinear list of macroscopic primes

Fix \(h=+2\) or \(-2\) separately,
\[
 [f]=H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h)f(n),\qquad
 H=\mathfrak S_2 X/\log^2X,\qquad
 \mathfrak S_2=2\prod_{p>2}(1-(p-1)^{-2})
\]
(product over primes). Take X to infinity first at fixed integer k, then k to infinity. Keep the notation of R97ℓ: on squarefree composites \(x_i=\log_n p_i\), \(x_S=\sum_{i\in S}x_i\), \(u_S=1/2-x_S\), \(w_S=\log(1/(2u_S))\) for \(u_S>0\). Put \(L_k=k/25,\ U_k=16k/5,\ I_k=(L_k,U_k]\). For the upper estimates below “high” means \(k+2\le\Omega(n)\le80k\), \(\mu^2(n)=1\), \(\min x_i>e^{-14k}\); extra restrictions may always be imposed. Define
\[
 f_a(t)=(1-t/a)_+,\quad
 \Delta_y f(t)=\sum_{E\subseteq[\#y]}(-1)^{|E|} f(t+y_E),\quad
 \mathcal W_a(y)=|\Delta_y f_a(0)|^2.
\]
For a positive nonempty list z of mass below \(1/2\) let
\[
 b(z)=g(z)-\!\sum_{\varnothing\ne E\subsetneq[\#z]} b(z|_E)\mathcal W_{u_E/4}(z|_{E^c}),
 \qquad g(z)=
 \begin{cases}4z_1(1-z_1)&\#z=1,\\8z_1z_2&\#z=2,\\0&\text{otherwise}.\end{cases}
\]
Here \(u_E=1/2-z_E\) on that list. Let \(\mathcal P_I^{\rm abs}\) be the sum over nonempty S with \(x_S<1/2,\ w_S\in I\) of \(|b(x|_S)|\mathcal W_{u_S/4}(x|_{S^c})\); \(\mathcal P_I\) omits the absolute value.

Fix constants \(0<d<1/2,\ 0<\gamma<1-2d,\ C>0\). Put
\[
 W=k^d,\quad \alpha=e^{-W},\quad
 Z_\alpha(x)=\sum_i\min(x_i,\alpha),\quad D_k=Ck\alpha/\log k.
\]
We prove
\[
 \limsup_X[1_{\rm high}1_{Z_\alpha\ge D_k}\mathcal P_{I_k}^{\rm abs}]
 \ \ll\ \exp\{(48/5-C\gamma)k+O(k^{\gamma+2d}+\log k)\}.             \tag{1}
\]
For \(d=1/3,\gamma=1/4,C=40\) this is \(O(e^{-.3k})\) for sufficiently large k, not an assertion of a useful finite cutoff. Thus in R97ℓ (1) one may impose \(Z_\alpha<D_k\) on the high term at no change in the error order. The same condition implies \(Z_{\alpha'}/\alpha'<Ck/\log k\) simultaneously at all larger thresholds, by monotonicity.

In every retained high incidence put \(a=\prod_{i\in S,\,x_i>\alpha}p_i,\ b'=\prod_{i\notin S,\,x_i>\alpha}p_i,\ t=n/(ab')\). Then
\[
 1/2-D_k-e^{-L_k}/2<\log_n a<1/2,\qquad
 1/2-D_k<\log_n b'<1/2+e^{-L_k}/2,
\]
\[
 \log_n t<D_k,\quad P^+(t)\le n^\alpha,\quad
 \Omega(ab')<Ck/\log k,\quad \Omega(t)>k+2-Ck/\log k.
\]
These are two near-middle products of \(o(k)\) genuine prime factors in total and a common tiny remainder containing almost all the factors. They need not themselves be prime. This is a support condition, not a right to count the same incidence twice, or a uniform approximation that discards how the tiny factors split.

## 2. Tilt every coordinate, including the last complementary list

Write \(R=k^\gamma,\ \lambda=(\log R)/\alpha,\ H_0(x)=\exp(\lambda\min(x,\alpha)),\ E(x)=H_0(x)-1\). For a list use \(H_0(y)=\prod_i H_0(y_i)\). By convexity
\[
 E(x)\le R\min(1,x/\alpha),\quad D=\int_0^1 E(x)\frac{dx}x\le R(1+W).
\]
On lists of size j and sum s let \(d\mu_j^s=\prod_{i<j}dy_i/(j!\prod_{i\le j}y_i)\), eliminating the last coordinate. In particular \(d\mu_1^s\) has mass \(1/s\). For \(a>0,\ 0<s\le1\) set
\[
 K^H_a(s)=\sum_{j\ge1}\int H_0(y)\mathcal W_a(y)d\mu_j^s(y).
\]
We have the two bounds
\[
 K^H_a(s)\le e^{4D}\{a^{-1}+4R\min(1,s/\alpha)/s\},
 \qquad K^H_a(s)=H_0(s)s/a^2\quad(0<s<a).                 \tag{2}
\]
For the first expand each \(H_0=1+E\). With m marked coordinates z and a nonempty unmarked list, integrate the unmarked coordinates first. The factorial split is exact by symmetry. At residual mass \(s-\sum z_i>0\) the square isometry R97m (4) for \(\Delta_z f_a\) bounds the sum over all positive residual orders by
\[
 \int_0^\infty|(\Delta_z f_a)'(t)|^2dt\le 4^m/a
\]
by the triangle inequality for translated derivatives. Integrate the marked positions at weight \(\prod E(z_i)dz_i/z_i\) divided by \(m!\), extending past the original simplex up to the unit cube, and sum. For the all-marked case multiply by \(1=\sum_i y_i/s\), then use symmetry to drop the last reciprocal factor. Bound \(E(y_j)\) by \(R\min(1,s/\alpha)\), the square by \(4^j\) and the remaining factors as before with factorial \((j-1)!\). This includes \(j=1\). For the second assertion all sums lie on the linear piece, so only order one survives.

For a preceding core at \(w'\), \(u'=e^{-w'}/2\), followed by a nonempty list of total \(s=u'(1-e^{-v}),\ v=w-w'>0\), the Jacobian is \(u'\,dw'\). Thus
\[
 u'K^H_{u'/4}(s)\le 4R+M1_{v\ge b_*},\quad
 M=(4+16R)e^{4D},\quad b_*=\log(4/3).
                                                               \tag{3}
\]
For the final complement at \(u=e^{-w}/2\) the needed bound is \(uK^H_{u/4}(1/2+u)\le 8R e^{4D}\). Without the tilt the predecessor kernel equals \(\kappa(v)=\min(16(1-e^{-v}),4)\), again by R97m (4).

## 3. Tilt up to the crossing, never across the whole late chain

Put \(w_*=\log(1/(2\alpha))\) and use sufficiently large k. Write
\[
 E^H(w)=\sum_{i\ge1}\int H_0(z)|b(z)|d\mu_i^{1/2-u}(z),\quad u=e^{-w}/2,\ w>0.
\]
Dominate by expanding b recursively with all signs made positive. This gives chains of nonempty disjoint ordered blocks, beginning with g of size 1 or 2 and then squares. Splitting a list at a chosen subset introduces no factorial loss, since \(\binom{i+j}{i}/(i+j)!=1/(i!j!)\). The source integrated against reciprocal slices is at most \(4R^2\) since without the tilt its two terms are \(4(1-\beta)+4\beta=4\), \(\beta=1/2-u\).

On \(w\le w_*\) dominate each step by (3), and use the convolution norm after multiplying by \(e^{-s_0w}\) with
\[
 s_0=8R+b_*^{-1}\log(1+M).
\]
The kernel integral is at most \((4R+1)/s_0\le5/8\); consequently the full positive chain sum is bounded by \(12 R^2e^{s_0w_*}=\exp(O(k^{\gamma+2d}))\). This applies first to finite chain length and then by monotone summation.

On \(w>w_*\), retain the tilt on the source and on all steps **whose predecessor** is at \(w'\le w_*\), including the step that crosses. All remaining added coordinates together have mass less than the slack at the first crossed core, hence at most \(\alpha\); their entire omitted tilt product is at most R, once per chain, not per block. A source starting on the far side is itself the first crossed core. The reduced chain sum there has source bounded by
\[
 4R^2+(4R+M)w_*\,12R^2 e^{s_0 w_*}
 \le\exp(O(k^{\gamma+2d})).
\]
Its later steps have exactly the untilted kernel, with
\[
 \int_0^\infty e^{-3v}\kappa(v)\,dv
 =\frac{16(1-(3/4)^4)}{12}=\frac{175}{192}<1.
\]
Using the corresponding geometric series as above, restoring the single omitted factor and absorbing it, gives
\[
 E^H(w)\le\exp(3w+O(k^{\gamma+2d})).                         \tag{4}
\]
In particular it is not valid to assign the large factor \(e^{4D}\) to every block all the way to linear w.

## 4. Transfer to the actual sample

Apply R97ℓ (3) with the continuous weight \(H_0(x)\) on the two lists. At fixed k everything is bounded on the compact cuts; increasing orders here is **only** on the dominating ordinary integrals. Since \(L_k>\log2\), \(i^2\le(80k)^2\) on the true support. Equations (2)–(4) give
\[
 \limsup_X[1_{\rm high} H_0(x)\mathcal P_{I_k}^{\rm abs}]
 \ll k^2\int_{L_k}^{U_k} E^H(w)\,uK^H_{u/4}(1/2+u)\,dw
 \le \exp\{3U_k+O(k^{\gamma+2d}+\log k)\}.
\]
On the exceptional set \(H_0(x)\ge e^{\lambda D_k}=\exp(C\gamma k)\), proving (1). This does not control the sign of the retained sum or the low sharp Möbius terms of R97ℓ.

Reproducibility: cap_mass97.py checks the signs, marked split, one-time omission in the positive chain and the elementary constants on exact rational lists. A finite check is not used as a bound on the X-limit.
