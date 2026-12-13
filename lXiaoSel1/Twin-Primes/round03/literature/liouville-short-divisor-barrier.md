# R3 / parity obstruction to short-divisor substitution, including a Boolean model

**Working paper result for independent review.** This is a limitation on the specified inputs, not a counterexample for the primes and not a proof that any whole research route is impossible. It uses the classical sieve parity idea, here matched to the campaign's local model, signed coefficient class and numerical budget. Distinguish also the [separate exact-marginal countermodel](../red/marginal-countermodel.md), which keeps certain *actual* counts exactly but treats a different support.

## 1. A uniform orthogonality statement

Use \(I=(X,2X], L=\log X\), \(0<\eta<1\) fixed, \(\lambda(n)=(-1)^{\Omega(n)}\) the Liouville function, and
\[
 W_w(n)=\prod_{\ell\le w,\ \ell\ {\rm prime}}\frac{\ell}{\ell-1}1_{\ell\nmid n},
 \qquad 2\le w\le\exp(L^\alpha),\quad 0<\alpha<1\quad\text{fixed}.
\]
This includes any fixed \(w\ge2\), \(w=L^{10}\), and \(w=\exp(L^{1/3})\). Let
\[
 F(m)=\sum_{\substack{d\mid m\\ d\le X^{1-\eta}}} b_d\,1_{m\in I_d},
 \quad I_d\subseteq I\ \text{intervals},\quad
 \sum_d |b_d|/d\le L^{C_0}.
\]
Repeated labelled \(d\)'s are permitted with the same absolute mass condition. In particular \(|b_d|\le L^C\tau(d)^C\) suffices for a fixed \(C\): take \(k=\lceil C\rceil\) and bound the reciprocal sum by the Euler product whose local factors are \(1+2^k/p+O_k(1/p^2)\), giving \(O_k(L^{2^k})\) before the extra \(L^C\). All constants in the results below may depend on these fixed exponents. For every fixed \(A>0\),
\[
 \boxed{\left|\sum_{m\in I} W_w(m+2)\lambda(m) F(m)\right|\ll_A X L^{-A}.}\tag{1}
\]
There is no assumption on how the coefficients are selected; no estimate for \(\Lambda(m+2)\lambda(m)\) is used.

### Underlying uncentered BV estimate for Liouville

For \(Y\ge X^\eta,\ T\in[Y,2Y]\), and \(Z=X^{o(1)}\), we need
\[
 \sum_{r\le Z}\max_{(a,r)=1}\left|\sum_{t\le T,\ t\equiv a\bmod r}\lambda(t)\right|
 \ll_{J,\eta} Y L^{-J}\quad(J>0\text{ fixed}). \tag{2}
\]
The centered form follows from [Granville--Shao, Thm. 1.1(b), (1.1)--(1.2), pp. 1--2](https://arxiv.org/pdf/1706.05710#page=2). Indeed \(f=\lambda\) is completely multiplicative and 1-bounded, \(g=\mu^2\) is its Dirichlet inverse and both belong to their class \(\mathcal C\), and \(f1_{\mathbb P}=-1_{\mathbb P}\) satisfies classical BV. The Siegel--Walfisz hypothesis follows even from the uniform Davenport bound for \(\mu\) ([Green--Tao, Example 3, (1.3)](https://aif.centre-mersenne.org/item/10.5802/aif.2401.pdf#page=4)): the identity \(\lambda(n)=\sum_{j^2\mid n}\mu(n/j^2)\) transfers the arbitrary log saving, uniformly in the additive phase, by summing \(j\le T^{1/4}\) and bounding the remaining terms by \(O(T^{3/4})\). Additive orthogonality now gives the same saving for each individual class, hence also against the reduced-class mean. This supplies the small-modulus input, **not** the sum over all \(r\), for which the centered BV theorem is needed. Here \(Z\) lies below \(T^{1/2}/(\log T)^{B(J)}\) eventually.

For its omitted principal mean use
\[
 \sum_{t\le T,\ (t,r)=1}\lambda(t)
   =\sum_{j\mid r}\mu(j)\lambda(j)\sum_{v\le T/j}\lambda(v)
   \ll_{K,\eta} \tau(r)Y L^{-K}
\]
by the zero-phase bound, as \(T/j\ge X^{\eta-o(1)}\). The sum of \(\tau(r)/\varphi(r)\) for \(r\le Z\) is \(O(L^3)\) by \(r/\varphi(r)\ll L\) and the elementary harmonic divisor sum. Choosing \(K>J+4\) proves (2). This is an asymptotic estimate, not an effective numerical limit.

### Recovering the local model

Fix \(d\le X^{1-\eta}\) and write \(m=dt,\ Y=X/d\). Even \(d\) vanish. For odd \(d\), \(t\) must be odd. Every odd prime \(\ell\le w\) not dividing \(d\) excludes precisely the reduced class \(t\equiv-2d^{-1}\pmod\ell\), and the other odd primes exclude none. Truncate inclusion-exclusion at consecutive orders \(2J,2J+1\), where \(J=\lceil C_K\log L\rceil\) for a sufficiently large fixed \(C_K\). Impose oddness in every term. Each squarefree product \(e\) in the truncation gives one reduced class modulo \(2e\), and appears once in that truncation. All such moduli are \(\le 2 w^{2J+1}=X^{o(1)}\), uniformly. Thus (2) at the two endpoints of \(I_d/d\) bounds the Liouville sum with the first truncated polynomial by \(O_K(YL^{-K})\) with an increased input saving.

Bonferroni is **not applied to a signed measure**: the absolute error after multiplication by \(\lambda(t)\) is bounded pointwise by the gap of the two truncations, since \(|\lambda(t)|=1\). The total gap over the interval, without signs, is at most
\[
 Y\frac{(\sum_{\ell\le w}1/\ell)^{2J+1}}{(2J+1)!}+O(w^{2J+1}).
\]
This follows by counting one class modulo \(2e\) with error at most 1. Mertens gives \(\sum_{\ell\le w}1/\ell\ll1+\log L\); the first term is \(O_K(YL^{-K-2})\) for large enough \(C_K\), and the second is \(X^{o(1)}=o(YL^{-K-2})\). The model normalizer is \(O(\log(2w))=O(L)\). Complete multiplicativity supplies the harmless sign \(\lambda(d)\). We have proved, uniformly in \(d\) and its interval,
\[
 \sum_{m\in I_d,\ d\mid m}W_w(m+2)\lambda(m)
     \ll_{K,\eta,\alpha} (X/d)L^{-K}. \tag{3}
\]
Summing (3) with \(|b_d|\), \(K>A+C_0+1\), proves (1). No growth in the number of cutoffs or the number of coefficients is left uncharged.

## 2. Consequences for approximation and pointwise majorization

Write \(\langle f\rangle_w=\sum_{m\in I}W_w(m+2) f(m)\), \(a=.175,\ E_j=\{m\in I:P^-(m)>X^a,\ \Omega(m)=j\}\), \(T=1_{E_2\cup E_3}\), \(M_0=X/L,\ S_w=2\prod_{2<p\le w}(1-(p-1)^{-2}),\ S=S_\infty,\ H=S X/L^2\). The local mass identity is
\[
 \langle 1_{E_j}\rangle_w=S_w|E_j|+O_A(XL^{-A})\quad(1\le j\le5). \tag{4}
\]
For completeness, fix all but the largest prime, the remaining prime being in an interval with both endpoints comparable to \(X/d\gg X^{.175}\) if nonempty. Products are ordered with equality permitted. Every fixed factor exceeds \(w\). Each odd \(e\) from the same truncated inclusion-exclusion as above prescribes one reduced class for the last prime. Ordinary BV at both endpoints replaces its count by the full interval prime count divided by \(\varphi(e)\); the principal gap uses \(\sum_{\ell\le w,\ \ell>2}1/(\ell-1)\ll1+\log L\). The last prime is odd, and the Euler product after normalization is \(S_w\). Summation over the fixed products costs at most \(O(L)\) harmonically. See [R1](../../round01/literature/rough-candidate-prime-model.md) and [R3 lead §2](../lead/true-row-moment.md). This uses the finite \(S_w\), **not** \(S\) with arbitrary log precision when \(w\) is small.

Using \(|E_j|=(c_j+o(1))M_0\) with the [R2 outward bounds at 7/40](../../round02/lead/two-shell-independent.json), one has \(c_2>1.5505974123,\ c_3<.6042864134,\ c_4>.0531863375\). By (1) and (4), for every such \(F\),
\[
 \begin{aligned}
 \langle |T-F|\rangle_w
 &\ge |\langle \lambda(T-F)\rangle_w|
  =(c_2-c_3+o(1)) S_w M_0 >.9463\, S_w M_0,\\
 F\ge T\quad&\Longrightarrow\quad
 \langle F\rangle_w=\langle(1+\lambda)F\rangle_w+o(M_0)
 \ge 2\langle 1_{E_2}\rangle_w+o(M_0)>3.1011\, S_w M_0.
 \end{aligned}\tag{5}
\]
The second assertion assumes real \(F\) and domination throughout the model support; it suffices that domination hold wherever \(W_w(m+2)(1+\lambda(m))>0\). For a real approximation without domination, \(\langle F\rangle_w+2\langle(T-F)_+\rangle_w\ge(2c_2+o(1))S_wM_0\) by the same argument. These lower bounds rule out charging a simple short-divisor \(L^1\) approximation at the [R2 residual budget](../../round02/lead/handoff.md) of \(.49 S M_0\), or a pointwise majorant at \(2.6479 S M_0\), since \(S_w\ge S\). They do not rule out a signed correlation estimate for the **actual** remainder.

The restriction includes the [factorable quotient moments](factorable-quotient-moment.md) after summing with prime slopes: a term \(q\mid m,\ d'\mid m/q\) is the single condition \(qd'\mid m\). Even \(q\)-dependent signs or divisor coefficients are allowed in (1) when the absolute harmonic cost and length bound hold. Interchanging \(q,h\), or grouping some known prime factors into one modulus, does not help **if the resulting observation is still of this short-divisor form**. Requiring the remaining quotient to be prime, removing all its small factors exactly, using a divisor cutoff nearly \(X\) with no fixed power margin, or employing a nonlinear estimate that uses a different input need not satisfy (1). In particular multiplying two paid short tests may raise their lcm past the admissible range.

## 3. Boolean realization and the actual second-moment benchmark

The positive fractional label \(U(m)=W_w(m+2)(1+\lambda(m))\) can be realized up to negligible error as von-Mangoldt-sized **Boolean** hits. Independently choose \(A^\star(m)\in\{0,1\}\) with probability \(U(m)/\log(m+2)\) of 1, legitimate since \(U\ll L^\alpha=o(L)\). Put \(V^\star(m+2)=\log(m+2)A^\star(m)\). It vanishes identically when \(m\) is prime or \(P^-(m+2)\le w\). Hoeffding's inequality for independent variables in \([0,2L]\), followed by a union bound over integral endpoints and over \(d\le X^{1-\eta}\), gives simultaneous realizations with
\[
 \left|\sum_{m\in I',\,d\mid m}(V^\star(m+2)-U(m))\right|
 \ll L^{3/2}\sqrt{X/d}
 \ll (X/d)L^{3/2}X^{-\eta/2}
\]
for **every** subinterval \(I'\subseteq I\). Indeed each progression has at most \(2X/d\) terms; taking threshold \(20 L^{3/2}\sqrt{X/d}\) gives a failure probability \(O(X^{-20})\), versus \(O(X^3)\) choices. Include the five sets \(E_j\) with threshold \(20 L^{3/2}\sqrt X\) in the same union bound. Thus by (3), the Boolean weighted table matches \(W_w(m+2)\) to arbitrary fixed log precision on every allowed short-divisor test. This is simultaneous over the coefficient class, even for coefficients chosen **after** the table. In particular on the quotient tests its per-slope discrepancy is \(O_A((X/Q)L^{-A})\) uniformly, hence the corresponding second-moment test versus the model is met. This comparison is against the uncorrected \(W_w\); when \(w=\exp(L^{1/3})\) the deterministic Euler correction in [the moment note](factorable-quotient-moment.md) is negligible to all log orders too.

For \(w\to\infty\), the Boolean hit counts in units of \(H\), using (4) and \(L\le\log(m+2)\le L+O(1)\), are
\[
 \begin{array}{c|c}
 E_1 & 0\\
 E_2\cup E_3 & 2c_2+o(1)=3.1011948\ldots+o(1)\\
 E_4\cup E_5 & 2c_4+o(1)=.1063726\ldots+o(1)\\
 R_{.175} & 2(c_2+c_4)+o(1)=3.2075675\ldots+o(1).
 \end{array}
\]
Here \(6a>1\); there is no further shell. This meets the R2 lower bound for total rough hits and the upper bound for the four-plus tail while missing all prime inputs. For fixed \(w\) multiply the displayed asymptotic nonzero constants by \(S_w/S\); no claim of matching further true-prime inequalities at that cutoff is needed. Moreover for the [lead's true-row off-diagonal test](../lead/true-row-moment.md), using Cauchy in its reverse (lower-bound) direction and removing the \(O(\sqrt X L^2)\) diagonal gives
\[
 {\cal P}(V^\star)\ \ge\
 \left(\frac{4c_2^2}{c_2+c_3}+o(1)\right) S^2 M_0
 >4.463\, S^2 M_0
\]
for growing \(w\), against the proposed ceiling \(3.25\,S^2 M_0\). This is **not** a computation for \(\Lambda\).

**Limit of the obstruction.** The table is constructed at each scale; no global completely multiplicative or von Mangoldt identity for the output is imposed. It can label composite \(m+2\) and fail tests using its larger prime divisors. It does not contradict any bona fide assertion about true primes. It shows why the paid short-divisor information and its stated norms, even together with these two global sieve bounds, cannot independently force the required genuine-shift upper estimate.
