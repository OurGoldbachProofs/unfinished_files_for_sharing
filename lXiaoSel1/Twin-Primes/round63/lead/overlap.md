# R63 · The residual overlap after breaking the middle and large records apart

A paper deduction using [R61 (3)](../../round61/lead/same-row.md), the small-factor comparison [R59 §2](../../round59/lead/conditional.md) and the sampling and transfer lemmas [R58 (2)–(5)](../../round58/correlation/exact-count.md). The only nonclassical arithmetic input needed in that chain is the printed second estimate of [Hughes v1, Theorems 12 and 36](https://arxiv.org/html/2612.15815v1#S10). No assertion of priority or formal verification.

## 1. Result

Choose p uniformly among primes in \((X,X+H]\) in a reduced class \(a\bmod m\), with \(XL^{-\beta}\le H\le X,\ m\le L^\tau,\ L=\log X,\ \ell=\log L\). Fix \(h\ne0\) and
\[
  0<\alpha<\theta<1,\quad W=\log U=L^\alpha,\quad V=\log Z=L^\theta,
 \qquad \epsilon=W/V=e^{-s}.
\]
As in [R62](../../round62/lead/identities.md), let \(p-h=BCT\) comprise the entire parts supported respectively by primes \(\le U,\ (U,Z],\ >Z\), with multiplicities. Let P be the law of \((C,T)\), Q the product of its **actual** marginals. Thus Q takes C and T from independently chosen primes of exactly the same sample.

Write f for the density of the sum D of a Poisson process of intensity \(dy/y\) on \((0,1]\), extended by zero to the negative half-line. On \([0,1]\) use \(f=e^{-\gamma}\), where \(\gamma\) is Euler's constant. Put
\[
 J_f=\int_0^\infty f^2,\quad
 K(t)=\int_0^1(e^{ty}-1)\frac{dy}{y},\quad
 I(x)=xt-K(t),\qquad K'(t)=(e^t-1)/t=x\ge1.
\]
Use the nonnegative solution \(t=t(x)\). There is a unique \(x_s>1\) with \(I(x_s)=s\). Then
\[
 \boxed{\quad 1-\mathrm{TV}(P,Q)=\sum_{c,t}\min(P_{ct},Q_{ct})
       =\epsilon J_f\big(x_s-\tfrac12+o(1)\big).\quad}                  \tag{1}
\]
Here and below a subscript ct denotes a pair, distinguished by context from its product. In particular \(x_s\sim s/\log s\). With equal prior odds the minimum probability of classification error is half (1). Up to additive \(o(\epsilon)\) in that error it suffices to decide for P exactly when
\[
 -(\log3)/W\le R=\log(X/(CT))/W
       \le x_s-\tfrac12+(\log s)^{-1/2}.                              \tag{2}
\]
The claim is uniform for fixed parameters as above. This does not ask for the closest pair of *arbitrary* independent laws. In particular (1) is not a restatement of a mutual information or weak-convergence estimate.

## 2. Thin slabs for independent records

Write \(y_c=\log c/V,\ x_t=\log(X/t)/V\), so \(R=(x_t-y_c)/\epsilon\). For every interval \(A\subset[-1,2x_s]\), including arbitrary endpoint conventions, we show
\[
                 Q(R\in A)=\epsilon |A|J_f+o(\epsilon).                \tag{3}
\]
Also, restricted to this slab, Q differs in summed absolute mass by \(o(\epsilon)\) from
\[
  Q^*_{ct}=\frac{\epsilon e^\gamma}{ct} f(x_t)\,
    1_{\{c\le X^{1/10},\ \sqrt X\le t\le3X\}},                         \tag{4}
\]
only on the specified prime supports for c and t; this table is set to zero elsewhere.

Here are details of the rates for this conclusion. By R59 §2 the C law costs \(O_N(L^{-N})\) in absolute mass to replace by its independent Euler law, for every fixed N. That argument still holds for \(\theta<1\): products from \(O_N(\ell)\) primes up to Z are \(X^{o(1)}\), and the Rankin tail of products exceeding \(X^{1/10}\) costs less than any inverse log power. On supported c up to that point the Euler probability is
\[
        \frac{\epsilon}{c}(1+O_N(L^{-N})).
\]
Indeed each unrestricted prime l contributes \(1-1/(l-1)\) at exponent zero and \(l^{-j}\) at positive exponent j. Use Mertens with the prime number theorem and \(\sum_{l\mid c}1/l\ll L/U\).

The law of \(y_C\) has Kolmogorov distance \(O_N(L^{-N})\) from the Poisson sum \(D_s\) on \((\epsilon,1]\). To see this, replace each exponent by a Poisson variable of mean \(1/l\), with total error \(O(1/U)\). Conditional on the count, replacing each iid mark in turn with its continuous version costs arbitrary inverse log powers on half-lines by partial summation of the prime number theorem with other marks fixed; the mean count is \(s+O_N(L^{-N})\). The law of \(D_s\) has atom \(\epsilon\) at zero and density at most 1: marking a point gives
\[
 x h_s(x)=\Pr(x-1\le D_s<x-\epsilon)\le\Pr(\max{\rm\ mark}\le x)\le x
 \quad(\epsilon\le x\le1),
\]
and the bound for \(x>1\) is immediate. There is no continuous part below \(\epsilon\). Since D has law \(D_s+\epsilon D'\) for an independent copy \(D'\) of D with mean 1, it follows that
\[
 \Pr(y_C\in A')\ll |A'|+\epsilon,\qquad
 \sup_x|\Pr(y_C\le x)-\Pr(D\le x)|=O(\epsilon)
\]
for every interval \(A'\). In particular \(\mathbb E f(y_C)=J_f+O(\epsilon)\) by bounded variation.

For T we need just **some** fixed \(c_0>0\) in
\[
 \sum_t\left|P_T(t)-\frac{e^\gamma}t f(x_t)
               1_{\{\sqrt X\le t\le3X,\ P^-(t)>Z\}}\right|\ll L^{-c_0}. \tag{5}
\]
Indeed use R58 (2) at lower and upper exponents \(\lambda/2,\lambda\), with \(0<\lambda<\min(\theta,1/2)\). This transfers the full large part at that cutoff to the corresponding part of an ordinary uniform integer of \((X-h,X+H-h]\), with error \(O(L^{-\lambda/2}(1+\ell)^{O(1)})\). Removing its factors up to Z is a deterministic projection. The **ordinary** second line of R58 (2), at lower and upper exponents \(\kappa,\theta\) for any fixed \(0<\kappa<\theta<1\), costs \(O(L^{\kappa-\theta}(1+\ell)^{O(1)})\). There is no Hughes step here: all geometric-to-Poisson couplings and the highest-mark prime number theorem still have arbitrary log precision, and the inclusion-exclusion giving (5) there still uses only \(Z^{O_N(\ell)}=X^{o(1)}\). The density replacement and quadrature of R58 (4)–(5) then give (5) here with any \(c_0<\min(\lambda/2,\theta-\kappa)\).

For fixed t the chance that C satisfies the slab test is \(O(\epsilon(1+x_s))\), so (5) costs \(o(\epsilon)\) on the slab. This proves the approximation by (4). R58 quadrature in t replaces its sum for fixed c by the integral of \(f(x)\) on \(y_c+\epsilon A\) up to \(O_N(L^{-N})\). A negative part of that interval below the t range makes no contribution, and the upper endpoint is within range for \(c\le X^{1/10}\). Moving f inside the integral back to \(y_c\) costs \(O(\epsilon^2(1+x_s)^2)\) after averaging, by the interval bound on \(y_C\) integrated against the variation measure of f. This proves (3).

## 3. The upper tail under the true coupling

Write \(t_s=t(x_s)\). By integrating or differentiating K,
\[
 K(t)=(e^t/t)(1+O(1/t)),\quad
 t_s=\log s+O(1/\log s),\qquad
 x_s\sim s/\log s,\qquad I'(x)=t(x).
\]
Under P, \(R=\log B/W+O(1/W)\) and its lower bound in (2) always holds. For the independent Euler law of B put \(Y=\log B_*/W\). Uniformly for \(|v|\le1\),
\[
                  \mathbb E e^{(t_s+iv)Y}=\exp(K(t_s+iv)+o(1)).
\]
For clarity, in the logarithm of the Euler product replace each unrestricted factor by \((l^{(t_s+iv)/W}-1)/l\) in the sum, with total error \(O((1+t_s)^2/W)\) from summable log-weighted \(l^{-2+o(1)}\) terms. The fixed exceptions and primes of m, including forced powers, cost \(O_h((1+t_s)(1+\log m)/W)\). Partial summation using \(\sum_{l\le x}(\log l)/l=\log x+O(1)\) costs \(O((1+t_s)^2e^{t_s}/W)\).

In the law tilted by \(e^{t_s Y}\) the characteristic function thus has modulus at most \(2\exp(-c v^2 x_s)\) on \([-1,1]\), by using \(y\ge1/2\) in the real-part difference. Every unit interval has tilted probability \(O(x_s^{-1/2})\) by a constant multiple of the translated test \((\sin(y/2)/(y/2))^2\) and Fourier inversion. Untilting on successive unit intervals and using R59 §2 **before** tilting to compare the original probabilities gives, for \(\eta_s=(\log s)^{-1/2}\),
\[
 P(R>x_s-\tfrac12+\eta_s)
       \ll \epsilon e^{(1/2-\eta_s)t_s} x_s^{-1/2}+O(L^{-2})
       =o(\epsilon).                                                   \tag{6}
\]
Thus (2) and (3) give the upper bound in (1).

## 4. A local lower bound at the transition

Fix \(a_0,\eta>0\). Besides f we use the subdensity \(h^{\rm mid}_S\) for the point sum on \((e^{-S},1]\), counting only outcomes with point count in \([S/2,2S]\), for \(S\asymp s\). Uniformly for
\(a_0/2\le x\le x_s-1/2-\eta/2\), each of the two densities divided by \(\epsilon\) tends to infinity.

On compact subsets this follows from positivity of f and [R61 (4)](../../round61/lead/same-row.md) with concentration of a Poisson count. For \(x\to\infty\) put \(t=t(x)\) and use the Poisson sum on \((\delta,1]\), \(\delta=0\) or \(e^{-S}\). Exponential tilting by t gives intensity \(e^{ty}dy/y\). The tilted mean is \(x+O(\delta)\), variance \(\sim x\), third cumulant \(O(x)\), and the normalizing log moment is \(K(t)+o(1)\). In the truncated case the new mean count is \(S+K(t)+o(1)=S+o(S)\), so requiring that count **plus one** be central loses \(O(e^{-cS})\).

For any fixed \(0<d<\min(1/2,\eta/8)\), this tilted sum lies in \([x-1,x-1+d]\) with probability \(\gg_d x^{-1/2}\). Here are details to avoid assuming a local limit theorem. Minorize an interval of width d about zero by
\[
         M(v)=(1-4v^2/d^2)(\sin(Av)/(Av))^4.
\]
This has positive integral for fixed A sufficiently large by scaling, is integrable and has Fourier transform supported on \([-4A,4A]\) in angular frequency. Translate it to the midpoint in question. At frequencies \(|u|\le1\) the tilted characteristic function has modulus \(\le e^{-c x u^2}\); centering and rescaling by \(\sqrt x\) gives the standard Gaussian limit by the third-order exponential remainder. On \(1\le |u|\le4A\) the modulus is \(\le e^{-c_A x/t^2}\): on \([1-1/t,1]\) the intensity density is \(\gg e^t\), and the integral of \(1-\cos(uy)\) on that interval is at least \(t^{-1}(1-|\sin(u/(2t))/(u/(2t))|)\gg_A t^{-3}\). Fourier inversion gives expectation \((\int M+o(1))/\sqrt{2\pi x}\); the midpoint differs from the mean by \(O(1)\). This proves the probability bound, even after the count restriction.

Marking a point as in §2 gives x times the desired density as the untilted probability of \([x-1,x-\delta)\) with the remaining count plus one central when required. The continuous versions agree pointwise here. Restricting to the shorter interval and untilting gives a lower bound on the density of
\[
                \gg_d x^{-3/2}\exp(-I(x)+(1-d)t).
\]
Since \(I(x_s)-I(x_s-1/2-\eta/2)=(1/2+\eta/2+o(1))t_s\) by the derivative formula, and \(\log x\le t\le t_s\), this is \(\ge\epsilon\exp((\eta/2-d+o(1))t_s)\), proving the claim.

## 5. The true probabilities on the thin slab

Restrict to \(a_0\le R\le x_s-1/2-\eta\), on the support of (4). This implies \(ct\in[\sqrt X,3X]\) and \(P^-(ct)>U\). The integer ct determines the pair uniquely. We claim
\[
                      \sum_{\rm slab}(Q^*_{ct}-P_{ct})_+=o(\epsilon).
                                                                        \tag{7}
\]
If \(\alpha\ge1/2\), choose \(\theta-\alpha<\lambda<1/2\), then \(0<\kappa<\lambda-(\theta-\alpha)\). The argument for (5), now using exponents \((\kappa,\lambda)\) for the prime-to-ordinary transfer and \((\kappa,\alpha)\) for the ordinary estimate at cutoff U, gives \(P_{ct}=e^\gamma f(R)/(ct)\) in summed absolute error \(o(\epsilon)\) on this support. Section 4 proves (7).

For \(\alpha<1/2\) use [R61 (3)](../../round61/lead/same-row.md) at exponents \((\alpha/2,\alpha)\); the large record in that formula is exactly ct. Set \(S=\alpha\ell/2\), and use only central counts \(S/2\le k\le2S\) in this **lower** gap, multiplying (3) there by \(p_S(k)\) before summing. Its error is \(o(\epsilon)\): choose \(P_0>2\); the other term \((1+S)^{4K}(C_K/S)^k\) decays faster than every log power. The normalized prime log weights differ from true probabilities by \(O(1/L)=o(\epsilon)\) in absolute sum by the prime number theorem for the small progression. Hence up to errors of absolute sum \(o(\epsilon)\), P dominates
\[
 \frac{e^\gamma}{ct}
 \sum_{\log b'\le\ell L^{\alpha/2}}\pi'_{b'}
 \frac1H\int_X^{X+H}
   h^{\rm mid}_S\!\left(R+\frac{\log((v-h)/X)-\log b'}W\right)\,dv .
\]
Here \(\pi'\) is the lower Euler law through \(\exp(L^{\alpha/2})\), so the restricted weights sum to \(1-o(1)\) by its first log moment, and the displacement is \(O(\ell e^{-S})\). The prefactor uses Mertens with arbitrary log precision. Section 4 now proves (7) because \(f(x_t)\le1\).

Combining (3), (4) and (7) gives a lower bound \(\epsilon J_f(x_s-1/2-\eta-a_0)+o(\epsilon)\). First take \(X\to\infty\), then let \(a_0,\eta\downarrow0\). This proves (1). Even at \(h=2\) the argument works by retaining typical many-factor layers and does not produce a lower bound for a second prime at distance two.
