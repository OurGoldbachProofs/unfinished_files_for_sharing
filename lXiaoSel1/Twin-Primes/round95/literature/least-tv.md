# R95-L4. The signed least-prime variation with an explicit quadratic error

Paper extension of [L2](marker-tv.md) and [LD32](../long-divisors/coarse.md). Use \(h=+2\) or \(-2\) separately, \(L=\log X\), \(\mathfrak S=2\prod_{\ell>2}(1-1/(\ell-1)^2)\) over primes, \(H=\mathfrak S X/L^2\). Brackets sum over \(X<n\le2X\) with \(n+h\) prime and divide by H. Write
\[
 F(n)=\sum_{d\mid n}\mu(d)(1-2\log_n d)_+^2,\quad
 T_p=[1_{P^-(n)=p}F(n)],\qquad x=x_p=\log_Xp .
\]
These are **signed**, keeping every factor layer and all powers; not prices for just two or three primes. No formalization, priority or twin-prime claim.

## 1. Result

For \(0<a\le .01125,\ \delta=.0225,\ \lambda=.068,\ U_x=1/(2x)\), let \(J(v)=2\int_v^\infty(t-v)\rho(t)dt\), where \(\rho\) is Dickman's function. Put
\[
 E(a)=28.065a^2+2.288\int_0^a\big[J(\delta/x-1)-J(\delta/x)\big]\,dx+
              \frac{180a}{\lfloor U_a-8\rfloor!}.
\]
We obtain
\[
 \boxed{\quad
 \limsup_{X\to\infty}\sum_{3\le p\le X^a}
    \left|T_p-\frac{8x_p}{p-1}\right|\le E(a),\qquad
 E(.0075)<.001888736 .
 \quad}                                                               \tag{1}
\]
All sums with p as index are over primes. The last two terms of E are \(o(a^N)\) for every fixed N as \(a\downarrow0\) by \(J(v)\le4(\lfloor v\rfloor+1)/\lfloor v\rfloor!\) for \(v\ge1\). In contrast with an estimate just on the sum of the \(T_p\), this permits arbitrary choices of the marked primes even after observing the sample.

For example, let \(A_p\) be the bracket on the same p of F restricted to squarefree pairs and triples, and \(V_2,V_3\) their respective full prices. With [LD31](../long-divisors/phase.md), \(B=[1_{\mathbb P}]\),
\[
 \liminf_X\left\{ B+V_2+V_3-
          \sum_{3\le p\le X^a}(A_p-8x_p/(p-1))_+\right\}
             >3.85059995-E(a).                                      \tag{2}
\]
Indeed, on the primes with \(A_p>8x_p/(p-1)\) replace the **whole signed** \(T_p\) by \(8x_p/(p-1)\) plus its error. On all other rows pay the full old positive high-layer allowance (.149400042) once by LD31, and discard the negligible nonsquarefree absolute part by [LD12 §2](../../round89/long-divisors/riesz.md). Use \([F]\to4\). Taking all marks rather than the positive part also gives the fixed cut
\(\liminf(B+V_2((a,1])+V_3((a,1]))>3.85059995-8a-E(a)\), exceeding 3.7887112 at .0075, with intervals in the \(\log_X\) least prime convention. These are alternatives to LD32 or [L3](conditional.md), not further rebates on an already deleted row. In particular an odd-empty, two-fold even profile pays precisely \(8x_p/(p-1)\) at the level of its pair marginal, so the estimate is not an exclusion of that parity obstruction.

## 2. A paired divisor and the good moduli

Start on a fixed compact band \(l\le x\le a\) with \(l>0\). Pair divisors with and without p; the squarefree partner b is composed only of primes strictly larger than p, including \(b=1\). This pairing is valid even for \(p^2\mid n\). Put
\[
 y=\log_X b,\ r=1/2-y,\ H'=r/x,\ W(t)=t_+^2-(t-1)_+^2 .
\]
For \(T_p\), the term of \(\mu(b)\) has weight
\[
 (1-2\log_n b)_+^2-(1-2\log_n(pb))_+^2
       =4x^2 W(H')+O(1/L)
\]
on \(pb\mid n,\ P^-(n)\ge p\), with \(b\le\sqrt{2X}\). Thus one needs to sieve out the primes **below p** only. The \(O(1/L)\) and edge \(b>\sqrt X\) are harmless by the uniform integer estimate in §3 and bounded total harmonic mass on this compact band.

Let \(A=\prod_{\ell\mid b,\ \ell\le X^\lambda}\ell,\ \alpha=\log_X A\). On this test the available sieve exponent is
\[
 z_*=\min(r+\delta,2r+\alpha)-x .                                    \tag{3}
\]
For \(z_*>0\), one may use any positive sieve exponent \(z\le z_*-\sigma\) for a sufficiently small fixed margin \(\sigma>0\). For a squarefree odd sieve modulus e composed of primes below p and \(\log_X e\le z\), let
\(T=\log_X(pbe)=.5+\theta,\ T=y+\log_X(pe)\).
When \(\theta<-\sigma/4\) use BV at the common endpoints. Otherwise \(\theta\le\delta,\ \alpha+\log_X(pe)\ge2\theta+\sigma\).

Here is a refinement of the subset step in LD32, using that **every prime of pe is small**. Aim for \(w=\log_X q_1\ge2\theta+\sigma/2\). First use A to reach
\(m=(2\theta+\sigma/2-\log_X(pe))_+\).
If \(m=0\) start empty; otherwise take one A-prime if it reaches m, or greedily stop at the first crossing, of size at most \(2m\le 2\theta+\sigma\), since \(\log_X(pe)=r+\theta\) and \(r\ge0\). Then add primes of pe singly until the aim is achieved, unless it already holds. Thus
\[
 2\theta+\sigma/2\le w\le\max(\lambda,2\theta+\sigma,2\theta+\sigma/2+a)
      =.068 .
\]
With \(q_2=pbe/q_1\), the three exponents in [Maynard I v2, Thm 1.1, p.3](https://arxiv.org/pdf/2006.06572v2#page=3) are at most
\[
 2T-w\le1-\sigma/2,\qquad 7T+5w\le3.9975,\qquad19T+w\le9.9955 .
\]
Use common endpoints \(X+h,2X+h\) and a sufficiently fine fixed power mesh for \((w,T-w)\), preserving positive margins including the theorem's \(100\epsilon\). For a given modulus \(pbe\), p has only \(O_l(1)\) possible positions since \(p\ge X^l\); the split of factors on either side of p is unique. Select one permissible split into \(q_1,q_2\) per such triple. The total of **absolute** progression errors over the moduli used, with this bounded multiplicity, is \(O_{l,\sigma,C}(X/L^C)\) for any fixed C.

Use [Tao, 254A Supplement 5, Theorem 2 (12)–(13)](https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/) on each p,b separately, as in LD32 §3, with fixed ratio \(v=z/x\) and exact cutoff p, lowering v to a common constant on each of finitely many power cells. Its threshold is uniform with v and the local dimension constants fixed. The tested sequence is \(1_{pb\mid n}1_{\mathbb P}(n+h)\), the main count before sifting is \((\pi(2X+h)-\pi(X+h))/\phi(pb)\), and local factors are \(1/(\ell-1)\) at odd primes below p, zero at 2. Only \(e\mid\prod_{\ell<p}\ell\) is used; equivalently extend with independent Bernoulli events of the prescribed density on other primes up to the level, costing at most \(O(L)\) on the errors. The resulting linear-sieve upper and lower multipliers, relative to \(1/(x(p-1)\phi(b))\) after normalizing by H, are \(e^{-\gamma}\mathcal F(v)\) and \(e^{-\gamma} f(v)\) with \(\gamma\) Euler's constant. The difference is \(2g(v)\), where
\(g(v)=\rho(v-1)/v\) for \(v\ge1\), extended by \(1/v\) for \(0<v\le1\) by sifting to p raised to \(v/2\) and using the ratio 2 upper (zero lower). For any fixed cutoff on v away from 0, the mesh can now be refined and the available positive ratio approached after the X-limit.

## 3. A uniform cover even when \(z_*\le0\)

For \(M=X/(pb)\), count \(M<k\le2M\) with \(pbk+h\) prime and no prime below p dividing k. Here \(M\gg X^{.48875}\). Up to \(R=X^{.243}\) sieve the following residue counts: one at 2, two at odd primes \(\ell<p\), one at the other primes not dividing pb, and zero (omit those primes) at \(\ell\mid pb\). Call the numbers \(\kappa_\ell\); all are \(<\ell\). These are the forbidden residues for k and for \(pbk+h\), the latter being tested up to R. By [Tao 254A, Notes 4, (32), Theorem 30](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/) the count is at most
\[
 M/\mathcal J(R)+O(R^2\log^{O(1)}X),\qquad
 \mathcal J(R)=\sum_{d\le R}\mu^2(d)\prod_{\ell\mid d}\frac{\kappa_\ell}{\ell-\kappa_\ell}.
\]
The CRT error on squarefree d is \(\le2^{\omega(d)}\) before the theorem's \(\tau_3\) factor. Uniformly in p,b one has
\[
 \mathcal J(R)\ge(e^\gamma/\mathfrak S+o_l(1))
             (\log p)(\log R-\log p).                               \tag{4}
\]
To see this, extend the root counts in the same way above R, which does not affect the sum. Factor its coefficients as the Dirichlet convolution of \(1/d,\ 1_{P^+(d)<p}/d\) and a sequence c with local polynomial
\[
 (1+\kappa_\ell Z/(\ell-\kappa_\ell))(1-Z/\ell)^{1+1_{\ell<p}}.
\]
The nonconstant coefficients are \(O(1/\ell^2)\) except at 2 and primes of pb; the latter cost \(O_l(LX^{-l})\) even with a log. Thus \(\sum |c(t)|(1+\log t)=O_l(1)\) and \(\sum c(t)=1/\mathfrak S+o_l(1)\) by the factors at \(Z=1\), including \(1/2\) at 2. After summing the first harmonic factor, its partial sum at \(R/(ts)\) can be replaced by \((\log(R/s))_+\) with error \(O(1+\log t)\). Summing over the p-smooth s gives total error \(O_l(L)\). The remaining nonnegative sum has coefficient \(\sum c(t)>0\) for large X; use \((\log(R/s))_+\ge\log R-\log s\), \(\sum_{P^+(s)<p}1/s\sim e^\gamma\log p\) and normalized log moment \(\sum_{\ell<p}\log\ell/(\ell-1)=\log p+O(1)\). This proves (4).

Relative to the same unit \(1/(x(p-1)\phi(b))\), this unconditional upper multiplier is \(\le e^{-\gamma}/(.243-x)+o_l(1)<5/2\). Its lower counterpart is zero. Comparing to \(e^{-\gamma}\) in either direction, the **sum** of the two nonnegative errors costs at most \(2g_0(v)\), where
\[
 g_0(v)=
 \begin{cases}
 5/4,&v\le0,\\
 \min(5/4,g(v)),&v>0 .
 \end{cases}
\]
For \(v\le .8\) use only the integer bound, and otherwise the linear bound. In particular no singular \(1/v\) cost is used at the crossing. The grid argument of §2 now applies up to the wall.

## 4. Returning to all the individual p

At fixed p in the compact range, the signed and unsigned measures \(\mu(b)/\phi(b),\mu^2(b)/\phi(b)\) of the rough b in \(t=\log_p b\) converge to \(d\rho(t)\) and \(\delta_0+\omega(t)dt\) as in LD32 §3, where \(\omega\) is Buchstab's function. This limiting integration is uniform as p varies: only \(O_l(1)\) primes can enter a b, and each fixed product box uses the uniform prime harmonic estimate on powers bounded away from 0. Cell boundary strips shrink uniformly by these same estimates, keeping the atom \(b=1\) separately. The argument also applies to A and \(b/A\) on disjoint prime ranges. Thus it needs no equidistribution of an arbitrary selected subset of marks. The common baseline \(e^{-\gamma}\) gives, for each p, by \(t=U_x-H'\),
\[
 \frac{4x e^{-\gamma}}{p-1}\int_{0^-}^{U_x} W(U_x-t)\,d\rho(t)
  =\frac{8x+4xe^{-\gamma}(J(U_x)-J(U_x-1))}{p-1} .
\]
This follows by the difference of two integrals in LD32 §3 and applies uniformly up to errors \(o_l(1)/(p-1)\). Now sum the upper and lower errors according to the sign of each actual p deviation. For a fixed common v both are nonnegative expenses, with roles interchanged when \(\mu(b)\) changes sign. Wherever each sign has density \(\le c_0=.286\) charge their **sum** times \(c_0\), not twice that. This is legitimate separately for every p before using prime harmonic integration on its majorant. The absolute progression errors were summed in §2. By LD32 §4 each sign has this density bound in t for \(t\ge6\).

* If \(r+\alpha\ge\delta\), then \(v=H'+\delta/x-1\ge1\). Enlarge the costs for \(t\ge6\) to all \(H'\ge0\). After omitting the common \(1/(p-1)\), this gives
\[
 8xc_0\int_0^\infty W(h')g(h'+\delta/x-1)dh'
     =2.288x\big(J(\delta/x-1)-J(\delta/x)\big),
\]
by \(g=-\rho'\) there. For \(t<6\), unsigned mass \(\le7\), \(W(h')\le2h'\), and \(\rho(v-1)\le1/\lfloor U_x-8\rfloor!\); hence this costs at most \(112x/\lfloor U_x-8\rfloor!\). The baseline correction \(4xe^{-\gamma}J(U_x-1)\) is at most \(68x/\lfloor U_x-8\rfloor!\) by the factorial tail and \(U_x\ge44\).
* If \(r+\alpha<\delta\), then \(\log_X(b/A)>.4775>6\lambda\). The two signs of \(b/A\) each have density at most \(c_0/\lambda\) in \(\log_X(b/A)\), whose differential in absolute value at fixed A is \(x\,dH'\). With \(s=\alpha/x\), the unsigned A mass is bounded by \(\delta_0+1_{s\ge1}ds\); \(v=2H'+s-1\). Thus the expense, again before \(1/(p-1)\), is at most
\[
 \frac{8c_0 x^2}{\lambda}
 \int_0^\infty W(h')\left(g_0(2h'-1)+\int_1^\infty g_0(2h'+s-1)ds\right)dh'
 \le 56.13x^2 .
\]
In the first term use \(W=h'^2\) below 1 and \(W=2h'-1\) above it, for a cost \(\le5/12+e^\gamma/2\). In the second term use \(W\le h'^2\); reversing the two integrations gives \(\le\int_0^\infty v^3g(v)dv/24=(1/3+9e^\gamma/2)/24\), using the Dickman moments in LD32. The estimates use \(7/4<e^\gamma<1.8\).

Prime harmonic integration \(dx/x\) gives (1) for the compact band. Near zero, the sum of the absolute original rows with \(P^-(n)\le X^l\) tends to zero as \(l\downarrow0\) after the X-limit by LD12 (1),(5); the proposed main tends to zero there too. This proves the stated full variation.

## 5. Check

[least_tv.py](least_tv.py) uses rational harmonic and atanh bounds for the Euler constant, then LD32's left-mesh Dickman recurrence at \(1/4000\). For \(v=\delta/x-1\) use \(J(v)-J(v+1)=2\int_v^\infty \min(t-v,1)\rho(t)dt\). Round v down, the increasing factor at right endpoints, and Dickman at left endpoints; after 14 use \(2\int_{14}^\infty\rho(t)dt\le60/14!\). This charge is nondecreasing in x, so use 2000 right endpoints in x. At .0075 the two leading upper prices are .00157865625 and .000310078873; the factorial term contributes \(<10^{-15}\). A separate real-row test uses a deliberately enlarged cutoff \(1/6\) to compare the paired weights including repeated marks, not to estimate distribution at .0075.
