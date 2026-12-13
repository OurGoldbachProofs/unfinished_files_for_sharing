# R14 · Joint total variation in both complete small-prime parts of the central weights

**Paper result for review.** The heavy/light split is not needed here. The observation is that if **both endpoints have a small prime**, no one-prime term survives on that intersection. Thus one can use the power-saving double-modulus estimate without spending the distribution level for primes in progressions. This is an intersection, **not** a union. It does not apply the 03 signed estimate to a coefficient outside its contract.

## 1. Statement

Use [central-odd, §§1–4](../../round13/lead/central-odd.md) and [central-odd-rough, §§2–4](../../round13/lead/central-odd-rough.md), with \(L=\log X,\ H=\mathfrak S X/L^2,\ m\in (X,2X]\) odd, \(n=m+2\), and a fixed smooth compactly supported \(V(m/X)\) as there. Let
\[
 A(j)=\mu^2(j)\sum_{d\mid j}\mu(d)W_X(\log(d/\sqrt j)),
 \qquad s_z(j)=\prod_{p\le z}p^{v_p(j)} .
\]
On each side independently \(W_X(t)=W(L^\eta t)\) for a fixed smooth central cutoff W of R13 and **any** fixed \(\eta\ge0\), or even \(W_X(t)=1_{t<0}\) just in the intersection result. The two weights are denoted by A and A'. For fixed \(0<\gamma,\gamma'<1\), let \(z=\exp(L^\gamma),\ z'=\exp(L^{\gamma'})\). Then
\[
 \boxed{
 \sum_{u,v\ge1}
   \left|\sum_{\substack{m\ {\rm odd},\ X<m\le 2X\\
                      s_z(m)=u,\ s_{z'}(n)=v}}
         V(m/X)A(m)A'(n)\right|\ll_{D} X L^{-D}
      \quad\text{for every fixed }D>0.}                       \tag{AA}
\]
Constants depend on the fixed parameters, including D. **For the hard cutoff** the smoothing exponent below is chosen as a function of D. The absolute values are taken **after** summing over each pair of labels; arbitrary joint bounded phases in u,v follow. It is not an absolute sum over the integers m.

In (AA), restricting to \(u,v>1\), neither endpoint can be prime for large X. Therefore the same bound holds on exactly these cells with A and A' replaced by \(P-A,\ P-A'\), where P is the prime indicator. In contrast, using \(u=1\) or \(v=1\) with these residuals can introduce a prime term; (AA) alone does not bound those cells.

## 2. Truncating the labels and recovering the modulus

Take \(K=\lceil M\log L\rceil\) for a sufficiently large constant \(M=M(D)\), and let \(\mathcal U_z\) be the squarefree odd integers supported on primes at most z, with at most K factors, including 1. Each is \(\le z^K=X^{o(1)}\), and so is the **number** of possible labels. Treat the second parameter analogously. For \(u\in\mathcal U_z\) define
\[
 \widetilde A_u(j)
 =1_{u\mid j}\sum_{\substack{r\in\mathcal U_z\\r\mid j/u}}\mu(r)
    \sum_{a\mid u}\mu(a)
    \sum_{\substack{d\mid j/u\\P^-(d)>z}}\mu(d)
          W_X(\log(ad/\sqrt j)),
\]
and zero for other u. Here \(P^-(1)=\infty\). The **outer** sum on r multiplies the other two sums; there is no restriction \((r,u)=1\). If there are at most K distinct small primes in j, inclusion-exclusion in \(j/u\) is exact. Therefore the vector is exactly \(1_{s_z(j)=u}A(j)\), except possibly when a prime **above** z occurs squared. In particular repeated small primes force zero in every retained component, matching \(\mu^2(j)=0\).

The union of the exceptional sets on either side has size
\[
 \ll X\bigl[z^{-1}+(z')^{-1}+
               2(2\log L)^{K+1}/(K+1)!\bigr],
\]
using a square union bound and a union bound over \(K+1\) distinct small prime divisors. Increase M to obtain \(O_D(XL^{-2D-70000})\). Pointwise \(\sum_u|\widetilde A_u(j)|\le\tau(j)^4\) by counting the four divisors u,r,a,d; the original vector is bounded by \(\tau(j)\). Two Cauchy inequalities, \(\tau^{16}\le\tau_{65536}\), and elementary divisor summation bound the error in **total variation** by
\[
 O\bigl((X L^{-2D-70000})^{1/2}(XL^{65535})^{1/2}\bigr)\ll XL^{-D-1}.
\]

For each u one can now write \(\widetilde A_u(j)=\sum_{k\mid j}a_{k,u}(j)\), with \(k=u r d\). This is ordinary multiplication, including factors shared by u and r; d is coprime to r and u. With u and k fixed, r and d are unique when present. The coefficient is
\[
 a_{k,u}(j)=\mu(r)\mu(d)\sum_{a\mid u}\mu(a)W_X(\log(ad/\sqrt j)).
\]
Nonzero moduli are odd, \(k\le C_W\sqrt X z^{2K}=X^{1/2+o(1)}\), and for smooth W the b-th logarithmic derivative in j is bounded by \(O_b(2^K L^{b\eta})=L^{O_b(1)}\). There is no requirement that k be squarefree.

## 3. The simultaneous zero frequency

For every fixed N, uniformly in \(t_0\le X^3,\ X\le j\le3X\),
\[
 \sum_u\left|\sum_{(k,t_0)=1}a_{k,u}(j)/k\right|\ll_N L^{-N},
 \qquad \sum_u\sum_k |a_{k,u}(j)|/k\ll L^{O(1)}.              \tag{Z}
\]
In particular the number of u must **not** be charged against a mere log saving. To prove this, fix u,r,a and remove inadmissible \((ur,t_0)>1\). The remaining d sum has \((d,t_0)=1,\ P^-(d)>z\). Factor the Dirichlet series of this restricted \(\mu(d)/d\) as
\[
 \zeta(1+s)^{-1}\sum_t b(t)t^{-s},
 \qquad \sum_t b(t)t^{-s}=\prod_{p\le z\ {\rm or}\ p\mid t_0}(1-p^{-1-s})^{-1}.
\]
The correction has moment \(\sum |b(t)|t^{1/\log z}\ll L^{O(1)}\) by Mertens, since \(p^{1/\log z}\le e\) for \(p\le z\) and the large primes of \(t_0\) contribute \(e^{O(L/z)}\). Hence \(t>X^{1/8}\) costs \(L^{O(1)}\exp(-L^{1-\gamma}/8)\), smaller than any fixed inverse log power. For the rest, the transition is at \(\sqrt j/(at)\ge X^{3/8-o(1)}\), so partial summation of the Möbius PNT for \(\sum\mu(v)/v\) against the monotone cutoff gives arbitrary log savings uniformly. Its variation is one. The independent outer cost is bounded by
\[
 \sum_{u\in\mathcal U_z}\frac{\tau(u)}u
 \sum_{r\in\mathcal U_z}\frac1r
 \le\prod_{p\le z}(1+2/p)(1+1/p)\ll L^{O(1)} .
\]
Using the harmonic sum instead of PNT proves the second estimate in (Z).

For each u,v the zero mode from odd CRT and Poisson summation is
\[
 \frac X2\int V(x)\sum_{(k,l)=1}
    \frac{a_{k,u}(Xx)a'_{l,v}(Xx+2)}{kl}\,dx .
\]
Use the triangle inequality first on l and v, and the **first** estimate (Z) for the sum of moduli of the u sums with \(t_0=l\); the second estimate (Z) handles l,v. This proves the claimed total-variation saving at zero frequency.

## 4. Nonzero frequencies and the sharp limit

For each fixed u,v the [R13 §4 argument](../../round13/lead/central-odd.md) applies with both moduli \(X^{1/2+o(1)}\). To spell out the scope: \(m=kb,\ n=m+2\), oddness gives \(b\equiv l-2\overline k\bmod 2l\). Separate the two smooth coefficients in \(x=m/X\) by independent Fourier series with a fixed compact cutoff. The decay with respect to each Fourier frequency can pay any required fixed number of derivatives at cost \(L^{O(1)}\). On \(k\asymp M_1,l\asymp M_2\) the nonzero Poisson phase is \((-1)^h e(-h\bar k/l)\). Its weight is \(Y\widehat V_{\rm sep}(hY),\ Y=X/(2kl)\); the weight and its first partial logarithmic derivatives (including the mixed derivative) sum absolutely over h at \(L^{O(1)}\) cost after the Fourier coefficients. One may discard \(M_1 M_2<X^{.99}\) or \(|h|>X^{.02}\) by rapid decay. For the rest [Bettin–Chandee, Thm 1 (1.2)](https://arxiv.org/pdf/1502.00769#page=2) with third variable 1, parameter \(-h\), and two-dimensional partial summation gives
\[
 \ll_\epsilon X^{o(1)+\epsilon}
   \left((M_1M_2)^{17/20}(M_1+M_2)^{1/4}
       +(M_1M_2)^{7/8}(M_1+M_2)^{1/8}\right)
 \ll_\epsilon X^{.975+\epsilon+o(1)} .
\]
There are \(X^{o(1)}\) pairs of labels, so the fixed power saving survives summation of absolute values. This proves (AA) for smooth profiles.

For a hard cutoff choose an auxiliary smooth profile of width \(O(L^{-E})\) with fixed \(E>2D+50\). A discrepancy forces a divisor \(d\asymp\sqrt X\) of j with \(|\log(d/\sqrt j)|\ll L^{-E}\); writing \(j=de\) gives \(|d-e|\ll\sqrt X L^{-E}\). Thus at most \(O(XL^{-E}+\sqrt X)\) integers are affected. The original and smoothed weights are each \(\le\tau(j)\) and each integer goes to only one true label. Cauchy and the fourth divisor moment bound the total error by \(O((XL^{-E}+\sqrt X)^{1/2}(XL^{15})^{1/2})\), as required. This does **not** replace the smooth cutoff by a hard one in the R13 one-prime estimates.

## 5. Consequence for the unpaid region

At **the same two cutoffs** as [the central rough reduction](../../round13/lead/central-odd-rough.md), one may remove all composites with both \(P^-(m)\le\exp(L^\gamma)\) and \(P^-(m+2)\le\exp(L^{\gamma'})\) for arbitrary fixed \(\gamma,\gamma'<1\). Restrictions on the two complete small parts, including earlier lower thresholds, are allowed because they select cells. For the bad intersection each signed cell contains no prime endpoint. Outside that intersection **at least one** endpoint has all prime factors above its indicated threshold; it does not follow that both do. The single-hit and fixed-power cases remain distinct. Moreover, positivity has not been proved: this is a signed deletion.
