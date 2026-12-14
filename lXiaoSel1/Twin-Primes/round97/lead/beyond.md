# R97t · A signed half-divisor law on actual shifted primes, with a strip past the square root

**Status.** Analytic deductions using [R97s §§1–3](hyperbola.md) and the new [LD56 (1)](../long-divisors/true-prime.md) as inputs. In particular they use Maynard I, Fouvry, BFI II and the positive-packet wall estimate, not an assumed Elliott–Halberstam estimate. The order in the generating function counts factors of a *divisor*, not factors of the entire shifted prime. The arithmetic error in (5) is absolute on the twin scale even at the sharp Möbius cut. It does not by itself give a positive lower bound for twins.

## 1. An estimate before any smoothing, signs, or summation over records

Use the dyad, prime output \(P\), one fixed \(h=\pm2\), \(L,\mathfrak S,H,Y=X^c,V_s,\pi(s),a_{s,t}\) of R97s. In particular
\[
 \langle W,P\rangle=\frac{L}{X}\sum_{X<n\le2X,\ n\ {\rm odd}} W(n)P(n+h),
 \qquad [W]_P=(L/\mathfrak S)\langle W,P\rangle .
\]
All asymptotic constants refer to first taking \(X\to\infty\) at fixed parameters; c can subsequently decrease. Put
\[
 \begin{gathered}
 s\ {\rm odd},\quad P^+(s)\le Y,\quad b=\log_X s\le1/24,\quad
 P^-(t)>Y,\quad y=\log_X t\le(1-b)/2+\lambda c,\\
 r=(1-b)/2-y,\quad\chi=.002,\quad
 d=r+\tfrac12\max\big(\{0\}\cup\{\log_X p:p\mid t,\ p\le X^\chi,\ p\ {\rm prime}\}\big),
 \qquad d_+=\max(d,0).
 \end{gathered}
\]
Here \(r,d\) may be **negative**, and \(\lambda\ge0\) need not stay bounded as c decreases. Take \(R\ge1\) fixed; there is an absolute \(a>0\) such that for \(0<c\le a/32,\ \lambda c\le a\), any nonnegative \(g_s\) as in R97s (1), and any fixed B,
\[
 \boxed{\displaystyle
 \sum_s g_s\sum_t R^{\Omega(t)} e^{d_+/c}
 \left|a_{s,t}-\frac{\pi(s)}{\phi(t)}\right|
 \ll_R c(1+\lambda)^{R+1}
       \sum_s g_s\pi(s)\big(b+c(1+\lambda)\big)
       +O_{B,c,R}(L^{-B}).}                                      \tag{1}
\]
The log remainder may depend on the fixed coefficient bounds. In the first term the constant is independent of c, \(\lambda\), and which records are selected after viewing the sample.

We give the proof also for the following parametrized input, to specify precisely how changes at the output wall affect the estimate. If for some fixed \(\nu\ge1\) the packet estimate is
\[
 |\langle W,P\rangle-M(W)|\ll \Delta^\nu |M(V)|+O_{B,\Delta}(L^{-B})
 \quad(0<\Delta\le \Delta_0),                                    \tag{2}
\]
for all fixed small widths, with \(M(W)=\sum w_j/\phi(j)\), odd divisor support \(j\le X^{1/2+\Delta}\), divisor-power bounded coefficients, and a same-class majorant \(V\ge |W|\) on the odd dyad, then (1) holds with \(\big(b+c(1+\lambda)\big)^\nu\) in place of the last factor. Constants may depend on \(\nu,\Delta_0\). **The case actually used here is \(\nu=1\)**: take \(\delta=100\Delta\) and shrink \(\Delta_0\) in LD56 (1). Put \(a=\min(10^{-4},\Delta_0/4)\). The ability to use the *same prime output* at each width will matter.

### Harmonic cost of the edge

For \(l\ge0\) put \(D=c(l+1+\lambda)\). At each s,
\[
                \sum_{d_+<(l+1)c} \frac{R^{\Omega(t)}}{\phi(t)}
                  \ll_R c(l+1+\lambda)^{R+1}.                     \tag{3}
\]
Indeed, if \(D\le .001\), split \(t=AB\) as in R97s (3). The prime factors of A lie in \((Y,X^{2D}]\), those of B exceed \(X^\chi\). The A Euler sum is \(O_R((D/c)^R)\) even after tilting by \(A^{1/(2DL)}\), by Mertens and \(\sum_{p\le X^{2D}}(p^{1/(2DL)}-1)/p=O(1)\). All primes in t tend to infinity, so arbitrary fixed R is allowed. If \(B>1\), keep all but one of its bounded number of prime factors fixed; the last prime lies in an exponent interval of width at most D. The total B cost is \(O_R(D)\); multiplicities can be retained since \(1/\phi(B)\ll1/B\) here. If \(B=1\) the tilt gains \(\exp(-.47/(2D))\ll D\). For \(D>.001\) use \(O_R(c^{-R})\) on all t. This proves (3).

## 2. Proof: only pay the wall for the correction

At \(st\mid n\) let \(k=n/(st)\), and denote \(1_{P^-(k)>Y}\) by I. Write \(U_m,V'_m,B_m\) for the even upper polynomials, the nonnegative error majorants, and the factorial costs in R97s §2. Thus \(0\le U_m-I\le V'_m\) on odd k, both polynomials have divisor support \(\log_X j\le(4m+6)c\) and coefficients bounded by 1, and
\[
  \mathbf E V'_m\le B_m V_s,\quad
  \mathbf E U_m\le (1+B_m)V_s,\qquad B_m\le(C/m)^{2m}.
\]
Expectations are on the independent model with probabilities \(\phi(s)/\phi(sp)\). In particular, for a polynomial T in this display, the model of \(1_{st\mid n}T(k)\) is \((\mathbf E T)/\phi(st)\). The correct modulus for term j is stj even if s and j meet. No assumption of independence on the integer sample is involved.

Partition by \(l=\lfloor d_+/c\rfloor,\ i=\lfloor b/c\rfloor\), finitely many choices at fixed c. Let \(m_*=\lfloor a/(16c)\rfloor\). If \(l\ge32\) use \(m_0=\min(m_*,\lfloor l/16\rfloor)\). The base polynomial \(U_{m_0}\) (also \(V'_{m_0}\) if required) is evaluated with **no wall fee** just as in R97s using slots \(sp,tj/p\), with p attaining the maximum defining d, or 1. In the three inequalities there \(r\ge-a,\ \log_X j\le a/2,\ d\ge32c,\ \log_X j\le d/2\), so the first left hand side is \(\le1-32c\), the other two are \(<3.88,9.97\) respectively. No coprimality between the two slots is imposed. The excess in absolute sum has arbitrary log savings, apart from the replacement of the prime count by \(X/L\), which costs \(O(1/L)\) times the nonnegative model. At fixed c the latter relative error can be made smaller than any prescribed power of c. We use this convention throughout.

If \(b>a\), evaluating the base and its error majorant already gives (1): use (3) times \(B_{m_0}\) for \(l\ge32\), the crude R97s (2) for \(l<32\) (valid since \(st\le X^{.56}\)), and \(1\ll_a b^\nu\). The capped factorial cost satisfies
\[
              B_{m_*} e^{1/c}c^{-R}=O_{R,N,a}(c^N)
                    \quad\text{for every fixed }N .
\]
Henceforth \(b\le a\). If \(l<32\), start with \(m_0=1\) and evaluate \(U_1\) itself using (2), not Maynard. In all cases complete the expansion by
\[
 I=U_{m_0}+\sum_{m_0\le m<m_*}(U_{m+1}-U_m)+(I-U_{m_*}).             \tag{4}
\]
Even Bonferroni polynomials of increasing order need not be monotone. Use the **nonnegative** \(V'_m+V'_{m+1}\) to majorize the absolute value of the displayed difference. Never use absolute values of its monomial coefficients as a substitute for this majorant.

For a correction ending at order \(m'\) (including \(m'=1\) for the base if \(l<32\)), take width
\[
                  \Delta=(i+1)c/2+\lceil\lambda\rceil c+(4m'+6)c.
\]
It is positive and \(\le3a\), and bounds the excess of \(\log_X(stj)\) over \(1/2\). In each class take the sign of the discrepancy for each record separately, with weights \(g_s R^{\Omega(t)}\), and use (2) for their sum. Its majorant is the weighted unsigned sum of the stated majorants, or of \(U_1\) at that base. To check coefficients: t is the entire above-Y part of stj; the remaining product has at most \(\tau(stj)\) splittings. For fixed c, \(R^{\Omega(t)}\le R^{1/c}\); this only affects the log remainder. A common log power in \(g_s\le L^C\tau(s)^C\) is removed before applying (2) and restored afterwards; \(g_s\le 2.1^{\Omega(s)}\) is first cut at a sufficiently large log power as in R97s §2 using the crude bound on the **original** sample. The same argument applies to the ordered slots above. We have not multiplied a per-record log remainder by the number of records.

Accordingly the error in this class costs \(\Delta^\nu\) times the sum of \(g_s R^{\Omega(t)}\pi(s)/\phi(t)\) multiplied by \(B_{m'-1}+B_{m'}\) (or \(1+B_1\) at the first base), plus an arbitrary log saving. The very last term of (4) costs at most \(O(B_{m_*})\) relatively by (2) for \(V'_{m_*}\) and the model bound. Grouping by l costs at most \(e^{l+1}\) for the exponential weight. In (3) factor out \((1+\lambda)^{R+1}\) and pay \((l+1)^{R+1}\); in the width factor out \((b+c(1+\lambda))^\nu\) and pay \(O((m'+1)^\nu)\). Corrections with \(m'<m_*+1\) and \(m_0<m'\) have \(l<16m'\), or \(l<32\). These polynomial and exponential losses are summable against the factorial. This proves (1), including its asserted transfer from (2).

## 3. Analytic consequence on the H scale

In this section take the empty record \(s=1\), and set \(U=1/(2c)+\lambda\). Define
\[
 \begin{split}
 F_X(z;c,\lambda)&=\left[1_{P^-(n)>Y}
            \sum_{\substack{t\mid n\\t\le\sqrt X\,Y^\lambda}}
                         z^{\omega(t)}\right]_P,\\
 J_z(u)&=1+\sum_{j\ge1}\frac{z^j}{j!}
           \int_{\substack{t_i\ge1\\\sum t_i\le u}}\prod_i\frac{dt_i}{t_i}.
 \end{split}
\]
One may instead use \(\Omega(t)\), or include \(\mu^2(t)\). Then
\[
 \boxed{\displaystyle
 \limsup_X\sum_{j\ge0} R^j\left|[z^j]\left(F_X(z;c,\lambda)
              -\frac{e^{-\gamma}}{c}J_z(U)\right)\right|
           \ll_R c^\nu(1+\lambda)^{R+1+\nu}.}                       \tag{5}
\]
In particular this is a bound on any fixed complex disc and, by taking a slightly larger disc, all fixed derivatives there. To see it, use (1), \(LV_1/\mathfrak S\sim e^{-\gamma}/c\), and the finite Mertens computation of R97s §3 at fixed c. The contribution of non-squarefree rough n vanishes at fixed c by \(O(X/Y)\) counting and the bounded order. Also \(\sqrt X\) may be replaced by \(\sqrt n\), since the changed rough divisors have vanishing harmonic mass for fixed c; R97s (2) bounds their actual cost. Taking \(\nu=R=1,\ \lambda=c^{-1/3+\epsilon}\) with fixed \(0<\epsilon<1/3\) gives \(o(1)\) **absolute** error even for an upper cutoff \(X^{1/2+c^{2/3+\epsilon}}\). The same bound holds for arbitrary signs by divisor identity in (1), using the *discrete* model before replacing it by an integral.

Here is the expansion needed at negative integers, where retaining only relative errors in a dominant term would be unsafe. Uniformly for fixed R and \(|z|\le R\), for any fixed integer \(m\ge0\) and \(u\to\infty\),
\[
 J_z(u)=u^z\Big(\sum_{j=0}^m a_j(z) u^{-j}
                 +O_{R,m}(u^{-m-1})\Big),\qquad
 a_0(z)=\frac{e^{-\gamma z}}{\Gamma(1+z)},\qquad
 a_j(z)=-\frac zj\sum_{i<j}(-1)^{j-i}\binom{z-i}{j-i}a_i(z).       \tag{6}
\]
Indeed \(uJ'_z=zJ_z(u-1)\) for \(u>1\). Write \(B(u)=u^{-z}J_z(u)\). Then
\[
 B'(u)=(z/u)\big((1-1/u)^z B(u-1)-B(u)\big).
\]
It follows first that \(|B'(u)|\ll_R u^{-1}\sup_{[u-1,u]}|B|\) for \(u\ge2\); inserting this in the difference gives \(|B'(u)|\ll_R u^{-2}\sup_{[u-2,u]}|B|\) for \(u\ge3\). Gronwall bounds B, so B converges locally uniformly in z with error \(O_R(1/u)\) to an entire function. For real \(z>0\), compare the Laplace transform
\[
 \int_0^\infty e^{-wu}J_z(u)\,du
 =w^{-1}\exp\!\left(z\int_w^\infty e^{-t}dt/t\right)
 \sim e^{-\gamma z} w^{-1-z}
\]
to that of the leading power. This gives \(a_0\) everywhere by analytic continuation. For the inductive step let \(P_m=\sum_{i=0}^m a_i u^{-i}\); matching through degree m in the equation for \(uB'\) gives exactly (6). After subtracting \(P_m\) the error \(D=B-P_m\) is initially \(O(u^{-m})\) by the preceding step, and
\[
 D'=(z/u)\big((1-1/u)^zD(u-1)-D(u)\big)+O_{R,m}(u^{-m-2}).
\]
First \(D'=O(u^{-m-1})\), and then \(O(u^{-m-2})\) by the difference. Integrating to infinity proves (6).

At \(\lambda=0\) these are consequences with \(\nu=1\) (errors in the sense of limsup in X):
* At every fixed negative integer \(z=-m,\ m\ge1\), \(F_X(z;c,0)=O_m(c)\). In fact the same estimate holds on compact subsets of \(\Re z\le-2\). The \(z=-1\) case uses \(a_i(-1)=0\) at every order. It is the actual sharp Möbius sum, up to the negligible rough repetitions.
* At \(-1\) the first derivative is \(2+O(c)\), the second is \(4\log(1/(2c))+O(c\log(1/c))\). Indeed \(a_0(-1+w)=e^\gamma(w+O(w^3))\), \(a_1=z^2a_0\); apply (6) through degree 3 on a fixed disc around \(-1\) of radius \(1/2\), then Cauchy to its remainder. In particular, the first derivative controls the true signed statistic with summand \(\sum_{t\mid n,t<\sqrt n} \omega(t)(-1)^{\omega(t)-1}\), counting neither prime n nor \(t=1\).
* For real \(\epsilon=\epsilon(c)>0\) tending to zero,
\[
 F_X(-1+\epsilon;c,0)
    =2\epsilon(2c)^{-\epsilon}
                 (1+O(\epsilon^2+c))+O(c)+o_{X;c}(1).
\]
For example if \(\epsilon\log(1/(2c))\) is the positive solution \(w\) of \(w e^w=\log(1/(2c))\), the iterated limit is 2. The error \(O(c)\) stays outside the relative term even at the zero of \(a_0\).
* At \(z=1\), \(J_1\) has the factorially accurate linear asymptote in R97s. Thus
\[
 [1_{P^-(n)>Y}\tau(n)]_P
       =e^{-2\gamma}(c^{-2}+2c^{-1})+O(c)+o_{X;c}(1).
\]
The unresolved constant-order term of R97s is absent. Similarly R97s (4), at fixed small c, can replace \(c^2\Pi_T(\mathcal B)\) by \(c^2\sum_{s\in\mathcal B}(b+c)\Pi_T(s)\), using (1) with \(\lambda=0\) and the factorially small remainder and the same selected-mass convention. For example on records of \(b=O(c)\) this is a relative \(O(c^3)\) rather than \(O(c^2)\) price. No rate uniform when \(c=c(X)\) is implicit.

## 4. The odd composite remainder, with a separate actual least-prime test

Write
\[
 A(n)=\sum_{\substack{t\mid n\\t<\sqrt n}}\mu(t),\qquad
 J_c(X)=[1_{P^-(n)>X^c,\,\Omega(n)\ge3\ {\rm odd}}A(n)]_P,\qquad
 B_X=[P(n)]_P .
\]
Do not confuse this scalar \(J_c(X)\) with the polynomial family \(J_z(u)\) in (5). In the notation of R97s §5 the sharp sum \(G_0=F_X(-1;c,0)+o_{X;c}(1)\). It follows that
\[
 \boxed{\limsup_X|B_X+J_c(X)|\ll c^\nu,\qquad
 \limsup_X B_X=-\lim_{c\downarrow0}\liminf_X J_c(X),\qquad
 \liminf_X B_X=-\lim_{c\downarrow0}\limsup_X J_c(X).}                \tag{7}
\]
Indeed \(A=1\) on primes, and complementing divisors gives zero on squarefree composites of even order. The double-limit identities follow from the uniform-in-c first bound; \(B_X\) is bounded by the elementary two-root upper sieve. In particular the unproved strict negativity of the first iterated J limit would yield infinitely many twins; it does not follow from a discrepancy bound that already includes \(B_X\).

There is stronger information on part of the remainder than a bound for its difference between two cutoffs. For every sufficiently small \(d_0>0\) and fixed \(0<c_0<d_0\),
\[
 \boxed{\displaystyle
 \limsup_X \sum_{X^{c_0}<p\le X^{d_0}}
     \left|[1_{P^-(n)=p}A(n)]_P\right|\ll d_0^\nu .}                 \tag{8}
\]
The constant does not depend on the lower cutoff. Here \(p\) is the **actual** least prime factor; an arbitrary common sign per p is allowed. This test must not be subtracted again from (7).

To prove (8), use fixed doubling bands \(D<x=\log_Xp\le 2D\) in \((c_0,d_0]\), allowing partial end bands. For squarefree n counted here, pairing at p leaves exactly
\[
                       A(n)=\sum_{\substack{t\mid n/p\\
                                   \sqrt n/p<t<\sqrt n}}\mu(t).
\]
The same comparison as in (1) with \(s=p\), **moving** \(Y=p\), \(P^-(t)>p\), and \(\sqrt X/p<t\le\sqrt X\) gives
\[
 \sum_{p\ {\rm in\ band}}\ \sum_t
 \left|\langle 1_{P^-(n)=p,\ p^2\nmid n,\ t\mid n/p},P\rangle
                     -\frac{V_{p,p}}{\phi(p)\phi(t)}\right|
 \ll D^{1+\nu}\sum_{p\ {\rm in\ band}}\frac{V_{p,p}}{\phi(p)}
      +O_{B,D}(L^{-B}),                                             \tag{9}
\]
where \(V_{p,p}=\prod_{2<q\le p}(1-\phi(p)/\phi(pq))\) over primes q. Here are details for the varying cutoff. Take the bands for l and the cap on \(m_*\) in §2 at scale \(2D\). Use \(d=(1-x)/2-\log_X t+v/2\), \(r\ge-D\). The prime blocks in each polynomial now use p as their upper cutoff, so their supports are bounded by \((4m+6)2D\) with the same factorial cost. In (3) replace the Euler lower endpoint \(X^c\) by \(X^D\), costing at most a fixed factor, and allow \(\lambda=1\). In each combined modulus ptj, p is among its prime divisors; after p is chosen the entire part above p is t. This still costs only a divisor power, both in the ordered slots and in the subsequent packet sums. The maximal excess of \(\log_X(ptj)\) over \(1/2\) is now \(2D+(4m+6)2D\), so the charging argument is unchanged, proving (9). We take \(d_0\) small enough throughout.

The endpoint strips caused by \(\sqrt n\) in place of \(\sqrt X\) are negligible: R97s (2) for \(Y=p\) and the vanishing harmonic width at fixed D suffice, uniformly in p. Large repetitions cost \(o_{X;D}(1)\) even before pairing. By Mertens and the finite product integrals (uniformly on \(D\le x\le 2D\)),
\[
 \frac{L V_{p,p}}{\mathfrak S}=(1+o_{X;D}(1))\frac{e^{-\gamma}}x,\qquad
 \sum_t \frac{\mu(t)}{\phi(t)}
   =\rho\!\left(\frac1{2x}\right)
    -\rho\!\left(\frac1{2x}-1\right)+o_{X;D}(1).
\]
Indeed \(J_{-1}=\rho\), Dickman's function, by the equation preceding (6). The displayed difference is \(O_{\nu}(D^{1+\nu})\) by (6). Since \(\sum_{p\ {\rm in\ band}}1/\phi(p)=O(1)\), (9) and the models give an H-normalized \(O(D^\nu)\) in limsup. Sum the finite geometric progression to prove (8). No uniform assertion for all primes down to 3 at a single X is required here.

Consequently one may replace the odd sum J by its projection onto *any* selected subfamily of least primes between \(X^{c_0}\) and \(X^{d_0}\), provided all rows above \(X^{d_0}\) are kept and the \(O(d_0^\nu)\) error is paid. It is not legitimate to resolve the sign by conditioning further on a chosen order, on another factor of the complementary integer, or on the orientation of an individual near-half division. The unpaid part still includes the signed contributions at **fixed** small orders. We do not infer them from a result for orders growing with \(\log\log X\), from a numerical example, or from an unshifted model.
