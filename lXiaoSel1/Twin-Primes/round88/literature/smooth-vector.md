# R88b · Joint transfer: a full vector of true prime tests on composite smooth moduli

**Result.** The composite labels of [R88a](composite.md) and the growing rough cutoff of [LD8](../long-divisors/composite.md) can be used together, but not by adding their estimates. We get a different coefficient and a common vector approximation in **total variation**. A marked prime or composite a can be chosen discretely after evaluation; the test on the long side still has a d-only coefficient. Its support has at least three prime factors and uses no prime d. The twin coordinate has a **2** short adjustment. The new form has a different scale and its upper bound is **not** established.

## 1. Definitions and the vector assertion

Use the [R88a §1](composite.md) conventions \(I=(X,2X], h=\pm2\) separately, \(P,L,v,\mathfrak S,H,[\,],m_*,f',w\). Change the cutoffs as in [LD8](../long-divisors/composite.md):
\[
 \begin{split}
 &u=u(X)\to\infty,\quad u\le\log L,\quad r=g=\lceil\log u\rceil,\quad
 s=u/2-4r-7,\quad b_0=4r+7+g,\\
 &Y=X^{1/u},\quad D=Y^s,\quad A=Y^{s-g},\quad U=X/A,\quad C=2U,\quad J(n)=1_{P^-(n)>Y}.
 \end{split}
\]
Here A is the small-prime cutoff, not a weight. Include 1 in
\(\mathcal A=\{a\le A:J(a)=1\}\), with no squarefreeness test. For \(a\in\mathcal A\), define
\[
 \begin{aligned}
 V_a&= H^{-1}\#\{q\ \text{prime}:a q\in I,\ a q+h\ \text{prime}\},\\
 c_a(t)&=1_{a\mid t,\,t\le C}\sum_{z\mid t/a}\frac{\mu(z)}{1-v(az)},\\
 W_a(d)&=(\mu*c_a)(d),\\
 E_a&=\frac1{HL}\!\sum_{\substack{dm\in I,\ d>D,\ m>Y\\ P^+(d)\le A}}
          J(dm)P(dm+h)W_a(d)\log m .
 \end{aligned}                                                          \tag{1}
\]
The second line is defined by cases: the inner sum is evaluated **only** in the indicated range. For \(\rho\) Dickman's function, \(\gamma\) Euler's constant, put
\[
 K_a=\frac{2e^{-\gamma}}{\varphi(a)}
            \int_0^{(g-\log_Y a)_+}\rho(z)\,dz.
\]
Then
\[
 \boxed{\displaystyle \sum_{a\in\mathcal A}|E_a+K_a-V_a|=o(1).}           \tag{2}
\]
Every d in (1) is composite, \(P^+(dm)\le2X/D=X^{1/2+o(1)}\), and the two ensembles are eventually disjoint: the prime q in \(V_a\) exceeds \(U>2X/D\). The sharp price applies for the *entire displayed restrictions*; inserting another test on a long variable or on n is not justified by (2).

For \(a>Y^g\), \(K_a=0\). In particular \(\sum_{a>Y^g}(E_a)_-=o(1)\) and \(\sum_{a>Y^g}(E_a-C_1/a)_+=o(1)\) on this label set for an absolute \(C_1\), by the two-form upper bound in [LD8 §2](../long-divisors/composite.md). These do **not** follow by termwise positivity. In fact, if \(a\mid d\) and d is squarefree, then
\[
 \mu(d/a)W_a(d)
    =\sum_{\substack{z\mid d/a\\az\le C}}|c_a(az)|
    \ \ge\ 1/(1-v(a)).
\]
Indeed \(c_a(az)=\int_0^\infty e^{-t(1-v(a))}
 \prod_{p\mid z}(1-e^{t v(p)})\,dt\) in this squarefree range, of sign \(\mu(z)\). For \(d\le C\) one has the exact simpler formula \(W_a(d)=1_{a\mid d}\mu(d/a)/(1-v(d))\). No Möbius sign is asserted for general nonsquarefree d.

## 2. A uniform complete-lattice identity

Fix **arbitrary** complex \(|b(a)|\le1\) on \(\mathcal A\), extended by zero. Write
\[
 c=\sum_a b(a)c_a,\quad W=\mu*c,\quad
 F_b(n)=\sum_{\substack{d\mid n\\P^+(d)\le A}}W(d)v(n/d).
\]
On \(t\le C\),
\[
 W(t)=\frac{(\mu*b)(t)}{1-v(t)},\qquad (1-v)c+c*(\Lambda/L)=b.              \tag{3}
\]
The first equality is ordinary Möbius inversion; the second follows by applying \(v\) to \(\mathbf1*W=c\), as in [R88a §2](composite.md). For **rough** \(t\le C\), \(|c(t)|\ll u\) uniformly. Indeed at each recursive step in (3) the free term is at most 3 and the total absolute coefficient on proper divisors is at most \(v(t)/(1-v(t))\), because \(\sum_{z\mid t}\Lambda(z)/L=v(t)\). Only \(b_0+2\) steps can have \(v(t)>1/2\), since every proper descent lowers \(\log_Y t\) by more than one. The product of the excess factors is therefore \(\exp(O((b_0+2)^2/u))\ll1\). The total depth is \(O(u)\).

We claim, uniformly in b,
\[
                      [JF_b]=\sum_a b(a)V_a+o(1).                        \tag{4}
\]
Use \([J]\ll u\) by the upper block sieve in [LD2 §§2–3](../../round86/long-divisors/rough.md) at \(d=1\). For each rough n let z be its A-smooth part, retaining all multiplicities, so the divisor sum is over **precisely** \(d\mid z\).
* If n has a prime \(Q>A\), then \(z\le C\). Exactly, with no appeal to cancellation in a short interval,
\[
         F_b(n)=b(z)+(v(n)-1)c(z).                                      \tag{5}
\]
This follows by summing \((1-v(d))W(d)\) over \(d\mid z\) in (3). The last term costs \(O(u^2/L)=o(1)\) under the bracket. When there is one such large factor, counted with multiplicity, \(b(z)\) gives exactly the contribution to the right of (4): \(b(z)=0\) if \(z>A\), otherwise \(Q>X/z\ge U\). Conversely every pair in \(V_a\) has exactly this shape.
* At most two primes above A occur, since \(A^3>2X\) eventually. For two, write \(n=Q_1Q_2 z\), \(A<Q_1\le Q_2\), \(z\le Y^{2b_0+1}\). The contribution of \(b(z)\) in absolute value is at most
\[
 \ll \sum_{\substack{A<Q_1\le\sqrt{2X}\\ Q_1\ {\rm prime}}}\frac1{Q_1}
       \sum_{z\le Y^{2b_0+1}}\frac{J(z)}{z}
 \ll b_0^2/u=o(1).
\]
This uses [LD8 §2](../long-divisors/composite.md)'s upper sieve on \(Q_2,(Q_1z)Q_2+h\), since \(X/(Q_1z)>A/2\) for any contributing pair; repeats are covered. The second factor is at most \(O(b_0)\) by the Euler product on \(Y<p\le Y^{2b_0+1}\). No factor \(\tau(z)\) is needed thanks to (5).
* If all prime factors are at most A, all divisors are available and \(F_b=(c*\Lambda/L)(n)\). A genuine prime quotient requires \(U<t\le2U\) as its label t. By the same two-form upper sieve this costs
\[
 \ll u\sum_{U<t\le2U}J(t)/t\ll u^3/L=o(1).
\]
For the last estimate remove one prime \(p>Y\) from t and sum \(1/p\) in a dyadic interval, costing \(O(1/\log Y)\); the remaining rough reciprocal mass is \(O(u)\). Higher powers cost \(O(uL\sqrt{XC}/H)=o(1)\). This proves (4), including nonsquarefree rows.

## 3. Short calculation, including the entire moving transition

For \(d\le D\) in this sum \(W(d)=(\mu*b)(d)/(1-v(d))\) exactly. Thus with \(S_b=[J\sum_{d\mid n,\,d\le D,\,P^+(d)\le A} W(d)v(n/d)]\),
\[
 S_b=u e^{-\gamma}\sum_{\substack{d\le D\\P^+(d)\le A}}
          \frac{J(d)(\mu*b)(d)}{\phi(d)}+o(1).                            \tag{6}
\]
For clarity, [LD8 (5)](../long-divisors/composite.md) was stated for bounded coefficients, whereas this step must allow \(|W|\le2\tau(d)\). In [LD2 (5)–(8)](../../round86/long-divisors/rough.md), \(\tau(d)\le2^{u}\le L^{\log 2}\) on rough d, absorbed in absolute BV at the same composite moduli \(de\le X^{1/2}/Y\). The normalized model bracketing loss is \(O(u\,\sum_{d\le D}J(d)\tau(d)/\phi(d))\) times an arbitrary negative power of u. The sum is \(O(u^2)\) by the Euler product of [R88a (5)](composite.md), so this is \(o(1)\). Replacing \(v(n)\) by 1 inside the model, and PNT and Mertens relative errors, cost \(O(u^3/\log Y)=o(1)\). All error estimates are uniform in b. In particular no short summation has been extended across the roughness cutoff by sign alone.

Expand \(d=at\) in (6), and replace \(\phi(at)\) by \(\phi(a)\phi(t)\), costing \(o(1)\) since the multiplicative correction on rough d is \(1+O(u/Y)\). Write \(z_a=\log_Y a\), \(v_a=s-z_a\ge g\). The t-sum in the coefficient of \(b(a)/\phi(a)\) has the form
\[
 \begin{aligned}
 F^A(v_a)&=\sum_{\substack{t\le Y^{v_a}\\P^+(t)\le A}}
               J(t)\mu(t)/\phi(t)\\
   &=F_Y(v_a)+
       \sum_{\substack{A<p\le Y^{v_a}\\p\ {\rm prime}}}
                  \frac{F_Y(v_a-\log_Yp)}{p-1},\qquad
 F_Y(x)=\sum_{t\le Y^x} J(t)\mu(t)/\phi(t).
 \end{aligned}                                                         \tag{7}
\]
The sign is **plus**: a removed prime contributes minus, and \(A^2>D\) ensures uniqueness and no overlap with the remaining \(t/p\). By [LD2 (8)](../../round86/long-divisors/rough.md), replace \(F_Y(x)\) uniformly by \(\rho(x)+O((1+s)^2/\log Y)\). With \(u\) in (6), total label mass \(O(u)\), and the prime reciprocal sum \(O(1)\), the accumulated error is \(O(u^2(1+s)^2/\log Y)=o(1)\). All first terms in (7) cost \(O(u^2/g!)=o(1)\), since \(g=\lceil\log u\rceil\).

The second term occurs only when \(a<Y^g\). By Mertens and monotonicity of \(\rho\), it becomes
\[
  \int_0^{g-z_a}\rho(t)\,\frac{dt}{s-z_a-t} +O(1/\log Y).
\]
For \(z_a\le g\), \(u/(s-z_a-t)=2+O(b_0/u)\) throughout the integral. Since \(\int_0^\infty\rho=e^\gamma\), this replacement costs \(O(gb_0/u)=o(1)\) on **all** such a, by \(\sum_{a\le Y^g}J(a)/\phi(a)\ll g\). Consequently
\[
                         S_b=\sum_a b(a)K_a+o(1).                        \tag{8}
\]
The long terms remaining in (4) are exactly \(\sum b(a)E_a\), since \(m=1\) has zero log and all other m exceed Y on J. Take b to be the signs of the real deviations to get (2). There is a single total error, not one error multiplied by the number of labels.

## 4. Two applications and a guard against double counting

* \(V_1=[P]\) and \(K_1=2+o(1)\). Thus \([P]=2+E_1+o(1)\), or with \(M=-E_1\), \(\liminf M<2\) suffices for infinitely many twins. This **does not improve** an old numerical gate on an unchanged sum: \(M\) is a different weight. Equality at the adverse boundary \(M=2+o(1)\) is not excluded.
* All labels p with \(w(v(p))>0,\ p\le A\) have \(K_p=0\). The omitted range \(A<p\le\sqrt{2X}\) costs \(O(b_0/u)\) by the two-form sieve. Consequently
\[
       R=\left(-E_1+\sum_{\substack{p\le A\\p\ {\rm prime}}}w(v(p))E_p\right)
                        -2-m_*+o(1).                                   \tag{9}
\]
The parenthesis is **one** signed statistic for the common d,m list, not a separate list for each original prime q. Its liminf at most \(2+m_*+.71512=2.50248451013\ldots\) would suffice by [R86b](../../round86/lead/fixed-axis.md). Both (9) and the first application use (2) once. Neither application constitutes a proven upper bound.
* As a discrete-label test, choose any phases or colors on \(a\in(Y^g,A]\). Then their full weighted sum of \(E_a\)'s may be replaced by the same sum of genuine \(V_a\)'s with error \(o(1)\), with **no** factor paying for the size of the color set or loss of purity of the d-weight. The TV statement does not permit a separate phase for each \(d,m\) within a label. Conversely \(\sum_{a>Y^g}(E_a)_-=o(1)\) has no direct consequence for \(E_1\); applying it there would drop the full 2.

## 5. Finite replay and provenance

Run **py -3 -B vector_check.py**. At \(X=2^{18},A=89,D=481\) (demonstration, not a limiting calibration), the script tests *all* eligible a at \(Y=2\) and 5. With \(Y=2\), there are 45 labels and 218366 / 216291 local squarefree sign checks for \(h=2/-2\); the largest per-row, per-label discrepancy in the two complete formulas is \(2.67\cdot10^{-15}\) or less. The unnormalized \(\sum V_a\) counts before dividing by H are 9894 / 9892, of which 3377 / 3414 are at composite labels. With \(Y=5\), 24 labels and 115 / 141 composite-label hits remain. No finite calculation establishes the asymptotics.

Comparison: the preexisting ingredients are ordinary Dirichlet inversion (see [LD4](../../round86/long-divisors/factor-block.md)), [LD2](../../round86/long-divisors/rough.md)'s rough BV model, and the smooth cutoff and upper-sieve estimates in [LD8](../long-divisors/composite.md). The joint steps here are to extend the inversion up to \(2X/A\) **without** adding giant labels, sum over the entire smooth part z before separating the giant cases, and charge the transition by the vector \(K_a\) instead of a black-box constant. No claim is made to priority. This is an alternative to the fixed-cutoff [R88a](composite.md) and [LD8](../long-divisors/composite.md), not their sum.
