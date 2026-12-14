# R97z.6 · A fixed positive power in a smooth cutoff, without changing Y

## 1. Statement

Use \(h=\pm2\) separately, \(X<n\le2X\) (written \(n\sim X\)),
\(P=1_{\mathbb P}\), \(L=\log X,\ \ell=\log L,\ v_d=\log_X d\),
\(\mathfrak S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=\mathfrak S X/L^2\),
\(\pi_h=\sum_{n\sim X}P(n+h),\ b_X=L\pi_h/X\). Keep
\[
  Y=X^c,\qquad c\to0,\qquad cL/\ell^2\to\infty .
\]
In particular **the original** \(Y=\exp(L^\kappa)\) for any fixed
\(0<\kappa<1/3\) is allowed. Take exactly the smooth f in
[R97r](smooth.md); as in [R97y](deconvolve.md) put
\[
 \begin{gathered}
 R(r)=\sum_{e\mid r}\mu(e)f(v_e),\qquad
 C^*(q)=\mu(q)\left(\sum_{r\mid q}R(r)^2-2\right),\\
 U_X=H^{-1}\sum_{n\sim X}P(n+h)(-1)^{\Omega(n)}R(n)^2,\qquad
 \mathcal K_f=g*g,\quad g=-f'\quad\text{on }[0,\infty),\\
 J_f=-\mathcal K_f'(.5)\in[5.0264068087069991,5.0264068087069992].
 \end{gathered}
\]
The last interval comes from [LD66 §5](../long-divisors/rough-window.md).

Let F be a fixed smooth increasing (nondecreasing) step, equal to 0
on \(x\le1/2\) and to 1 on \(x\ge1\). Write
\(m_F=\int_0^1(1-F(t))dt=\int tF'(t)dt\).
For example take \(F'\) proportional to
\(\exp(-1/((t-1/2)(1-t)))\) on \((1/2,1)\), zero otherwise;
then \(m_F=3/4\). Define
\[
 \mathcal M_F(\eta)=\frac1H
 \sum_{\substack{qm\sim X,\ \mu^2(qm)=1,\ P^-(qm)>Y\\q\ {\rm composite}}}
 C^*(q)F\left(\frac{v_q-.5}\eta\right)P(qm+h).
\]
There exists an absolute \(\eta_0>0\) such that, uniformly for
\(c\le\eta\le\eta_0\), **including fixed positive** \(\eta\),
\[
 \boxed{\displaystyle
 \mathcal M_F(\eta)=U_X+b_X\big(\mathcal K_f(.5-c)-J_f m_F\eta\big)
                                   +O_{f,F}(\eta^2).}                \tag{1}
\]
Only
\(q>X^{.5+\eta/2},\ m<2 X^{.5-\eta/2}\)
occur, and \(m=1\) is still included. Every prime q in that support
would have \(R(q)=R(1)=1\) and \(C^*(q)=0\) exactly. This is a
**changed cutoff**, not a sharp-cutoff assertion at a fixed power.
In particular, for the actual hard lower limit \(\sqrt X\) let \(M(0)\)
denote the sum of [R97z.3](first-term.md). Then
\[
 M(0)-\mathcal M_F(\eta)
      = b_X J_f m_F\eta+O_{f,F}(\eta^2).
\]
On taking X large this is strictly positive for every sufficiently
small fixed \(\eta>0\), even on the same original rough sample.
The shift-prime test has not been relaxed. Both the upper price and
the sufficient target move, so this is not a net gain against the
twin-prime threshold.

The main point is the following strip estimate. For fixed real
\(W\in C_c^\infty([-1,1])\) write
\[
 \mathcal T_\eta(W)=\frac1H
    \sum_{\substack{qm\sim X,\ \mu^2(qm)=1\\P^-(qm)>Y}}
      C^*(q)W\left(\frac{v_q-.5}\eta\right)P(qm+h).
\]
We will show
\[
 \begin{split}
 \mathcal T_\eta(W)
   &= \frac{\pi_h V(Y)}H\sum_{P^-(q)>Y}
       \frac{C^*(q)}{\phi(q)}W\left(\frac{v_q-.5}\eta\right)
        +O_{f,W}(\eta^2)\\
   &= b_X J_f\eta\int W(t)\,dt+O_{f,W}(\eta^2),\qquad
 V(Y)=\prod_{2<p\le Y}(1-1/(p-1)).
 \end{split}                                                       \tag{2}
\]
No Hughes input is used. Absolute values on the individual original
q summands, or differentiating a bound in a sharp endpoint, would
not give this result.

## 2. Combine the assignments of every small label before bounding

Write \(Z=X^\eta\), and let s be the entire product of primes of n
in \((Y,Z]\). Initially n is squarefree. Write \(n=sdk\),
\(P^-(dk)>Z\), with d the part of q above Z. For a fixed ordered
splitting d,k, all assignments of the primes of s to q can be made on
the **same n**, giving the coefficient
\[
 C_s(d)=\sum_{r\mid s} C^*(rd)W((v_{rd}-.5)/\eta).
\]
It vanishes off \(.5-\eta-v_s\le v_d\le .5+\eta\). In particular
the assignment cannot be made after taking absolute values in q.

Choose a compact smooth extension of f to the left and use transforms
with phase \(e(x)=e^{2\pi i x}\). For real frequencies \(\xi,\zeta,t\)
write
\[
 Z_p(\xi,\zeta)=1+(1-e(\xi v_p))(1-e(-\zeta v_p)).
\]
With the measure
\(\widehat f(\xi)\overline{\widehat f(\zeta)}d\xi d\zeta
             -2\delta_{(0,0)}\), the integral of
\(\prod_{p\mid q} Z_p\) is \(\sum_{r\mid q}R(r)^2-2\) on
squarefree q. Integrating also against \(\widehat W(t)dt\) therefore
gives \(C_s(d)\) from the integrand
\[
 \mu(d)e(t(v_d-.5)/\eta)\prod_{p\mid d}Z_p
         \prod_{p\mid s}\left(1-e(tv_p/\eta)Z_p\right).             \tag{3}
\]
This holds also for nonsquarefree d by the zero factor.
Write \(T=2+|\xi|+|\zeta|+|t|\) within these integrals, and set
\[
 A_s=\prod_{p\mid s}\min(6,C T v_p/\eta),\qquad
 B_d=\prod_{p\mid d}(1+\min(4,C T^2 v_p^2)).
\]
For an absolute sufficiently large C the absolute value of (3)
is at most \(A_s B_d\). These weights are bounded by fixed divisor
powers independently of all frequencies. Any polynomial cost in T
is integrable against the total variations.

Two elementary Euler estimates, uniform in \(c\le\eta\le\eta_0\), are
\[
 \sum_s\frac{A_s}{\phi(s)} e^{v_s/\eta}\ll T^{O(1)},\qquad
 \sum_{P^-(d)>Z,\ P^+(d)\le X^\nu}\frac{B_d}{\phi(d)}
               \ll T^{O(1)}\nu/\eta \quad(\eta\le\nu\le1).           \tag{4}
\]
Here s is always squarefree supported in \((Y,Z]\); the sums include
1. In the first product every exponential factor is \(\le e\);
sum \(T v_p/(\eta p)\) below \(X^{\eta/T}\) by log-weighted
Mertens and \(O(1/p)\) above it through Z. The extra cost in the
second estimate is handled by the same split at \(X^{1/T}\);
the ordinary Euler product on \((Z,X^\nu]\) contributes \(O(\nu/\eta)\).
Both arguments remain valid if the lower splitting point is below
2. These estimates would not be uniform with \(1+|Z_p|\) in
place of the last, differenced factor of (3).

## 3. Large s, repetitions and the target model

The factor \(v_s>\sqrt\eta\) can be discarded at a cost
\(O_{f,W,A}(\eta^A)\) for every fixed A. On the true rows, take
absolute values **now**, after (3). Sum over the d choices on each
squarefree n. Their contribution before the frequency integration
is bounded by
\[
 e^{-1/\sqrt\eta}\prod_{p\mid n}H_p,\qquad
 H_p=\begin{cases}
 e^{v_p/\eta}\min(6,CTv_p/\eta), &Y<p\le Z,\\
 6, &Z<p\le 2X.
 \end{cases}
\]
The 6 in the second line pays both choices, in d and in k.
If n has j primes leave its largest prime l free, \(n=ml\).
Then \(l\ge X^{1/j}\), and we pay \(H_l\le6e\). As in
[R97z.3 §4](first-term.md), the two-root upper sieve on \(l,ml+h\)
costs \(\ll j^2 H/\phi(m)\). Use \(j^2\ll 2^{\omega(m)}\)
and sum this positive Euler product on m. For the small primes
use (4) with doubled coefficients, for the others use
\(\prod_{Z<p\le2X}(1+12/(p-1))\ll \eta^{-12}\).
The cost in H units is
\(O(e^{-1/\sqrt\eta}\eta^{-12}T^{O(1)})\) as required, including
when \(\eta\) is fixed.

On \(v_s\le\sqrt\eta\) we can now allow all d,k with
\(P^-(dk)>Z\), since repeats in dk have support \(O(X/Z)\).
For this and other repeat estimates, the total coefficient on an
integer before normalization is bounded by fixed divisor powers,
and Cauchy with divisor moments gives any required power saving in L.

For the new rows the comparison term is
\[
 \mathcal D_\eta=
 \frac{\pi_h}H\sum_s\frac{V_s(Z)}{\phi(s)}
                \sum_{P^-(d)>Z}\frac{C_s(d)}{\phi(d)},\qquad
 V_s(Z)=\prod_{2<p\le Z}\left(1-\frac{\phi(s)}{\phi(sp)}\right).    \tag{5}
\]
Uniformly \(LV_s(Z)\ll1/\eta\), as in R97z.3 §1. The same
large-s truncation is valid in (5) by (4) and \(v_d\le .5+\eta\).
Notice that the probabilities for p already in s are \(1/p\),
not \(1/(p-1)\).

In fact (5), **with every s**, agrees with the model of (2)
to \(O_A(L^{-A})\). Expand \(C_s(d)\), fix \(r\mid s\), and sum
the other labels in s. For \(Y<p\le Z\) not in r the local sum is
\[
             1-\frac1{p-1}+\frac{1-1/p}{p-1}
                      =1-\frac1{p(p-1)} .
\]
For \(p\mid r\) it is \((1-1/p)/(p-1)=1/p\).
Thus the coefficient multiplying \(C^*(rd)W((v_{rd}-.5)/\eta)\)
is \(V(Y)/\phi(rd)\) up to relative \(O(L/Y)\), before
\(\pi_h/H\). Each q supported above Y is recovered uniquely.
The absolute cost of this restoration, allowing fixed divisor
powers in the harmonic sum on \(q\le X\), is at most a fixed log
power times \(L/Y\).

## 4. Payment with the entire small record attached

We prove
\[
 \frac1H\sum_{\substack{s\\v_s\le\sqrt\eta}}\sum_{P^-(d)>Z}
 |C_s(d)|\left|\sum_{sdk\sim X,\ P^-(k)>Z}P(sdk+h)
                      -\frac{\pi_h V_s(Z)}{\phi(sd)}\right|
                  \ll_{f,W}\eta^2.                               \tag{6}
\]
The d range here is the support interval in §2. It is important
that the absolute value on the left concerns the coefficient
**after** all assignments of s, not the original individual q's.
Write \(\sigma=v_s\le\sqrt\eta\). Group s by
\(j\eta\le\sigma<(j+1)\eta\) for integers \(j\ge0\).
In all estimates use (3)–(4) before integrating in the frequencies.
In particular the sum of \(A_s/\phi(s)\) for these s is
\(O(e^{-j}T^{O(1)})\).

Use the same block polynomials as [R97z.3 §§1–3](first-term.md),
now on the odd primes up to Z in k. Take \(N=\lceil\eta^{-1/2}\rceil\),
\(T_1=U_1,\ T_i=U_i-U_{i-1}\) up to N, and
\(Z_1=U_1,\ Z_i=V'_i+V'_{i-1}\) for \(i>1\).
Then \(Z_i\ge |T_i|\); conditional on an odd modulus l, use
the independent probabilities
\(\phi(l)/\phi(lp)=1/p\) for \(p\mid l\), \(1/(p-1)\) otherwise.
They give \({\bf E}_l Z_i\ll b_i/(\eta L)\) for
\(b_1=1,\ b_i=(C/i)^{2i}+(C/(i-1))^{2i-2}\), i greater than one.
Use \(V'_N\) to bound the last tail after \(U_N\), with the
corresponding estimate \(\ll (C/N)^{2N}/(\eta L)\).
All polynomial divisors e are squarefree, \(\le Z^{4i+6}\) at
stage i, and their coefficients are bounded by an absolute constant.
For \(l=sd\) the empty probability is \(V_s(Z)\).

Put
\[
 \Delta=\Delta_{ij}=(j+4i+10)\eta,\qquad \theta=10000\Delta .
\]
Take the fixed \(0<\rho<\min(.001,\xi/40)\) of
[R97z.4 §4](prime-tag.md). Choose \(\eta_0\) sufficiently small
that \(\sqrt\eta\), \(Z\)'s exponent and \(\theta\) are all
\(<\rho/4\), and that all fixed upper margins in R97z.1 are
respected. This is possible since \(\Delta_{ij}=O(\sqrt\eta)\)
for the indices used here. We have
\[
        sde\le X^{.5+\Delta},\qquad \Delta L/\ell\to\infty .
\]
For clarity [R97z.1 (1)–(3)](moving-wall.md) and
[R97z.4 (1)](prime-tag.md) hold uniformly here even though
\(\Delta\) can be fixed small. In their proofs, upper restrictions
on \(\Delta\) are finitely many strict constant requirements, including
a fixed initial distribution range, fixed log-base-X gaps and
the upper bound on the tag size. Lower margins require only
\(\Delta L\) larger than a prescribed constant times \(\ell\).
In z.4, the hypotheses on the Fourier and conductor savings are
met since \(\log R\ge10000\Delta L-O(1)\).
Neither proof invokes a small-oh supplied only for moving widths.
This argument uses the **proofs**, not uniformity deduced merely
from a conclusion stated for \(\Delta=o(1)\).

For a d with a prime tag in \([X^\theta,X^\rho]\), use z.4 (1)
directly on P at \(sde\). As in z.4 §4, if there is no such tag
write
\[
              d=AB,\qquad Z<P^-(A),\quad P^+(A)<X^\theta,\quad
                        P^-(B)>X^\rho
\]
(with the empty product permitted). If \(A\ge X^{\rho/2}\),
a prefix reaching \(X^{\rho/2}\) has exponent at most \(\rho\),
so use the same fixed-margin Maynard I Theorem 1.1 estimate,
putting this prefix in the first slot and the rest of \(sde\)
in the second. In all such applications each modulus has only
divisor-power splitting cost, including s and e even when they
share primes. The same applies to the remaining uses of absolute
distribution. All \(O(L)\) possible stages and record classes
together thus cost an arbitrarily small power of \(1/L\).
The common endpoint shifts by h cost \(X^{o(1)}\) rows in raw units.

For \(A<X^{\rho/2}\) the B interval, before imposing its roughness,
has log length \((2\eta+\sigma)L\le(j+3)\eta L\).
We have \(B_d\ll_\rho B_A\) since B has boundedly many primes.
Use z.1 (1) on \(F_\Delta=P+E_\Delta\) at \(sde\) with \(T_i\)
on k. To change back to P the excess model mass is
\(\ll\Delta^2 X/L\) times the relevant density. Its total normalized
charge in the present i,j class is at most a constant times
\[
 L\Delta^2\ \frac{b_i}{\eta L}\
    e^{-j}\ \frac{\theta}{\eta}\ (j+3)\eta\ T^{O(1)}
 \ll e^{-j} b_i (j+3)(j+4i+10)^3\eta^2\,T^{O(1)}.                  \tag{7}
\]
Indeed the s and A factors are (4); the \(1/\phi(B)\) mass
is \(\ll_\rho(j+3)\eta\) by R97z.3 (6) and a rough upper sieve.

For the actual \(E_\Delta\) charge first use positivity, relaxing the
B roughness to the \(U_1\) upper polynomial at \(X^\rho\) and the k
weight to \(Z_i\). No further B selection remains. Only now expand
the two polynomials, with \(r\mid B,\ r\le X^{10\rho}\), and \(e\mid k\).
For fixed s,A,r,e the modulus is \(sAre\,D\), where \(D=B/r\) runs
in a **free odd interval**. We have \(sAre\le X^\xi\) and
\(X^{.48}\le D\le X^{.5+\xi}\). Thus z.1 (3) applies, with
only fixed divisor-power losses on the outer modulus, not on D.
The model restores \(Z_i\) with conditional probabilities at
\(l=sAB\), so that even a prime shared by B and e is allowed.
Use \(\phi(sAB)\ge\phi(s)\phi(A)\phi(B)\) and the signed upper
polynomial harmonic bound z.3 (6). The resulting charge is again
bounded by (7) plus an arbitrary log saving.

Sum (7) and integrate its polynomial T factor. The terminal tail
\(V'_N\) on both sides of (6) costs
\(\ll_f (C/N)^{2N}/\eta^2\) plus arbitrary log savings: on the
actual side bound P by \(F_{\Delta_{Nj}}\) on all d, apply
z.1 (1), and use (4) with \(\nu=1\). The bound is \(O(\eta^2)\).
This proves (6), and with §3 proves the first equality of (2).

## 5. From smooth annuli to a long sum at a fixed power

The cumulative model in (2), with \(1_{v_q\le t}\) in place of W,
equals
\[
                  -b_X\mathcal K_f(t-c)+O_f(c^2)
\]
uniformly for \(.45\le t\le .55\). Indeed this is the ordinary
part of [R97z.3 (9)](first-term.md) and [R97z.4 §4](prime-tag.md):
the continuum estimate is uniform for t in this compact interval,
and only ordinary prime reciprocal measures are used after (9).
The condition on \(\Lambda c\) in z.4 is not needed to evaluate
this **model**. Keep \(b_X\) as before. Integrating against
\(-dW((t-.5)/\eta)\) costs \(O_{f,W}(c^2)\); the smooth main term
gives \(b_X J_f\eta\int W+O_{f,W}(\eta(\eta+c))\). Since
\(c\le\eta\), (2) follows.

Apply this with \(W(t)=F(2t)-F(t)\), supported in \([1/4,1]\).
Its integral is \(m_F/2\), by subtracting the two integrable
complements on the positive half-line. Therefore
\[
       \mathcal M_F(\eta/2)-\mathcal M_F(\eta)
                  = b_X J_f m_F\eta/2 + O_{f,F}(\eta^2)
\]
whenever \(2c\le\eta\le\eta_0\). Stop halving at
\(r\in[c,2c)\). At this scale integrate the sharp formula
[R97z.4 (2)](prime-tag.md) for \(\lambda=tr/c\) against
\(F'(t)dt\): the actual sum is exactly \(\mathcal M_F(r)\),
and Taylor expansion gives (1) at r with \(O_{f,F}(c^2)\) error.
Telescoping and summing the **geometric** errors proves (1).

For example, with the symmetric derivative above, on first taking
X large at fixed \(\eta\), and then \(\eta\downarrow0\), the signed
part removed from \(M(0)\) divided by \(\eta\) tends to
\((3/4)J_f=3.769805106530249\ldots\) (the same conclusion holds
with limsup or liminf in X). Equivalently the slope is recovered
along every allowable sequence \(\eta\to0\). The constants in the
quadratic error are not evaluated, and this statement does not
authorize fixing a numerical \(\eta\) without bounding them.
In particular it does not count a positive term removed from a
signed remainder as a gain on the original sufficient test.
