# R8 / A signed, entirely composite marker test with two-sided recovery

**Paper result for independent review. No new twin-prime estimate is claimed.** The repository lead is the local copy of [the public reflected Goldbach marker](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/e0f42bed52b4ce99e698eecda11ebf792958eeec/lean/Conjectures/Goldbach/FixedEvenRoughFactorMarkerOneSidedBoundaryDebit.lean), pinned in [sign-check.json](../../round06/repository/sign-check.json). That statement uses \(2x-n\), a singular series depending on \(2x\), a comparison sieve on the other coordinate and a different alternating weight with extra pair and triple terms. None of its constants or conclusions are assumed here. The following plus-two proof uses only ordinary BV and the linear sieve, with the elementary balanced-semiprime upper bound in [R1 §2](../../round01/repository/two-shell.md). No GRH, marked determinant preprint, or Lean run.

## 1. Test and two directions

Put \(I=(X,2X]\), \(L=\log X\), \(S=2\prod_{p>2}(1-(p-1)^{-2})\), \(H=SX/L^2\), \(M_0=X/L\). Use \(N(A;W)=\sum_{m\in I\cap A}W(m)1_{\mathbb P}(m+2)\), \(M(A;W)=\sum_{m\in I\cap A}W(m)\), with default weight one, and let B count twins in I by their smaller entry. Set
\[
 \gamma=.01,\quad a=.34,\quad b=.4675,\quad R_t=\{m:P^-(m)>X^t\},\quad
 W(m)=1-\sum_{X^a<p\le X^b,\ p\ {\rm prime}}1_{p\mid m}.
\]
Define the strip \(C=R_\gamma\setminus R_a\), the balanced semiprimes \(A=R_b\cap\{\Omega=2\}\), and
\[
 \Delta=N(C;W)/H-M(C;W)/M_0,\qquad Y=N(A)/H.
\]
Both C and A consist exclusively of composites. W is +1, 0, −1 according as there are 0, 1 or 2 distinct marked primes; a third would make \(m>X^{1.02}\). In particular the negative part of the strip is a two-large-prime sector \(m=p_1p_2 h\), \(X^{.065}<h\le2X^{.32}\). Replacing the signed sum by an unsigned mean or charging that sector at the wrong sign changes the question.

The following hold for all sufficiently large X:
\[
 \boxed{ .5417 < B/H+\Delta < 1.1976,\qquad
          1.062 < B/H+\Delta+Y < 1.1976.}                         \tag{1}
\]
Thus e.g. **either** \(\Delta\le.54\) **or** \(\Delta+Y\le1.06\) along an unbounded sequence suffices. In the other direction a positive twin count alone does not force either numeric threshold. If \(B/H\to0\) on a subsequence, \(\Delta\) must have liminf at least .5417 there, and \(\Delta+Y\) at least 1.062. The upper sides of (1) also give upper bounds on B from lower bounds on the composite tests. No such new estimate on the strip is established here.

## 2. Low cutoff: what ordinary distribution really pays

Write \(D_t=N(R_t;W)/H-M(R_t;W)/M_0\). Let \(E=e^{\gamma_{\rm Euler}}\), and use standard dimension-one functions \(F,f\) as in [Wu, Lemma 3.1](https://doi.org/10.1017/S144678871800023X), with \(sF(s)=2E\) up to 3, \(sf(s)=0\) up to 2 and the continued derivatives \((sF)'=f(s-1)\), \((sf)'=F(s-1)\) above the respective thresholds. We use \(f\le1\le F\), equivalently bracket the independent Bernoulli sieve model by the two weights. Set \(s(u)=(.5-u)/\gamma\).

The lower and upper losses in \(D_\gamma\) satisfy
\[
 \begin{split}
 \limsup(-D_\gamma)&\le \frac1{E\gamma}\int_a^b(F(s(u))-1)\frac{du}{u}+10^{-20},\\
 \limsup D_\gamma&\le \frac1{E\gamma}\int_a^b(1-f(s(u)))\frac{du}{u}+10^{-20}.         \tag{2}
 \end{split}
\]
These are order-one bounds, **not** a claim that a fixed positive power cutoff is asymptotically an independent sieve.

Proof. For the unmarked term sieve the primes \(m+2\) on \(m\), keeping out the odd primes up to \(X^\gamma\). The main progression density at an odd prime l is \(1/(l-1)\) and the principal product is \((S+o(1))/(E\gamma L)\); the even condition is automatic. BV at \(X^{1/2}/L^B\) with B sufficiently large yields limiting sieve parameter 50. For the model integers use all primes including 2, divisor density \(1/l\), product \((1+o(1))/(E\gamma L)\), level \(X^{.50}\) and elementary rounding, again parameter 50.

For the negatively signed mark take first one exponent cell \(u=\log_X p\in(l,v]\subset(a,b]\), and the *positive* population of pairs with \(p\mid m\), counted with multiplicity over distinct p as required by W. Sieve at level \(D=X^{.5-v}/L^B\). For squarefree odd d supported on the small sieve primes, \(m+2\equiv2\bmod pd\) has principal denominator \((p-1)\varphi(d)\). Each modulus pd determines p uniquely, as all primes of d have exponent at most .01. Therefore the sum of the absolute errors over d and p costs a single ordinary BV estimate (two endpoints); no fixed-large-modulus PNT is used. The limiting parameter is \(s(v)\), and \(\sum_{p\text{ in cell}}1/(p-1)=\int_l^v du/u+o(1)\). For the model use \(D=X^{.5}\) **independently of p**, since the total rounding cost is \(O(X^{.5+b})=o(H)\). Its principal p-factor is \(1/p\), of the same limiting harmonic mass. All local density products satisfy the dimension-one hypothesis by Mertens and the convergent correction for the odd-prime product.

Bound marked hits above for the lower estimate on \(D_\gamma\), below for the upper. Each cell partition is fixed as X grows; then let its mesh go to zero. At parameter 50 the total unmarked and model error is at most
\((1+\log(b/a))(F(50)-f(50))/(E\gamma)\), less than \(10^{-20}\) by §3. This proves (2).

## 3. Exact accumulated sieve cost

For \(s\ge2\) set \(g(s)=s(F(s)-f(s))\). At \(s\ge3\),
\[
 (s-1)g(s)=\int_{s-1}^{s}g(t)\,dt.
\]
Indeed \(g'(s)=-g(s-1)/(s-1)\), and equality at 3 follows by integrating \(2E(1-\log(t-1))\) on [2,3]. Hence g is nonnegative, nonincreasing and \(g(n)\le2E/(n-1)!\) for integer \(n\ge2\). Both \(s(F(s)-1)\) and \(s(1-f(s))\) tend to zero. Integrating their delay derivatives yields, for \(s\ge3\),
\[
 \int_s^\infty(F(t)-1)\,dt=(s+1)(1-f(s+1)),\quad
 \int_s^\infty(1-f(t))\,dt=(s+1)(F(s+1)-1).                   \tag{3}
\]
In (2) substitute \(u=.5-\gamma s\); for \(3.25\le s\le7\) bound \(1/u\le 1/.43\), then \(1/u\le1/.34\) up to 16; only after this step enlarge the integral to infinity. Each loss is bounded by its integral in (3) at \(s=3.25\) divided by \(.43E\), plus \((1/.34-1/.43)\,2/7!+10^{-20}\) from the tail \(g(8)\). These two integrals respectively have upper bounds
\[
 4.25-2E\log 3.25,\qquad
 2E\left(1+\int_0^{1.25}\frac{\log(1+y)}{2+y}dy\right)-4.25 .
\]
The first uses \(F(v)\ge2E/v\); the second is equality by the delay equation on \([3,4.25]\). With \(1.7810<E<1.7811\), the displayed integral in y less than .2075, this yields
\[
 -.067663< D_\gamma <.067301
\]
eventually. [Outward check](marker-check.py): bound Euler's constant between \(H_n-\log(n+1)\) and \(H_n-\log n\), use 8192 right intervals for the increasing integrand in y, and then only the stated loose bounds. The direct replay prints both loss limits.

## 4. Remove the high end exactly

On \(R_a\) there are at most two prime factors with multiplicity. On a semiprime at most one can be \(\le X^b\), since \(2b<1\). Thus W on this high set is **exactly** the indicator of primes and A. Put \(c=\log((1-b)/b)\in(.13018,.13019)\). The PNT gives \(M(R_a;W)/M_0=1+c+o(1)\). By [R1 §2](../../round01/repository/two-shell.md), \(0\le Y\le4c+o(1)\): its ordered-box proof uses only that the fixed lower factor exponent is positive, and for \(k=2,b=.4675\) both factors are polynomially large. Consequently
\[
 B/H+\Delta+Y=1+c+D_\gamma+o(1).
\]
Substitution gives (1). All comparisons are in fixed units; no \(\log X\) factor has been suppressed on an unweighted prime count.

## 5. What would actually improve the criterion

A cut on any marked p alone was already exploited in (2). It cannot be added a second time to (1). On C only the cases of *no* mark and *two* marks survive. The latter are supported on a product \(p_1p_2>X^{.68}\); ordinary BV for the prime \(m+2\) modulo that product does not pay even the first congruence on average at that scale. A useful new input must couple the excess on the zero-mark population to a lower estimate on the two-mark population, or control their difference directly. Restricting to C removes the twin entries from the input, but it does not automatically remove parity sensitivity.
