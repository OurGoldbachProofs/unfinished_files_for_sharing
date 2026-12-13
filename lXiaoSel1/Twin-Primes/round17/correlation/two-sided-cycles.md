# R17 · Exact zero twins and saturated parity at selection levels tending to one

**Scope: continuous projection test, not an arithmetic impossibility theorem.** We work with the log-partition measure in [R13, §§1–2](../../round13/red/cycle-witness.md), not a measure on the integers. We obtain an exactly empty twin atom while retaining every one-sided full-configuration versus bounded-selection statistic through the stated level **in both orientations simultaneously**. On the .265 rough conditional shell the parity average tends to +1, including with this extra information. Genuine prime support, residues not modeled by part sizes, and tests of two large unselected complements are not asserted to be present. This is not an upper bound for a prime sum.

## 1. A projection to test

For \(0<\sigma<1\) let \(P=P_\sigma\) on unordered partitions \(U=(u_1,\ldots,u_k)\), \(u_i\ge\sigma,\ \sum u_i=1\), have k-part integral on symmetric functions
\[
 \frac1{k!}\int F(u)\frac{du_1\cdots du_{k-1}}{u_1\cdots u_k}.
\]
The prime atom \(\mathfrak p=(1)\) has mass one. Write \(\lambda(U)=(-1)^k\). For all sufficiently small \(\sigma\) put
\[
 t=\log(1/\sigma),\qquad 1000\,\frac{\log t}{t}\le\delta\le1,\qquad \theta=1-\delta .
\]
We construct a positive measure \(\nu\) with the same total and marginals as \(P\otimes P\), giving **exactly** its integral for every function of the form
\[
  \Phi(U,V)=
  \sum_{\substack{I\subseteq\{1,\ldots,k(U)\}\\\sum_{i\in I}u_i\le\theta}}
            f((u_i)_{i\in I},\,V)                                      \tag{1}
\]
and with the arguments interchanged. Here f is any bounded measurable kernel symmetric in the selected parts, with no access to the unselected parts on that axis. It can use all of V and may vary with \(\sigma\). Empty selections are allowed. Linear combinations are allowed; products on one axis must respect the **union** budget. Nevertheless
\[
 \nu(\{\mathfrak p\}\times\{\mathfrak p\})=0
\]
for each such \(\sigma,\delta\), not merely in a limit. The separation \(\delta\) can be any fixed positive constant or can tend to zero in the indicated range. The numerical factor 1000 is for convenience and the assertion is asymptotic.

We seek a signed density \(g\) such that \(|g|\le1,\ g(\mathfrak p)=-1\), annihilating the single-axis selection sums in (1), and with \(g(U)\to\lambda(U)\) uniformly on every fixed rough subregion \(\min u_i>a>0\). Set
\[
                  d\nu=(1-g(U)g(V))\,dP(U)dP(V).                    \tag{2}
\]
All projection identities and the zero atom then follow by integration in the selected axis. The difficulty is the exact norm constraint together with exact normalization at \(\mathfrak p\).

## 2. Fast cycles; what normalization would cost

Recall the elementary signed-cycle cancellation. For any fixed list of N atoms \(x_i\in[\sigma,\delta)\) totaling 1, give a uniform permutation the sign \((-1)^{\#\text{cycles}}\) and merge each cycle to a part. For a specified set of selected cycles of total mass \(\le1-\delta\), the remaining atoms have mass at least \(\delta\) and therefore number at least two. On them a transposition reverses the cycle sign. This works for **any signed weight on the original atom vector independent of the permutation**, summing over N as well.

Take \(N=\lceil 2t/\delta\rceil\). Use the fast kernel of [R13, §2](../../round13/red/cycle-witness.md): choose a uniform simplex vector of N atoms, keep the stated range without renormalization and use the multiplier N. Its density is \(\lambda(U)A(U)\), \(0\le A\le1\). To recall the calculation, conditional on group sizes U, draw multinomial counts with N trials and probabilities \(u_i\), reject if any count is zero, otherwise split each \(u_i\) uniformly into that many atoms and require all to lie in the range. A is the success probability: at ordered counts \(n_i\ge1\) the cycle factor \(1/(k!\prod n_i)\), the simplex density \((N-1)!\prod u_i^{n_i-1}/(n_i-1)!\), and N give, after division by the P density, precisely the multinomial mass. Hence, writing \(z=A(\mathfrak p)\),
\[
  1-z\le E,\qquad
  \max_i(1-u_i)^N\le 1-A(U)\le E+\sum_i(1-u_i)^N,\quad
  E=N(N-1)\sigma+N(1-\delta)^{N-1}.                              \tag{3}
\]
The empty-bin events give the displayed lower bound. Conditional on an occupied group, the loss below \(\sigma\) is at most \(n_i(n_i-1)\sigma/u_i\); the upper loss when \(u_i\ge\delta\) is at most \(n_i(1-\delta/u_i)^{n_i-1}\). Averaging and summing gives (3), with the deterministic singleton treated at equality by \(0^0=1\). Here \(E=O(t^4 e^{-t})\) uniformly. This fast measure alone in (2) would yield a vanishing atom of size \(1-z^2\), but division by z is not justified by \(A\le1\).

## 3. A second, signed atom distribution with a larger split density

Put \(B=t/100\) (not a twin count). For \(x>0\) set
\[
 w_0(x)=B(2-Bx)e^{-Bx},\qquad
 w(x)=w_0(x)1_{\sigma\le x<\delta},\qquad
 a(u)=u\sum_{j\ge1}\frac{w^{*j}(u)}j .
\]
Here * denotes additive convolution on the positive half-line; \(w^{*1}=w\) with the indicated endpoint values. On \([0,1]\) this is a finite sum for w. Our second measure has density \(\lambda(U)C(U)\) where
\[
                         C(U)=\prod_{i=1}^k a(u_i).                \tag{4}
\]
Indeed for each n take the **unnormalized signed** simplex density \(\prod_{i=1}^n w(x_i)\,dx_1\cdots dx_{n-1}\) at total 1, take the uniform permutation with its cycle sign, and sum these signed measures over n. No additional n or factorial multiplier is used. At ordered cycle lengths \(n_1,\ldots,n_k\), the factor before the sign is \(1/(k!\prod n_i)\); integration within each group gives \(w^{*n_i}(u_i)\) with the usual simplex volume convention. Dividing by the P density and summing over the positive counts gives (4). This includes \(k=1\). The cancellation at (1) is exact by §2, even though w changes sign.

We need the following **uniform**, not merely integrated, estimate:
\[
             \sup_{0<u\le1}|a(u)-2(1-e^{-Bu})|=o(1).             \tag{5}
\]
Work in the convolution algebra of finite signed measures on \([0,1]\), discarding sums beyond 1, with identity \(\delta_0\) and total variation norm. For the uncut kernel the convolution inverse \(R_0\) of \(\delta_0-w_0\,dx\) is
\[
 R_0=\delta_0+(2B+B^2x)\,dx.
\]
Indeed the Laplace transform on the full half-line satisfies \(1-\widehat w_0(s)=s^2/(s+B)^2\) for \(s>0\); restriction back to \([0,1]\) preserves the identity. With \(b_0(x)=xw_0(x)\), \(R_0*b_0(u)=2(1-e^{-Bu})\), either by integration or by \(-\widehat w'_0/(1-\widehat w_0)=2B/(s(s+B))\) and continuity. In particular \(\|R_0\|\ll B^2\). For \(b(x)=xw(x)\),
\[
 \|w-w_0\|_1+\|b-b_0\|_\infty
 \ll B\sigma+(1+B\delta)^2 e^{-B\delta}=o(B^{-2}),              \tag{6}
\]
by direct integration and the pointwise tails, since \(B\delta\ge10\log t\). The sup norm includes the endpoints. The geometric inverse of \(\delta_0-R_0*((w-w_0)\,dx)\) thus shows that \(R=(\delta_0-w\,dx)^{-1}\) has norm \(O(B^2)\). Since w vanishes below \(\sigma\), R is also the finite geometric convolution sum on this interval. By symmetry \(b*w^{*(j-1)}(u)=u w^{*j}(u)/j\), so \(a=R*b\). With \(a_0=R_0*b_0\) we get
\[
              a-a_0=R*(b-b_0+(w-w_0)*a_0).
\]
This holds pointwise using the displayed versions (the only point mass in R is the identity). It proves (5) by (6).

In particular for all sufficiently large t,
\[
 \begin{aligned}
 &|a(u)|\le 2.05,\quad |a(u)|<1\quad(0<u\le1/(4B)),\\
 &a(u)>1.65\quad(u\ge2/B,\ u\le 1),\qquad
 |C(U)|\le 3^{4B}.
 \end{aligned}                                                    \tag{7}
\]
The first bound applies throughout \((0,1]\); at most \(4B\) parts can be larger than \(1/(4B)\). Let \(c=C(\mathfrak p)=a(1)\). Away from \(\mathfrak p\), if every part is \(\ge2/B\), then \(C(U)-c\ge1.65^2-2.05>.6\).

## 4. Exact normalization, uniform rough parity, and the .265 test

Set
\[
 \varepsilon=\sqrt{\sigma}=e^{-t/2},\qquad
 g(U)=\lambda(U)\frac{A(U)-\varepsilon C(U)}{z-\varepsilon c}.       \tag{8}
\]
The denominator tends to 1; (8) gives \(-1\) at the prime atom and annuls (1) by linearity. Everywhere the numerator without \(\lambda\) is at least \(-\varepsilon 3^{4B}=o(1)\), giving one side of the norm bound. For the other side consider a nonatom:

* If \(\min u_i\ge 2/B\), then \(A-z\le E=o(\varepsilon)\) while \(C-c>.6\).
* If some part \(u<2/B\), (3) gives \(1-A\ge(1-u)^N\ge\exp(-4N/B)=\exp(-o(t))\). Indeed \(N/B=O(1/\delta)=O(t/\log t)\), uniformly. This dominates \(E+\varepsilon(3^{4B}+2.05)\), which is \(O(\exp(-.45t))\).

Both give \(A-\varepsilon C\le z-\varepsilon c\), as required. For fixed \(a_*>0\), every \(U\) of minimum part \(>a_*\) has
\[
 \left|g(U)-\lambda(U)\right|
 \ll E + a_*^{-1}(1-a_*)^N + \varepsilon(3^{4B}+2.05)=o(1).
\]
In particular \(\nu\) restricted to one prime and a fixed rough shell in the other variable has limiting density \(1+\lambda\) relative to P. For \(a_*=.265=53/200\) there are at most three parts. The one-part mass is exactly zero in this restriction; the three-part mass is \(o(1)\), since the three-part simplex is compact away from zero with bounded P-mass. The two-part mass is
\[
               (2+o(1))\int_{.265}^{1/2}\frac{du}{u(1-u)}
                 =2\log(147/53)+o(1)=2.040281346\ldots+o(1).
\]
The signed and unsigned totals therefore both tend to \(2\log(147/53)\) and their ratio tends to 1, in **either orientation**. This agrees with the single-orientation arithmetic comparison in [R15](../../round15/correlation/saturation-265.md), without claiming their hypotheses or supports coincide. For context, [R16](../../round16/repository/fourth-mark.md) needs a positive exclusion of such saturation for the actual primes; it gives a sufficient upper ratio .264, not a proof of it.

The construction explains why even an exact limiting law for very long selections in the two coordinates would not by itself supply that exclusion. For instance, with any fixed power gap \(\delta>0\), a linear argument based only on these normalized factor projections, nonnegativity and local simplex mass cannot force any fixed gap below 1. This does **not** cover importing arithmetic data that depend on the unselected complement, nonlinear operations exposing unions larger than the level, or an estimate on genuinely growing short scales beyond the model.
