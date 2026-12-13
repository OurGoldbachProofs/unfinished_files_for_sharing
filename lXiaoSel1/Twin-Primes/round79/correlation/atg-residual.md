# R79c | ATG pass 2: peel a genuine main term; quantify what the diagonal still costs

**Scope.** This follows [pass 1](../../round78/correlation/atg-fiber.md). The affine fold there supplies exact bookkeeping, not analytic cancellation. Here the extra inputs that actually control off-diagonal terms are CRT, Bombieri–Vinogradov (BV), and the multiplicative large sieve. §§1–3 remove an explicit main term and calculate the two residual norms on the original fixed gap. §§4–5 test just one true integer band with a Liouville weight. No passage from a finite-field theorem, no averaged displacement, no inference of twins.

Write \(X<n\le2X,\ L=\log X,\ H=\mathfrak S_2 X/L^2,\ \mathfrak S_2=2\prod_{p>2}(1-(p-1)^{-2})\), and \([g,k]=H^{-1}\sum_n g(n)k(n+2)\), bilinear and **not** symmetrized. The same calculations work with \(-2\), separately. In §§1–3 take \(a=.2\) or \(.170\), \(z=X^a,\ Y=1_{P^->z}\), and a bounded fixed function \(g(n)=Y(n)g_{\Omega(n)}\). Use g also for its list of layer coefficients. Let \(m_g=\lim (L/X)\sum g(n)\). P denotes the prime indicator, and \(C=Y-P\) on the dyad. At .2 the fifth layer has negligible mass and may be given coefficient zero, as in [R77](../../round77/lead/fifth.md). A fixed shift of dyad endpoints changes no limit below.

## 1. A controlled off-diagonal calculation

For \(D=X^{1/2}L^{-B}\), take B fixed sufficiently large for the finite applications of BV below. All q in the projectors are **odd and squarefree**, including 1. Put
\[
 K_q(n)=\mu(q)c_q(n)=\sum_{d\mid(q,n)}\mu(d)d,\qquad
 b_g(q)=\frac L X\sum_n g(n)K_q(n),\qquad
 P_g(n)=\frac2L 1_{2\nmid n}\sum_{q\le D}\frac{b_g(q)K_q(n)}{\varphi(q)},
 \qquad g^\circ=g-P_g .
\]
Here \(c_q\) is the Ramanujan sum. These are asymptotic projectors; no exact finite-interval orthogonality is assumed. The coefficients \(b_g\) are uniformly bounded: in the d sum surviving divisors of q have at most two primes, all above z. For each, \(n/d\asymp X/d\ge\sqrt X\) is z-rough and has count \(O_a(X/(dL))\) by the ordinary upper sieve (or the bounded prime-product count by PNT). For \(q\le z\) all \(b_g(q)\) equal \(m_g+o(1)\) uniformly. If cutting at just z, this reduces to the simple compensator \(m_g(2/L)1_{\rm odd}\sum_{q\le z}K_q/\varphi(q)\) with the empirical mean in place of \(m_g\).

For any two such g,k,
\[
   [g,P_k]=[P_g,k]+o(1)=[P_g,P_k]+o(1)=m_gm_k+o(1),
 \qquad [g,k]=m_gm_k+[g^\circ,k^\circ]+o(1).                      \tag{1}
\]
To prove this, first use the open-interval CRT identity [pass 1 (2)](../../round78/correlation/atg-fiber.md). The total endpoint error before H normalization is at most
\[
 O\left(L^{-2}\Big(\sum_{q\le D}\sigma_1(q)/\varphi(q)\Big)^2\right)
       =O(D^2L^2)=o(H).
\]
Indeed \(\sigma_1(q)\le q(1+\log q)\), \(q/\varphi(q)\ll L\). On the diagonal the mean is \(\mu(q)\), not \(\varphi(q)\). Absolute convergence gives
\[
 [P_g,P_k]=\frac2{\mathfrak S_2}\sum_{q\le D}
      \frac{\mu(q)b_g(q)b_k(q)}{\varphi(q)^2}+o(1)
     =m_gm_k+o(1),
\]
since \(\sum_{q\ \rm odd}\mu(q)/\varphi(q)^2=\mathfrak S_2/2\).

For the mixed term expand \(K_q(n+2)\). At each odd divisor d the residue is the unit \(-2\bmod d\). The total absolute coefficient at d inside the q sum is \(O(d/\varphi(d)\cdot L)\), hence \(O(L^2)\). Replace the progression sum by \(\varphi(d)^{-1}\sum_{(n,d)=1}g(n)\) using §2. For each n the resulting inner sum over d is
\[
 \sum_{d\mid q,\,(d,n)=1}\frac{\mu(d)d}{\varphi(d)}
        =\prod_{\substack{p\mid q\\ p\nmid n}}\frac{-1}{p-1}.
\]
Against \(b_k(q)/\varphi(q)\), q sharing a prime with n cost \(O_a(X^{-a})\) uniformly for rough n: the absolute Euler factors are \(1+1/(p-1)^2\) off n, \(1+1/(p-1)\) on n, and at most five primes divide n. Thus we may replace the product by \(\mu(q)/\varphi(q)\), paying negligible error. The remaining absolutely convergent series gives precisely the first equality in (1); the other orientation uses \(+2\bmod d\). The shifted projection's coefficients were computed on the original dyad; shifting its mixed sum at the endpoints is harmless since
\(\sum_{q\le D}|K_q(n)|/\varphi(q)\ll L^2\tau(n)\)
by the same divisor expansion.

## 2. Uniformity actually used

Here and in §4, for every **fixed** A one can choose \(B=B(A,a)\) sufficiently large so that, for each fixed \(h=\pm2\),
\[
 \sum_{\substack{d\le\sqrt X L^{-B}\\d\ {\rm odd}}}
 \left|\sum_{n\equiv h\ (d)}g(n)-\frac1{\varphi(d)}
                 \sum_{(n,d)=1}g(n)\right|\ll_A X L^{-A}.            \tag{2}
\]
The same holds for the ordered semiprime interval in §4. It is enough to take a fixed large A, e.g. 20, for (1); the log exponent B never grows with X. This is ordinary prime BV for P and its elementary product version. For clarity here is the derivation of the product version from [SW and the large sieve](https://terrytao.wordpress.com/2015/01/10/254a-notes-3-the-large-sieve-and-the-bombieri-vinogradov-theorem/).

Use ordered tuples divided by \(j!\) for j primes in Y; handle repetitions at the fixed shift by \(O(X^{1-a+o(1)})\), using \(\tau(n-h)\ll X^{o(1)}\) in the summed progression errors. In §4 the smaller prime is already specified and occurs once. Cut each variable into intervals of ratio \(1+L^{-E}\), starting or ending exactly at any stated prime cutoff. The boundary boxes at either product endpoint lie in slabs of length \(O(XL^{-E})\), with bounded multiplicity. Their summed progression counts and expected counts cost \(O(XL^{1-E}+D)\) by counting integers, so choose E first. There are a fixed power of L boxes. On each whole box group the primes into two nonempty products of lengths \(M,N\), \(MN\asymp X,\ \min(M,N)\gg X^a\). The coefficients are bounded by an absolute constant.

With a character of conductor f induced to \(d=rf\), keep coprimality with r **inside** each coefficient (on each input prime separately). The nonprincipal error is at most
\[
 \sum_{r\le D}\frac1{\varphi(r)}
 \sum_{1<f\le D/r}\frac1{\varphi(f)}
     \sum_{\chi\bmod f}^{*}|A_r(\chi)B_r(\chi)|.
\]
At \(f\le L^J\) use Siegel–Walfisz on a single prime variable and trivial estimates on the others. The excluded primes dividing r cost \(O(L)\) on that variable. For \(f\asymp F>L^J\), Cauchy and the multiplicative large sieve cost
\[
 \ll \frac{\sqrt{(M+F^2)(N+F^2)MN}}F
 \ll X/F+X^{1-a/2}+\sqrt X F .
\]
The r sum costs \(O(L)\); first choose E, then J and B sufficiently large for all dyads and boxes, then SW precision. This allows either sign, not arbitrary weights depending on the product residue. The estimate with an extra \(O(\tau(d))\) inside the absolute sum follows by increasing A in (2) and Cauchy: the trivial discrepancy is \(O(X/\varphi(d))\), and \(\sum_{d\le D}\tau(d)^2/\varphi(d)\ll L^5\) by the divisor bound \(\tau^2\le\tau_4\) and \(d/\varphi(d)\ll L\).


## 3. The norms left after paying that main term

Take a real g. In the unshifted Gram the common-prime mean is \(p-1\); the same endpoint error as in §1, with the double divisor sum now using the lcm, still works. The mixed unshifted scalar is exact by the definition of \(b_g(q)\). Thus
\[
 \begin{aligned}
 \frac L X\sum P_g(n)^2&=\frac2L\sum_{q\le D} b_g(q)^2/\varphi(q)+o(1)
       =\frac L X\sum g(n)P_g(n)+o(1),\\
 R_g:=\lim\frac L X\sum |g^\circ(n)|^2&=m_{g^2}-V_g,\qquad
 V_g=\lim\frac2L\sum_{q\le D} b_g(q)^2/\varphi(q).
 \end{aligned}
\]
These limits, including their values, follow as follows. Use the ordinary density recursion of [R78 §2](../../round78/lead/transfer.md)
\[
 J_1(v)=1_{v\ge a}/v,\qquad
 J_{j+1}(v)=v^{-1}\int_a^{v-a} J_j(w)\,dw,\qquad
 M_t(v)=\sum_{1\le j\le\lfloor 1/a\rfloor-t} g_{j+t} J_j(v)
\]
(zero on empty ranges). Thus \(m=m_g=M_0(1)\). If d consists of t primes above z and \(d\le D\),
\[
 \frac{Ld}X\sum_{d\mid n}g(n)=M_t(1-\log_X d)+o(1)
\]
uniformly. Indeed one counts \(n/d\) on its dyad, with the **original** cutoff z; no coprimality is needed as \(\Omega\) counts multiplicities. Fix all remaining primes except the last, apply PNT to the last, then use Mertens on the others. The only terminal transition is a slab of thickness \(O(1/L)\) where the last prime would straddle z. For \(j\ge2\) this is negligible by the bounded harmonic density in the other prime coordinates away from zero; for \(j=1\) we only evaluate at \(v\ge1/2>a\). Equivalently pass along arbitrary subsequences of v in this compact range, using continuity. At .2 \(M_t\) can use \(g_5=0\); the omitted original layer costs \(o(H)\), and one may also use its full coefficient since \(J_{5-t}(v)=0\) for \(v\le1-ta\).

For q with one large prime of exponent x, or two of exponents x,y, the respective values of \(b_g(q)\) up to a uniform \(o(1)\) are
\[
 b_1(x)=m-M_1(1-x),\quad
 b_2(x,y)=m-M_1(1-x)-M_1(1-y)+M_2(1-x-y).
\]
There are no higher terms since \(3a>1/2\). With \(\sigma=1/2\) this yields
\[
 \begin{aligned}
 V_g={}&\sigma m^2+\int_a^\sigma(\sigma-x)(b_1(x)^2-m^2)\frac{dx}x\\
 &+\frac12\iint_{\substack{x,y\ge a\\ x+y\le\sigma}}
 (\sigma-x-y)(b_2(x,y)^2-b_1(x)^2-b_1(y)^2+m^2)\frac{dx\,dy}{xy}.     \tag{3}
 \end{aligned}
\]
To see the normalization, start every q with \(m^2\), add \(b_1(x)^2-m^2\) per large prime and the second difference per pair. For the complementary factor use
\(\sum_{q\le T}^{\rm odd,sqfree}1/\varphi(q)=\frac12\log T+O(1)\):
its Dirichlet series divided by \(\zeta(1+s)\) has factors \(1-2^{-1-s}\) at 2 and \((1+p^{-s}/(p-1))(1-p^{-1-s})\) elsewhere, absolutely convergent near 0 and of product \(1/2\) at 0. Forcing the complement coprime to one or two specified large primes costs \(O(L/X^a)\); repeated large primes in the two-dimensional Mertens sum are negligible. Now \(\log_X D\to\sigma\) and Mertens gives (3).

Run **py -3 -B round79/correlation/residual_check.py**. The intervals below are outward bounds. On the \(1/N\) grid with \(N=2000\), integer scale \(10^{13}\), enclose each \(J_j\) on a cell by its integral numerator at the two ends divided by the opposite endpoints. In (3) \(1-x-y\) visits at most two cells. Use their interval hull, put \((\sigma-x-y)_+\) at the opposite corners for its two bounds, and multiply each signed interval by the positive integration factor before rounding. The code checks the following by integer comparisons; only printed diagnostics use floating point.
 
* At \(a=.2,\ f_i=Yi^\Omega\), \(R_{\Re f_i}\in(.7382,.7464),\ R_{\Im f_i}\in(.7184,.7289)\). With \(m_j=J_j(1)\), the peeled term is
\[
 -\Im m_{f_i}^2=2(m_2-m_4)(1-m_3)\in(1.6289813872,1.6289813873)
\]
using the finer [R77 mass certificate](../../round77/correlation/fifth_cut.py). Therefore \(\liminf -\Im[f_i^\circ,f_i^\circ]\le.2790186\) would suffice in [R77 §2](../../round77/lead/fifth.md). The two orientations coincide up to endpoint errors for this scalar. Cauchy instead charges \((2\sqrt{R_{\Re f_i}R_{\Im f_i}}+o(1))L/\mathfrak S_2\); its multiplier is in \((1.45,1.48)\), down from the raw \(2\sqrt{(m_2+m_4)(1+m_3)}\) but still a full logarithm too expensive.
* At \(a=.170\), \(R_P=.5,\ R_C\in(.4977,.5384)\). Using the test A, the reference \(D_{\rm ref}\), and \(\delta=\mathfrak S_2/L\) of [R78 §§1–3](../../round78/lead/transfer.md),
\[
 \frac{\Pr_C A-\Pr_{D_{\rm ref}} A}{\delta}
       =\frac{[C^\circ,P^\circ]}{m_C}+o(1).
\]
Here \([C,P]=O(1)\) by the ordinary upper sieve on the prime row at its fixed cutoff, allowing the empirical denominator to be replaced by \(m_C\). The sufficient one-sided liminf is .3578. Before dividing by \(m_C\), the Cauchy charge has multiplier \(\sqrt{R_PR_C}\in(.49,.52)\) instead of \(\sqrt{m_C}\), again multiplying \(L/\mathfrak S_2\).

Neither sufficient inequality is proved. The empirical residual arrays can be used in the shear identities of pass 1 verbatim: they preserve the centered Gram, and the low means must be paid back. For the norm-one statements there take positive b,c and odd squarefree modulus \(d>1\) when discussing the nonzero mean-zero spaces. Only the unconditional linear identities in that source's construction are used, not the surrounding contradiction hypothesis.

## 4. One integer bilinear band: the low part changes sign when gated

Use only
\[
 I=(u_0,u_1]=(.2651,.266],\qquad
 \sum_{r,s}^{I}=\sum_{\substack{X<rs\le2X\\X^{u_0}<r\le X^{u_1}}}
                      1_{\mathbb P}(r)1_{\mathbb P}(s),\qquad
 m_I=\log\frac{u_1(1-u_0)}{u_0(1-u_1)}=.0046146024\ldots.
\]
Write \(F_I(n)\) for the resulting indicator: r is strictly smaller than s, and there is no multiplicity. PNT gives \(\sum^I 1=(m_I+o(1))X/L\). These are actual prime weights, not arbitrary bounded coefficients. Compare [the characteristic-two test](../../round78/repository/du-char2.md) only as motivation; no estimate over that ring is used.

For this section and §5 reset \(a=.265,\ z=X^a,\ Y=1_{P^->z}\). Write \(\lambda=(-1)^\Omega,\ D_0=X^\theta,\ \theta=.28\), and for a weight w define **raw** sums
\[
 c_w=\mu*w,\qquad
 B_{\le}(w)=\sum_{r,s}^I\sum_{\substack{d\mid rs+2\\ d\le D_0}} c_w(d),
 \qquad B_{>}(w)=\sum_{r,s}^I w(rs+2)-B_{\le}(w).
\]
So \(B_>\) is the sum over the complementary divisors, not an assumed error. Only odd d occur. Both choices below have \(|c_w(d)|\le\tau(d)\), hence for any fixed A
\[
 B_{\le}(w)=\Big(\sum_{r,s}^I1\Big)
       \sum_{\substack{d\le D_0\\2\nmid d}}\frac{c_w(d)}{\varphi(d)}
       +O_A(XL^{-A}).                                                \tag{4}
\]
Indeed use (2) at the single class \(-2\), with the increased fixed exponent for the divisor weight; \(X^\theta<\sqrt X L^{-B}\) eventually. Dropping principal-term coprimality with rs costs \(O(X^{1-u_0+o(1)})\) since for \(p=r,s\) the sum of \(\tau(d)/\varphi(d)\) over multiples of p is \(O(X^{o(1)}/p)\). This fixes both endpoints and the product interval, and the exact band count is retained through (4).

**Bare Liouville.** \(c_\lambda(d)=2^{\omega(d)}\lambda(d)\), with \(\omega\) counting distinct primes. Its odd series weighted by \(1/\varphi(d)\) is
\[
 \sum_{2\nmid d}\frac{c_\lambda(d)}{\varphi(d)d^w}
   =\zeta(1+w)^{-2}V_2(w),\qquad
 1-\frac{2p}{p-1}\frac{p^{-1-w}}{1+p^{-1-w}}\quad(p>2)
\]
where the displayed local factor is **before** removing the zeta power. The remaining \(V_2\) converges absolutely for \(\Re w>-1/2\), including a harmless correction at 2. By the Möbius PNT and the hyperbola split of \((\mu*\mu)(d)/d\), the partial sum of the coefficients of \(\zeta(1+w)^{-2}\) is \(O_A((1+\log y)^{-A})\); on each short side of the split the long partial sum of \(\mu(n)/n\) has arbitrary fixed log saving, absorbing the harmonic factor. Convolving \(V_2\) and splitting its index at \(\sqrt y\) preserves this. Consequently \(B_{\le}(\lambda)\ll_A XL^{-A}\) for **every fixed A**, at the single band and fixed shift of (4). This argument is uniform also for fixed \(\theta\) in a compact subinterval of \((0,1/2)\) if applied to this bare term. It gives no such claim for \(B_>\). Cancellation \(o(X/L)\) in the full bare sum, or \(o(H)\) at the finer scale, is equivalent to the corresponding estimate on \(B_>(\lambda)\). No uniform theorem for arbitrary bilinear phases or for a moving gate is being applied.

**Gated Liouville.** The divisor range \(D_0<z^2\) gives exactly
\[
 c_{\lambda Y}(d)=\mu(d)(1+1_{P^+(d)>z})\quad (d\le D_0),
\]
taking \(P^+(1)=1,\ P^-(1)=+\infty\). Indeed the divisor carrying \(\lambda Y\) in the convolution is either 1 or a single prime \(p>z\), with weight \(-1\). For \(M(y)=\sum_{e\le y,\ 2\nmid e}\mu(e)/\varphi(e)\) we have \(M(y)\ll_A(1+\log y)^{-A}\) and \(\int_1^\infty M(t)dt/t=\mathfrak S_2\): as in [R76 §3.1](../../round76/correlation/qssxhh-tools.md), remove one \(\zeta(1+w)^{-1}\); the residual product at zero is \(2\prod_{p>2}p(p-2)/(p-1)^2\), and take the right derivative of the original series at zero. Thus the sum in (4) is now
\[
 M(D_0)-\sum_{z<p\le D_0}\frac{M(D_0/p)}{p-1}
 =-\int_1^{D_0/z}\frac{M(t)}{\log(D_0/t)}\,\frac{dt}t+o(L^{-1})
 =-\frac{\mathfrak S_2+o(1)}{\theta L}.
\]
Sum over e first, apply PNT uniformly above z and use \(\sum_{e\le D_0}1/\varphi(e)\ll L\); then \(L/\log(D_0/t)\le1/a\) permits dominated convergence. In particular, with **the identical H** used in (1),
\[
 \frac{B_{\le}(\lambda Y)}{m_IH}=-1/\theta+o(1),\qquad
 R:=\frac{B_{>}(\lambda Y)}{m_IH}
   =1/\theta+\frac{[F_I,\lambda Y]}{m_I}+o(1).                        \tag{5}
\]

Put \(Z=[F_I,Y]/m_I,\ P_*=[F_I,P]/m_I,\ G_*=[F_I,G]/m_I\), with \(G=Y1_{\Omega=3}\). By [R76c (1)](../../round76/correlation/cap.md) applied to the genuine band input, \(Z\le A+o(1)\), \(A=3.243310\), since survival through .265 implies survival through .2. Hence
\[
 \liminf R\ \ge\ 1/\theta-A=.3281185714\ldots .                       \tag{6}
\]
This is a **positive high-divisor term**, not a negligible one. With F denoting all gated semiprimes, \(\lambda Y=F-P-G=Y-2P-2G\) on this dyad. It follows that
\[
 P_*=\tfrac12(Z+1/\theta-R)-G_*+o(1).
\]
In this ledger the exact condition for \(\limsup P_*\le A-\eta\), \(\eta>0\), is
\(\liminf(R+2G_*-(Z-A))\ge1/\theta-A+2\eta\).
A sufficient high-divisor-only estimate is \(\liminf R\ge1/\theta-A+2\eta\). Equation (6) alone supplies **no** \(\eta>0\). This comparison concerns only the specified band; a saving on it would enter an upper price with its small ordinary factor \(m_I\).

## 5. A signed projection on that very band with provable positivity

The actual projection tested here is different from \(\lambda Y\):
\[
 (\Im-\Re)f_i=P+F-G=Y-2G,\qquad f_i=Yi^\Omega .
\]
First \(\liminf Z\ge .8767367\) by [R27 (1)–§3](../../round27/correlation/axis-lower.md) with the true fixed \(F_I\) input. For a sharp dyad use smooth nonnegative minorants inside the interval with integrals tending to 1. Next we prove
\[
 \limsup G_*\ \le\ \frac{2}{.335}(1-u_0)\cdot .09750953
        =.4278194244\ldots .                                          \tag{7}
\]
This is the reverse **positive upper sieve**. Sum over the genuine G input \(h=rs+2\) first. For each prime \(r\mid h-2\), \(\log_X r=u\in I\), majorize primality of \((h-2)/r\) by the nonnegative upper Rosser sieve through \(X^{w'/s_0}\), \(w=.335=1-5u_1/2,\ w'=w-50\delta,\ 2<s_0<3\) fixed. Here \(\delta>0\) is arbitrarily small fixed slack. The prime cofactor exceeds this cutoff; \(w'/s_0<u_0\). The sieve counts additional survivors, not signed lower terms. The upper bound has coefficient \(2/w'\) in units of H since \(s_0F(s_0)=2e^\gamma\), with the ordinary odd-prime product on the shifted row. 

More explicitly use [R27 §3, first placement](../../round27/correlation/axis-lower.md) with the actual least prime of G as the Siegel–Walfisz axis, of exponent \(v\in[.265,1/3+o(1)]\). Place r in slot 2, split the remaining decreasing upper list by its square-prefix tests into slots 1 and 3 of capacities \(v-\delta,\ w-v-49\delta\), reserving the small presieve label as there. Indeed \(w>1/3,\ 2w+u\le.936,\ 2w+5u\le2\); choose \(\delta\) small before taking X large. The quotient sieve primes are below every prime of G. Coincidence \(r\mid h\) is impossible on the honest congruence \(h\equiv2\bmod r\), and including such r in the formal principal reciprocal sum costs \(O(X^{-u_0})\) per input. Thus the true r mark contributes \(\int_I du/u\). Take the limits in R27 order and majorize the dyad smoothly for this upper bound. In units of H the charge is at most
\[
 \frac{2}{w}m_G\int_I\frac{du}{u}
 \ \le\ \frac{2}{w}(.09750953)(1-u_0)m_I,
\]
since \(m_G<.09750953\) by [R76 §1](../../round76/lead/signed.md). This proves (7). In particular
\[
 \boxed{\displaystyle
 \liminf\frac{(\Im-\Re)\sum_{r,s}^I f_i(rs+2)}{m_IH}
    \ \ge\ .8767367-2(.42781942446)>.02109.}                           \tag{8}
\]
The positivity is from two separately directed arithmetic inequalities, not an ATG compression gain. It leaves P and F **on the same side**. It neither pays the extra tail margin in (6) nor supplies either of the diagonal estimates of §3. The replay in §3 checks the numerical thresholds of (6)–(8) as well; the analytic inputs are the cited project estimates and are not proved by a numerical replay.
