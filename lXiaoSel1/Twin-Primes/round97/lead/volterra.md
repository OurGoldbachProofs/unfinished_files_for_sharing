# R97j · An all-order transfer law for the original high rows, with logarithmically widening test range

**Scope.** This concerns [R97i](tight.md)'s actual signed rows with the original [R97g](recursive.md) correction, not a new choice of sieve weights. We use the proved parts of R97i §§1–3, classical BV, Mertens, the elementary two-root upper sieve and the conditional square and Fourier-tent arguments of [R97-L9 §§3–4](../literature/sloping-square.md). There is no input of an asymptotic for shifted primes at a prescribed bounded number of factors. The new step is a Volterra equation for **all** primitive core orders together. No claim of priority or twin lower bound.

## 1. Statement on the true shifted-prime sample

Fix \(h=2\) or \(h=-2\) separately. As in R97i write
\[
 [f]=H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h) f(n),\quad
 H=\mathfrak S_2 X/L^2,\quad L=\log X,\quad
 \mathfrak S_2=2\prod_{p>2\ \text{prime}}(1-(p-1)^{-2}).
\]
Fix an integer \(k\ge3\) **before** sending X to infinity, \(D=X^{1/2-\delta}\), \(1000\log L/L\le\delta\to0\). Use exactly the signed parent rows \(R_d^{\rm hi}\) of R97i (1). Thus \(\mathcal H_t\) is the sum for all parents d with \(d/(d,U)=t\), where U is the product of the first \(k+1\) odd primes through \(P_k\). These are actual terms of \(-[1_{\Omega(n)\ge k+2}M_k]\) after expansion of its last-order coefficients, including every child arrow. The absolute value of a row here is taken **after** summation over n and all parents of that core.

For \(t>1\) write \(u=u_t=1/2-\log_X t,\ w=w_t=\log(1/(2u))\). For \(0\le a\le\infty\), denote \(a_*=\min(a,1)\), and set
\[
  P_i(a)=\sum_{\Omega(t)=i,\ w_t\le ak}\mathcal H_t,\qquad
  Q_i(a)=\sum_{\Omega(t)=i,\ w_t\le ak}|\mathcal H_t|.
\]
The range always uses only the cores present in R97i; \(P_i=Q_i=0\) for \(i\ge k\). For \(1\le R\le\log k\), we obtain with an absolute implied constant as k grows
\[
 \boxed{\quad
 \limsup_X\sup_{a\in[0,\infty]}
 \sum_{i\ge1} R^i\left\{
  \left|P_i(a)/k^i-\frac{8(-1)^{i-1}a_*^i}{i!}\right|
 +\left|Q_i(a)/k^i-\frac{8a_*^i}{i!}\right|\right\}
 \ll \frac{(1+R)^4 e^R}{\sqrt{k}} .\quad}                         \tag{1}
\]
In particular the signed transform of all nonempty cores, with weight \((z/k)^{\Omega(t)}\), equals
\[
      8(1-e^{-a_*z})+o(1),\qquad
 \text{its absolute price equals }\quad 8(e^{a_*|z|}-1)+o(1)        \tag{2}
\]
uniformly on \(|z|\le(1/2-\eta)\log k\), for each fixed \(0<\eta<1/2\), in the same iterated sense. The empty core has price \(o_X(1)\) at fixed k. The second assertion is a price over the cores, not the absolute cost inside each core.

In particular, retaining only the first m nonempty core orders **without attenuation**, for any fixed \(m\ge1\), gives
\[
             \sum_{i\le m} P_i(\infty)
        =(-1)^{m-1}\frac{8k^m}{m!}+O_m(k^{m-1/2})                     \tag{3}
\]
in limsup absolute error. These leading terms cannot be treated as bounded deductions when k is increased. Neither (1) nor (2) estimates the original full unattenuated value: that requires **\(z=k\)**, not a value in the disks of (2).

## 2. The continuum coefficient recursion

The next calculations concern deterministic coefficients, not a replacement for the true prime sample. For a vector \(x=(x_1,\ldots,x_i)\) of positive coordinates of sum \(\beta<1/2\), put \(x_S=\sum_{\ell\in S}x_\ell\) and
\[
 \mathcal W_A(y)=\left|\sum_{S\subseteq[j]}(-1)^{|S|}
                         (1-y_S/A)_+\right|^2
 \quad (y\text{ of length }j).
\]
At primitive t with \(i=\Omega(t)\le k-1\), \(x_\ell=\log_X p_\ell\) for the primes of t. On every fixed compact cut away from zero coordinates and zero slack, \(a_t^*(X)\) converges uniformly to
\[
 b_i(x)=g_i(x)-
 \sum_{\emptyset\ne E\subsetneq[i]}
          b_{|E|}(x_E^{\rm vec})
          \mathcal W_{(1/2-x_E)/4}(x_{E^c}^{\rm vec}),              \tag{4}
\]
where \(x_E^{\rm vec}\) lists the coordinates of E and
\[
  g_1(x)=4x_1(1-x_1),\qquad g_2(x)=8x_1x_2,\qquad g_i=0\ (i>2).
\]
This is R97g (6)–(7): all proper nonempty subcores have trigger 3, never present among the other primes of t, and \(g_i\) is the mixed Möbius difference of the quadratic. In particular nothing like an independence assumption on the divisors of an individual n enters (4).

Use the symmetric reciprocal slice measure
\[
 \int f\,d\mu_i^\beta
 =\frac1{i!}\int_{x_1+\cdots+x_{i-1}<\beta}
      f(x_1,\ldots,x_i)\,\frac1{x_i}\prod_{\ell<i}\frac{dx_\ell}{x_\ell},
 \quad x_i=\beta-\sum_{\ell<i}x_\ell,\quad x_\ell>0 .
\]
For \(u=e^{-w}/2,\ \beta=1/2-u\), write
\[
 A_i(w)=\int b_i\,d\mu_i^\beta,\qquad E_i(w)=\int |b_i|\,d\mu_i^\beta.
\]
We first record the required uniform kernel estimate. With \(0<t<1,\ j\ge1\), let
\[
 K_j(t)=\int\mathcal W_{1/4}\,d\mu_j^t.
\]
Then
\[
 K_1(t)=\min(1,4t)^2/t,\qquad
 \sup_{0<t<1}\sum_{j\ge1}(5/4)^{j-1} K_j(t)\ll1.                      \tag{5}
\]
We will also use, for \(0<u\le1/4,\ s=1/2+u,\ 3/4\le\rho\le5/4\),
\[
 \sum_{j\ge1}\rho^{j-1} \int \mathcal W_{u/4}\,d\mu_j^s
                     \ll u^{-\rho}.                                \tag{6}
\]
Here and below slices are in the positive orthant. For clarity, in (5) if \(t\le1/4\) all mixed differences of order \(\ge2\) vanish by linearity. For the rest, use precisely L9 (8)–(9): by symmetry \(1=\sum y_\ell/s\) changes the reciprocal slice into \(1/(s(j-1)!)\) times an integral over the first \(j-1\) coordinates without a reciprocal factor on the last. For any \(1/4\le s\le1,\ 0<A\le1/4\), the series of these integrals with \(\rho^{j-1}\) and weight \(\mathcal W_A\) is \(O(A^{-\rho})\). Indeed, initially cut \(y_\ell\ge\epsilon\), split subsets according to the presence of j, and use twice the sum of the two squares. Of the remaining coordinates only \(y_\ell\le A\) can enter a chosen subset. Complement those active entries in the second square to obtain two differences of the tent \(f(x)=(1-|x|)_+\), with centers 0 and \((s-\sum_{\rm inactive}y_\ell)/A\). Enlarge to independent boxes after squaring. The total inactive price is \(\le A^{-\rho}\). For either center the remaining exponential generating integral in \(y_\ell/A\) has the uniform two-frequency majorant of L9 §4
\[
 C\frac{(1+|v|)^{\rho-2}(1+|v'|)^{\rho-2}}{(1+|v-v'|)^\rho}.
\]
It is integrable uniformly in \(\rho\) by separating dyadic sizes and then the difference on comparable sizes. This proof uses only \(s\ge1/4\) and no lower bound on A. Let \(\epsilon\downarrow0\) monotonically. This gives both (5) and (6).

Put \(\kappa_j(r)=K_j(1-e^{-r})\) for \(r>0\). The integral effect of (4) is
\[
 \begin{split}
 A_i &= f_i-\sum_{j=1}^{i-1} A_{i-j}*\kappa_j,\\
 E_i &\le f_i+\sum_{j=1}^{i-1} E_{i-j}*\kappa_j,\\
 f_1(w)&=2(1+e^{-w}),\quad f_2(w)=2(1-e^{-w}),\quad f_i=0\ (i>2),
 \end{split}                                                       \tag{7}
\]
where convolution is over \([0,w]\). To verify, fix the j removed coordinates with total s. The remaining slack is \(u'=u+s\). Under \(y\mapsto y/u'\) the j-slice with its square has integral \(K_j(s/u')/u'\). With \(v=\log(1/(2u'))\), \(s/u'=1-e^{v-w}\) and \(ds/u'=-dv\). The \(\binom ij\) choices of removed coordinates split \(1/i!\) into the two slice factorials exactly. This proves (7) and inductively absolute convergence on compact w-intervals. The change of slack is essential: deleting one coordinate alters the square used on all remaining coordinates.

## 3. Solve the small-parameter equation, including the variation estimate

For a complex number \(\xi\), \(b=|\xi|\le1/2\), let \(A(w,\xi)=\sum_{i\ge1}\xi^i A_i(w)\), \(E(w,b)=\sum_{i\ge1} b^i E_i(w)\), and \(K(w,\xi)=\sum_{j\ge1}\xi^j\kappa_j(w)\). By (5) and the explicit \(K_1\),
\[
                 |K(w,\xi)-\xi|\le Cb(e^{-w}+b).                     \tag{8}
\]
Let \(f(w,\xi)=\xi f_1+\xi^2 f_2\). For real \(b\ge0\), let \(M=f(\cdot,b)+M*K(\cdot,b)\), by iteration. On every bounded w-interval the iterates converge absolutely by the \(w^m/m!\) convolution bound. They dominate E by (7), giving convergence of A and
\[
       A=f(\cdot,\xi)-A*K(\cdot,\xi),\qquad
               -A(w,-b)\ \le E(w,b)\ \le M(w,b).
\]
For b sufficiently small, with absolute constants on the full half-line,
\[
  E(w,b)\le M(w,b)\ll b e^{(b+Cb^2)w},\qquad
  \begin{cases}
 A(w,\xi)=2\xi e^{-\xi w}+O\big(b e^{-w}+b^2(1+bw)e^{(b+Cb^2)w}\big),\\
 M(w,b)=2b e^{bw}+O\big(b e^{-w}+b^2(1+bw)e^{(b+Cb^2)w}\big).
  \end{cases}                                                        \tag{9}
\]
Indeed (8) gives \(M^*(w)=\sup_{v\le w}M(v,b)\le Cb+(b+Cb^2)\int_0^w M^*(v)\,dv+Cb M^*(w)\); absorb the last term and use the integral form of Gronwall's inequality. To compare A to the solution for the constant input \(2\xi\) and kernel \(\xi\), the absolute error N satisfies
\[
 N(w)\le Cb e^{-w}+Cb^2 e^{(b+Cb^2)w}+b\int_0^w N(v)\,dv .
\]
Here the convolution with the decaying part of (8) costs \(O(b^2 e^{(b+Cb^2)w})\), and the constant remainder costs \(O(b^3\int_0^w e^{(b+Cb^2)v}dv)\). Iteration adds the convolution of the displayed inhomogeneous bound with \(b e^{bw}\), giving (9). The positive equation is identical with the opposite sign. By squeezing, the estimate for M holds also for E with the same error. In particular (7)–(9) control the sum of the absolute deterministic charges; a signed formal power series alone would not suffice.

## 4. Match the true measure on the bulk and pay both order tails

From now on take \(Y=P_k\) in R97i (3) and keep its \(R_t\). The following weighted total-variation bound is the actual prime estimate used here. Let
\[
    G_t=[1_{t\mid n,\ 3\nmid n}W_t(n/t)]\ge R_t,\qquad u_k=e^{-k}/2 .
\]
For \(1\le R\le \log k+1,\ b=R/k\),
\[
 \limsup_X\sum_{i=1}^{k-1} b^i\sum_{\Omega(t)=i}|a_t^*(X)|\,
          |R_t-1_{\{w_t\le k\}}G_t|
                   \ll (1+R)^3 e^R/\sqrt k.                         \tag{10}
\]
Implicit constants in (10) are absolute. As throughout, remainders tending to zero as X grows at fixed k need not do so uniformly in k.

**Full price on \(w_t\le k\).** On this window, at fixed k, \(u\ge u_k\). The square omits \(2,3\) and primes of t; its radius is \(Z_t=X^{u/4}\). By R97g (7) and its BV proof, in total absolute error \(o_X(1)\) after multiplication by \(|a_t^*(X)|\) and summation,
\[
    G_t\ \sim\ \frac{L}{2\mathfrak S_2\phi(t) S_t}
       \ \sim\ \frac4{u\phi(t)}\prod_{p\mid t}\frac{p-1}{p-2}.        \tag{11}
\]
The notation here denotes replacements under the stated norm, **not** a relative estimate for each t. The first \(1/2\) is the 3-avoidance probability. The model normalizer \(S_t\) has leading coefficient \((2\mathfrak S_2)^{-1}\prod_{p\mid t}(p-2)/(p-1)\) multiplying \(\log Z_t\), so there is no extra factor of two. No \((1-\log_X t)^{-1}\) is present. The prime progression moduli have size \(\le3tZ_t^2\le3X^{1/2-u_k/2}\); each modulus has at most \(O(\tau^3)\) preimages as in R97g. This is sufficient even after taking signs separately at every t. The uniform relative model remainders \(O_k(1/L)\) are summable: \(\sum_t|a_t^*(X)|/\phi(t)\ll_k1\) on this window by R97g (9) applied to all the primes of t, none \(\le P_k\). The portion with any \(\log_Xp<\epsilon\) in t tends to zero uniformly in limsup at fixed k as \(\epsilon\downarrow0\), by the same geometric-mean bound. Thus by (4), (11), Mertens and the reciprocal slice formula, for each fixed \(1\le i<k\), uniformly in \(0\le d\le k\),
\[
 \begin{split}
 \sum_{\Omega(t)=i,\ w_t\le d} a_t^*(X) G_t &\longrightarrow4\int_0^d A_i(w)\,dw,\\
 \sum_{\Omega(t)=i,\ w_t\le d} |a_t^*(X)| G_t &\longrightarrow4\int_0^d E_i(w)\,dw.       \tag{12}
 \end{split}
\]
Indeed \(d\beta/u=dw\). On compact cuts the limiting densities on the w-axis have no atoms; taking a finite partition of small absolute mass and then exhausting gives the stated uniformity. For \(w_t\le\log 2\), (12) and (9) already give \(O(b)\) for the total in (10) there.

**Compact passage for the remainder.** We detail why the restriction to fixed-order integrals costs no unknown prime input. On the above window take all t-primes \(>X^\epsilon\), with \(0<\epsilon<u_k/4\), and discard \(m=n/t\) having a prime \(\ell\le X^\epsilon\) (the prime 3 already excluded). This costs \(O_k(\epsilon)\) in the limsup of the weighted absolute price. Apply the conditional Gram computation of L9 (7) to the square on primes not dividing \(6t\). In the independent divisibility model \(I_\ell\) of mean \(1/(\ell-1)\), the square root is \(S_t^{-1}\sum_{j\le Z_t}\prod_{p\mid j}(-V_p)\) over its allowed squarefree j, with \(V_p=(I_p-1/(p-1))/(1-1/(p-1))\). At \(I_\ell=1\) the j and \(j\ell\) terms cancel if \(\ell\nmid j,\ j\le Z_t/\ell\). Orthogonality gives
\[
 \mathbb E(I_\ell W_t)
 \le\frac{S_t(Z_t)-S_t(Z_t/\ell)}{(\ell-1)S_t(Z_t)^2}
 \ll_k\frac{\log\ell}{(\ell-1)L^2}.
\]
Here \(S_t(y)\) denotes the same sum with radius y. The corresponding lcm moduli with \(\ell\) added stay below \(3X^{1/2-u_k/4}\), still a fixed power margin for fixed k. The extra choice costs at most a divisor factor in BV; for \(\tau^4\) use the same argument as R97h §2, taking an arbitrarily large fixed logarithmic saving. Sum over \(\ell\) and apply the preceding bound on \(\sum_t |a_t^*|/\phi(t)\). This proves the claimed cost. Repetitions above \(X^\epsilon\) are negligible by integer counting, since on the cut all orders are bounded. For \(w_t>k\) only \(R_t\) is needed, and R97i (5) permits the corresponding reductions to compact slack and all factors \(>X^\epsilon\) at each fixed k.

**Prime upper estimate.** On those compact cuts, write \(n=t m\), \(j=\Omega(m)\ge1\). For \(\log 2\le w_t\) one has \(\beta\ge1/4\). For the loss \(G_t-R_t\) when \(w_t\le k\), the retained incidence can now be bounded by \(j\ge k+1-i\): orders at most k occur identically in both. Only \(j\le k+1-i\) are needed for \(R_t\) on \(w_t>k\). This treats the entire order \(k+1\) as potentially exceptional in either direction; it makes no independence assumption on the maximum prime in that layer.

On any of these regions the price for order i,j with absolute outer coefficient is at most, in limsup, an **absolute constant** times
\[
       i^2\int E_i(w)
               \left(\int \mathcal W_{u/4}(y)\,d\mu_j^{1/2+u}(y)\right)
                    u\,dw .                                           \tag{13}
\]
To check the constant, choose the largest prime q of t, of exponent \(\ge1/(4i)\). Fix the other t-factors (product \(t'\)) and all the m-factors. Apply the two-root upper sieve to \(q,t'mq+h\) in the dyad of length \(X/(t'm)\), exactly as in L8 §1. Its log is at least \(L/(4i)-\log 2\); the exceptional local product is \(1+o_\epsilon(1)\) uniformly on the compact cut. The normalized cost is therefore \(O(i^2/(t'm))\), with absolute constant for X sufficiently large at the fixed cut. The q coordinate can be replaced, in the limiting continuous upper weights, by \(1-\log_X(t'm)\) with \(O(1/L)\) displacement. Use the supremum on that shrinking interval before the reciprocal-prime limit and drop vanishing boundary strips. R97g (7) identifies the limiting square since all complementary primes are distinct and avoid \(6t\).

The \(i-1\) other t-coordinates have the unordered factor \(1/(i-1)!\), and the j complementary ones \(1/j!\). Slice the latter at total \(s=1/2+u\); then \(ds=du\) and \(|du|=u\,dw\). At each u the former coordinates determine the missing largest coordinate \(x_i=1/2-u-\sum_{\ell<i}x_\ell\). Its integration factor is 1 rather than \(1/x_i\); insert \(1/x_i\ge1\) for an upper bound. Keeping \(x_i\) largest, symmetry now gives precisely \(d\mu_i^\beta\): the largest restriction contributes \(1/i\). This proves (13) without an order-dependent exponential factor. The compact reductions are made at fixed k, with fixed cutoffs, before use of the uniform integral bounds; we may enlarge all nonnegative integrals to the open simplices.

For the window loss use \(\rho=1+1/\sqrt k\), for the outside part \(\rho=1-1/\sqrt k\); take k sufficiently large. In both cases \(1\le \rho^{j-1-(k-i)}\) on the needed orders. By (6) and (13), the two contributions to (10) are bounded by absolute multiples of
\[
  \rho^{-k}\int_{\mathcal I} e^{(\rho-1)w}
       \sum_{i=1}^{k-1}i^2(\rho b)^i E_i(w)\,dw,
 \quad\mathcal I=[\log 2,k]\ \text{or}\ [k,\infty),                  \tag{14}
\]
respectively. Use \(i^2\le C(1+R)^2(1+1/(1+R))^i\) and apply (9) with \(b'=\rho b(1+1/(1+R))\). Then \(k(b'+Cb'^2)\le R+O(1)\) uniformly for \(1\le R\le\log k+1\). The prefactor \(\rho^{-k}e^{(\rho-1)k}\) is bounded. The last integral after removing its exponential value at k costs \(O(\sqrt{k})\): in the outside integral \(b'+Cb'^2<1/(2\sqrt k)\), in the inside integral the slope is at least \(1/\sqrt k\). The remaining multiplier is \(O((1+R)^2 b'e^R)\). This proves (10).

## 5. Recover the full order sequence

For \(|z|\le R\le\log k+1\) compare the two polynomials with coefficients \(P_i(a)/k^i,Q_i(a)/k^i\) to
\[
     4\int_0^{a_*k} A(w,z/k)\,dw,\qquad
     4\int_0^{a_*k}\sum_{i\ge1}(z/k)^i E_i(w)\,dw .
\]
The limsup of each uniform error is \(O((1+R)^3 e^R/\sqrt k)\) by R97i (3), (10) and (12). The formal orders \(i\ge k\) added here cost \(O(2^{-k} e^{2R+O(1)})\) by (9) at \(2R/k\), on \(0\le w\le k\). Integrating (9) shows that the first integral is \(8(1-e^{-a_*z})+O((1+R)^2e^R/k)\).

For the second integral one can use the real bounds without a complex majorant for the error term. Indeed
\[
    \sum_{i\ge1}(R/k)^i\left(E_i(w)-(-1)^{i-1}A_i(w)\right)
                     =E(w,R/k)+A(w,-R/k)\ge0
\]
has **nonnegative summands** and has integral \(O((1+R)^2e^R/k)\) by (9). Thus the second integral differs by at most this order of error from the negative of the first at \(-z\); it is \(8(e^{a_*z}-1)\) to that accuracy. Apply Cauchy's coefficient estimate on the circle \(R+1\), and sum the resulting geometric series with ratio \(R/(R+1)\), to obtain (1).

This is a genuine signed estimate after preserving the finite-order complements of the **same** high rows. For instance, for \(a=\infty,\ z=(1/2-\eta)\log k\) the signed answer tends to 8 although its total absolute price is \(8(k^{1/2-\eta}-1)+o(1)\). For \(|z|=k\) the proof has no small kernel parameter and neither order-tail comparison in (14) gives the required control. Matching the original twin-prime test still requires an unattenuated bound and the separate low-order sharp terms. Inferring either from an analytic continuation of the limiting function in (2) would be invalid.

**Small fixed-order addendum (independent of (1)).** By the same proof as R97i (9), the [R97r-H](../repository/outer.md) outer shoulder \(1/4\le\beta<.302\) gives an additional \(213925816490111\cdot10^{-16}\) in the favorable direction for the full two-prime-core price at every fixed \(k\ge4\). Indeed \(b\ge0\) there; on the witnessed compact cells the rough \(P\) or \(P_2\) cofactor has \(\Omega(n)\le4\le k\), \(W_t=1\) since \(.17(1-\beta)>u/4\), and all primes exceed \(P_k\) eventually. Only the integrated test is needed. Thus the full two-prime-core upper limit is \(<- .25548294\); the directed arithmetic is checked in [tight97.py](tight97.py). This is **not** to be added to the k=3 partial-arrow price.
