# R6 red audit: what a low capped moment and no twins would force

Paper only. The lower inequalities below are consequences of earlier sieve inputs; the upper tests that would force twins are **open**. All quantities refer to actual arithmetic, not synthetic marginals. See [cap-check.py](../../round05/lead/cap-check.py) for rational outward checks; run **py -3 -B cap-check.py**. The key new comparison is §4.

## 1. Common scales

Keep the [R5 genuine rows](../../round05/lead/adaptive-debit.md): \(m\in I=(X,2X]\), \(n=m+2,\ L=\log X,\ S=2\prod_{p>2}(1-(p-1)^{-2}),\ M_0=X/L,\ H=SM_0/L\). Write \(R_a(v)=1_{P^-(v)>X^a}\), \(\lambda(v)=(-1)^{\Omega(v)}\), \(E_j(a)=\{m\in I:R_a(m)=1,\Omega(m)=j\}\), \(N(F)=\#\{m\in F:n\text{ prime}\}\), \(B=N(E_1(.175))\), \(b=B/H\). Let \(E=E_2(.175)\cup E_3(.175)\). For each prime \(q=P^-(m),u=\log_Xq\), put
\[
 \mathcal H_q=\{h:qh\in E,\ P^-(qh)=q\},\quad M_q=|\mathcal H_q|,\quad
 w_q=M_q/M_0,\quad x_q=\frac{\sum_{h\in\mathcal H_q}\Lambda(qh+2)}{SM_q}.
\]
Omit empty rows. Use \(K=2.4\) and the **normalized**, distinct, ordered leave-one-out statistic
\[
 J=\frac1{S^2 M_0}\sum_q\sum_{h\in\mathcal H_q}
 \Lambda(qh+2)\min\!\left(KS,\frac1{M_q}\sum_{h'\in\mathcal H_q,\ h'\ne h}\Lambda(qh'+2)\right).
\]
As in R5, \(J=\sum w_q g(x_q)+o(1)\), \(g(x)=x\min(x,K)\). Adding the current output costs \(O(\sqrt X L^2)\) before normalization. Likewise any fixed band of \(\sum w_q x_q\) is the corresponding count of true prime hits divided by H, up to \(o(1)\), by the prime-power bound and the upper sieve on the total. None of this is an independence claim.

Here are the inputs used:
\[
 \sum w_q\longrightarrow C<2.154884,\quad
 \sum w_q x_q\ge T-b+o(1),\quad T=2.70230,\qquad
 \sum w_q(x_q-f_*(u))_+=o(1),\quad f_*(u)=\max(10/3,2/(1-u)).                \tag{1}
\]
In the last formula we may omit \(q>\sqrt X\) by the [thin-endpoint bound](../../round03/repository/factorial-moment.md). Use the [R4 uniform estimate](../../round04/lead/handoff.md) on each fixed band with the selector of the excess rows, refine the partition and discard the endpoint. This gives no pointwise bound on an individual row. For the new T, stop [R6 lead §2](../lead/rough-parity-gate.md) already at .175, subtracting \(4\log(14/11)\) from \((7/2)\log 3\). Remove the four- and five-factor shells by the [R2 upper sieve](../../round02/repository/pascadi-upper.md) at coefficient \(10/3\): a prime factor of exponent at most \(1/4+o(1)\) is available, the cutoff is stronger than .156 and six factors cannot occur. By [R2 masses](../../round02/lead/two-shell-independent.json) the resulting lower constant is at least
\[
 (7/2)\log 3-4\log(14/11)-(10/3)(.0531863377+.0002715401)>2.7023018.
\]
All endpoint sieve coefficients mean limits from inside the admissible range.

## 2. Tangents, concentrations and a middle-band phase

For \(0\le r<K,\ f\ge K,\ r^2\ge f(2r-K)_+\),
\[
 g(x)\ge 2rx-r^2-(2r-K)_+(x-f)_+,\qquad x\ge0.                \tag{2}
\]
Indeed the gap below K is a square; above K it is affine up to f, with the possible further loss displayed. On \(x\le t<r\) we may add \((r-t)^2\) on the right. For \(f=4\) this works up to \(r=1.45\), and for \(f=10/3\) up to \(r=1.55\). In particular (1) and \(r=1.254\) give
\[
 J+2.508 b\ge3.38877+o(1).                                  \tag{3}
\]
This slightly strengthens the tangent of slope 2.4. It is **not** an upper bound on J.

Assume now \(b=o(1)\) and \(J\le3.44+o(1)\) along a sequence. On \(.2<u\le.4\) the limiting mass is \(W=\log4+c_3(.2)-\log(3/2)>1.3869\) by the ordinary prime-product mass formula in [R6 §3](../lead/rough-parity-gate.md). Taking \(r=1.4,\ t=1.1\) in (2) shows that the total mass of rows at \(x\le1.1\) is at most
\[
 (3.44-2.8T+1.96\cdot2.154884)/.09+o(1)<1.0793+o(1).
\]
Thus over \(.307\) mass in this middle band must have \(x>1.1\). Its whole weighted mean must exceed 1.11 with fixed slack: otherwise use \(r=1.11\) there and 1.43 elsewhere, giving \(J\ge2(1.43)T-1.43^2 C+.32^2W+o(1)>3.464+o(1)\). Restrict [R5 red §1](../../round05/red/phase-and-rigidity.md)'s fifth-root test V to this band. Product BV on the fixed subpopulation gives the same rough-output upper coefficient \(4(1+I_*)<4.59\), and the six-factor alias has favorable sign. Therefore \(V/H\ge(5\cdot1.11-4.59)W+o(1)>1.33+o(1)\).

There is a weaker, **J-free** consequence for a wider middle band \(F=\{m\in E:.20<u\le.475\}\). Stop R6 §2 at .20. The five-factor endpoint costs \(O(X/L^5)\). For four factors use \(c_4(a)\le(1-4a)^3/(4!3!a^3(1-3a))\) at \(a=.20\) by simplex volume and concavity of log on the simplex. For \(u>.475\) all inputs are semiprime, of relative mass \(\log(21/19)\), costing at most 4 per unit by (1). Consequently
\[
 N(F)/H+b\ge(7/2)\log 3-4\log(3/2)-(10/3)c_4(.20)-4\log(21/19)+o(1)>1.765+o(1).
\]
The mass \(W'= \log4+c_3(.2)-\log(21/19)\) gives a forced mean above 1.043 for \(b=o(1)\). Put \(\psi=\pi(\Omega(n)-1)/2\). Since \(2\cos\psi+\cos(2\psi)\) is 3 on the prime class and at least -1 elsewhere, we also obtain
\[
 H^{-1}\sum_{m\in F}R_{.2}(n)(2\cos\psi+\cos(2\psi))+4b
 \ \ge\ 4\cdot1.765-(10/3)W'-(2/3)\log((3/2)/(21/19))+o(1)>1.215+o(1).
\]
For this rough-output upper bound reuse R4's positive majorant: even though its nominal large sieve threshold is \(D^{1/2}\), the first odd Rosser test requires \(p_1^3<D\). Thus it counts **every** \(R_{.2}(n)\) when the exponent of D is strictly below .6. Use coefficient \(10/3\) up to \(u=.4\), and 4 thereafter. This test exposes a necessary bias; with \(R_{.2}\), its positive class apart from a negligible endpoint already isolates primes.

## 3. A purely multiplicative double test, retaining real composites

For \(1/4\le a,\beta<1/3,\ 0\le d<1\) define
\[
 W_{a,\beta,d}=\frac1H\sum_{m\in I}R_a(m)R_\beta(n)\,(\lambda(m)+d)\frac{1-\lambda(n)}2.
\]
Only prime and three-factor n survive, including multiplicities. For prime n their contribution is \((1+d)T_a/H-2b-2C_{3,a}/H\), with \(T_a,C_{3,a}\) as in [R6 lead](../lead/rough-parity-gate.md). A three-factor n contributes at worst \(-(1-d)\). Reverse [R2](../../round02/repository/pascadi-upper.md) on those n, with residue \(+2\) on the product instead of \(-2\), to bound their total with rough m by \((10/3)c_3(\beta)H+o(H)\). The same first cubic test as above includes all rough m; the least prime is \(\le(2X+2)^{1/3}\), the other two factors have bounded multiplicity and the fixed endpoint shifts change \(O(1)\) counts. In particular
\[
 W_{a,\beta,d}+2b\ \ge\ (1+d)\mathcal L(a)-(20/3)c_3(a)-(1-d)(10/3)c_3(\beta)+o(1)
 \quad(1/4\le a<4/15).                                      \tag{4}
\]
Here \(\mathcal L\) is R6 lead (3). This yields \(>.0155+o(1)\) for \((a,\beta,d)=(.25,.30,0)\) and \(>.00514+o(1)\) for \((.26,.29,.03)\). In both cases a **nonpositive upper bound** would suffice. The sign is at least compatible with a factorized heuristic: on all \(R_a(m)\) the sum of \(\lambda(m)+d\), divided by \(M_0\), tends to \((1+d)\log((1-a)/a)-(1-d)(1+c_3(a))<0\). This does not establish the same sign after restricting n. Extending \(\mathcal L\) to .30 or .32 here would be invalid; §4 does not do so.

## 4. Joint test at equal roughness, without a sign hypothesis

Let \(W_a=W_{a,a,0}\) and \(X_a=\sum_{u>a}w_q x_q\). The key one-sided comparison, valid for \(.25\le a<1/3\), is
\[
 X_a\le W_a+b+10c_3(a)+o(1).                              \tag{5}
\]
Indeed for prime n the W sum is \(X_a-b-2C_{3,a}/H+o(1)\) (at .25 the quartic endpoint is negligible). The *additional* three-factor n have cost bounded by \((10/3)c_3(a)\) as in §3. No term in this comparison requires a distribution theorem on two prime coordinates at once.

Apply (2) with \(r=l\) on \(u\le a\), \(r=h\) on \(u>a\), \(0\le h\le l\le1.55,\ h\le1.45\). For the lower band \(f=10/3\) is available; take \(f=4\) elsewhere. With \(C_H=\log((1-a)/a)+c_3(a)\), \(C_L=C-C_H\), equations (1) and (5) give
\[
 \boxed{\,J+2(l-h)W_a+(4l-2h)b\ \ge\
 2lT-l^2 C_L-h^2 C_H-20(l-h)c_3(a)+o(1).\,}               \tag{6}
\]
These are signed comparisons on the very same interval, not savings added from incompatible upper certificates. Examples:
\[
 \begin{array}{c|c|c}
 a&(l,h)&\text{forced lower inequality}\\ \hline
 .30&(1.45,.95)&J+W_{.30}+3.9b\ge4.1233+o(1)\\
 .32&(1.55,.55)&J+2W_{.32}+5.1b\ge4.7184+o(1).
 \end{array}
\]
Thus \(J\le3.6,\ W_{.30}\le.50\) jointly suffice; alternatively \(J\le4,\ W_{.32}\le.35\) jointly suffice. Neither pair has been proved. The leave-one-out cap here is still 2.4, not the raw square. The signed statistic is **not** a covariance with its mean silently removed. At .32 the three-factor component is very small but genuine; the condition is concomitantly close to a prime-hit comparison.

For a direct link to R6 lead let \(A=D_{.25}/H\) use only actual prime n. Then (5) improves to \(X_{.25}\le A+b+.98148+o(1)\). With \(l=1.4,\ h=1.1\), \(C_L<.909052,\ C_H<1.245834\), this gives
\[
 J+.6 A+3.4b\ge3.68835+o(1).
\]
Under \(b=o(1),\ J\le3.44+o(1)\), it forces \(A>.4139\), and therefore \(W_{.25,.27,0}>.1358\) by the same reverse three-factor bound. This is stronger than the unconditional sign bias under the extra J ceiling, not a deduction of that ceiling.

## 5. Failure checks

* The available unconditional upper estimates on J remain far above 3.44. For instance the abstract assignment \(x=y=4/3\) on all rows, no higher shells, \(b=0\), obeys the *displayed* total and envelope constraints in (1) and the R5 low-row inequalities, as well as the .25 lower bound. It has \(J\sim(16/9)C>3.8\). This is only a consistency check on those inequalities, not a model of the primes or of every additional mark.
* Symmetrizing does not automatically give cancellation. On both rough inputs the quantity \((\lambda(m)+\lambda(n))/2-\lambda(m)\lambda(n)\) takes values \(+1,-2,0\) on opposite, doubly negative and doubly positive signs. If T counts a prime coordinate in either orientation and U counts a triple in either orientation, the claimed lower comparison \(Q\ge T-2U-4B\) is false on a prime/triple pair: \(-2<-1\). A different polynomial \((1+\lambda(m)+\lambda(n)-3\lambda(m)\lambda(n))/4\) obeys \(Q'\ge T-2U-3B\) but has a positive order-one term under the independent model. This is why §3 uses the unsymmetrized signed statistic.
* Existing [Hughes estimates and their error-scale audit](../../round04/red/detectors-and-repair.md) give neither the required signed bound on these fixed-power supports nor the true two-hit cap. A one-sided estimate on W, as opposed to a sign measurement on every integer, is still genuine missing arithmetic.

For the rational certificate, the ordinary symmetric simplex gives \(c_3(a)=\tfrac12\int_0^1 D\log(1+D(1-x))/(1+Dx)\,dx\), \(D=(1-3a)/a\): use \(1/(u_1u_2u_3)=\sum_{i<j}1/(u_i u_j)\) on the unit simplex, then integrate one coordinate. With \(y=D(2x-1)/(2+D),\ z=D/(2+D)\), the constant term is \(\tfrac12\log(1+D/2)\log(1+D)\). In the remaining integral \(\tfrac12\int_{-z}^z\log(1-y)/(1+y)\,dy\), multiply the two degree-48 series. The absolute error is at most \(z^{50}(1/49+z)/(1-z)^2\), by separate geometric remainders. The script uses this independent expression, not floating-point quadrature.
