# Independent review of the adaptive logarithmic budget

Reviewed by **Astra** (lean_check), 12 December 2026. Non-author paper review under audit-10. The [frozen candidate](ratios/adaptive-budget.md) matches SHA-256 5b2581c03cfddf335fea1e644535d921285628994cee4e493161461c3e2ab54a. This check uses the [two-point identity](ratios/small-box.md), [its previous review](audit-ratios.md), the [concentrated window](short-spectrum-v2.md) and the [fixed-dilation review](audit-dilation.md). No Lean execution.

**Verdict.** I find (1)–(5) valid at paper level with the stated primitive Dirichlet GRH input, including RH at conductor one, and the uniform upper sieve. The one-sided Fourier norm has the required orientation. The principal terms cancel with coefficient $1/2$, the window truncation works in absolute $L^1$, and the adaptive filter costs at most $C_B\sqrt{b/\pi}$. The estimate $b_N(\epsilon_B)\le c_B$ on the actual data for every sufficiently large even integer remains open. The argument does not deduce it from GRH.

## 1. Normalizations, scales and the upper bound

Use the candidate's $L,\ell,\alpha=2/L,\eta=1/L$. With $u=x+y$ the change of variables $(x,y)\mapsto(x,u)$ has Jacobian one. The two numerator derivatives in the ratios identity keep the denominator variables fixed. There is no derivative of the external weight. As $U,D$ already contain $2/N$, the coefficient $1/(2(2\pi)^2)$ produces exactly one character product with normalization $1/N$ after substituting (5) of the two-point calculation.

For $X=N e^{-\tau}$ the multiplier obeys
$$
 N^z e^{-iu\tau}(1-2^{-z})
 = e^{\alpha\tau}\big(X^z-(X/2)^z\big).
$$
Thus the analytic factor for a contour shift is $(1-2^{-z})e^{(\alpha-z)\tau}$, of modulus at most two on $\Re z\ge\alpha$. The factor $e^{\alpha\tau}$ must be retained if a physical scale is used instead. With $A_\chi(X)=X^{-1/2}\sum_m\Lambda(m)\chi(m)W(m/X)$, orthogonality gives exactly
$$
 \frac1N\sum_{\chi\bmod N}\chi(-1)
 \left(|A_\chi(X)|^2-|A_\chi(X/2)|^2\right)=\mathscr D(\tau).
$$
The second product has the factor $2e^\tau/N^2$ before the arithmetic sum and $\varphi(N)$ from orthogonality. For the model, $F_H(v)=F(v)-F(2v)$. The additive convolution of $e^\tau H(e^\tau v,e^\tau w)$ at $k$ is $F_H(e^\tau k)$, with the Jacobian cancelling $e^\tau$.

At $\tau=0$, every term other than the undilated $k=1$ term has one window argument at least one. Its uniform $O(B^{-1}x^{-2.04})$ bound cancels the other window's $O(B)$ bound. The sieve for the nonnegative full convolution at $kN$ gives
$$
 \frac{\varphi(N)}{N^2}\sum_{m+n=kN}\Lambda(m)\Lambda(n)
 \ll \frac{k^2\varphi(N)}{\varphi(kN)}
 \le k\frac{k}{\varphi(k)}.
$$
Hence the total off-target cost is bounded independently of large $B$. The target proper powers cost $O_B(N^{-1/2}L^3)$. For the model, integration in a segment of length $k$ and the local singular-series ratio bound give the same convergent majorant. The positive $F(1)\gg B$ then gives a uniform $c_1 B$ lower bound for large $B$. For $\tau\ge0$ the larger argument is at least $e^\tau k/2$. Including the dilation factor gives $O_B(e^{-1.04\tau}k^{-2.04})$ for the kernel. Both absolute sums are bounded by a constant times $e^{-1.04\tau}\sum k^{-1.04}k/\varphi(k)$. This proves the three uses of (2), with $c_1,C_1$ fixed before choosing $B$.

## 2. Checking the positive-time norm in (3)

Inserting (5) of the two-point calculation gives the integrated actual term minus the integrated explicit term plus the differentiated parity correction. This is an identity for complex integrals. No real part has to be taken inside the $u$ transform. The two logarithmic derivative signs in the actual double Mellin integral cancel. The two independent character integrals on the original lines give $A_\chi(X)$ and its complex conjugate after reversing the second height.

For the correction move the variable carrying the single character logarithmic derivative to $1.005$. Along the move $\Re z\ge\alpha$ and $\Re z<1$, so the multiplier above is bounded and the determinant has no zero. The parity-restricted progression sum on this line is $O(\tau_0(q))$, as verified in the base calculation. The total full-line correction is bounded by
$$
 O_B\left(N^{-1+0.505+\eta}L\sum_{q\mid N}\tau_0(q)\right)=N^{-0.495+o(1)}
$$
uniformly for $\tau\ge0$. The transforms absorb the gamma growth and the conductor logarithm is allowed for.

**Actual term on $[0,L/2]$.** Here $X/2\ge\sqrt N/2$ and $e^{\alpha\tau}\le e$. The weighted local logarithmic derivative estimate gives $O_B(L\ell)$ per nonprincipal primitive factor. The omitted conductors have normalized multiplicity at most $\sum_{r\mid N,\ r>R}1/r\ll L^{-5+o(1)}$ by the preceding Rankin estimate. The product error is at most $L^{-3+o(1)}$. At a removed prime $p$ the geometric sum of $W(p^j/X)$ over $j\ge1$ costs $O_B(1)$ by the two endpoint powers. Summing the factors $\log p$ over $p\mid N$ gives $O_B(L/\sqrt X)$ after normalization. The induced-to-primitive product error is consequently $O_B(L^2\ell N^{-1/4})$ in this range.

The principal normalized factor is $\sqrt X+O_B(L)$ here. The residue has coefficient $\int W=1$, the smooth critical-zero sum for zeta is bounded absolutely under RH by the fixed transform decay and unit zero count, and deleting factors costs $O_B(L/\sqrt X)$. Even the weaker $O_B(L\ell)$ remainder from the moving line suffices. Subtracting the principal difference gives the actual contribution
$$
 e^{\alpha\tau}\mathscr D(\tau)-\tfrac12 e^{(\alpha-1)\tau}+O_B(L^{-3+o(1)}).
$$

**Actual term on $[L/2,L^2]$.** Move both lines for the retained primitive actual terms alone to $\sigma=1.005$. No pole is crossed by GRH for these nonprincipal characters. On the new lines the absolutely convergent series and primitive orthogonality, including $\chi(-1)$, leave $m+n\equiv0\bmod d'$ for each divisor $d'\mid q$. The original unit restriction can be discarded after absolute values. The congruence has a sum of positive coordinates, with no unbounded free diagonal. For $m+n=jd'$ split at $m=n$ to get
$$
 \sum_{m+n=jd'}\frac{\log m\log n}{(mn)^\sigma}
 \le 2(2/(jd'))^\sigma\log(2jd')
       \sum_{m\ge1}\frac{\log m}{m^\sigma}.
$$
Summing over $j$ and multiplying by $\varphi(d')$ costs $O(d'^{-0.005}\log(2d'))=O(1)$, including $d'=1,2$. Thus the summed actual term is bounded by
$$
 N^{-1+o(1)} e^{\alpha\tau} (Ne^{-\tau})^{1.01}
 = N^{0.01+o(1)}e^{-(1.01-\alpha)\tau}
 \le N^{-0.495+o(1)} .
$$
The endpoint contributes only the constant $e^{\alpha L/2}=e$. No approximation by imprimitive characters at small scales is required.

**Explicit term on $[0,L^2]$.** The discarded parity discrepancies and conductor complement are bounded on the original lines before introducing the scale $X$. This order is essential since $e^{\alpha\tau}$ by itself can be large. The modulus of the original phase is one. The parity discrepancies total $N^{-1+o(1)}$, and the same conductor bound with explicit kernels of size $L^2\ell^{O(1)}$ times polynomial height factors gives $L^{-3+o(1)}$ after integration.

The remaining Mellin expression has multiplier $(1-2^{-z})e^{(\alpha-z)\tau}$. Completing the divisor sum on $\Re z=1.02$ produces $e^{\alpha\tau}\mathscr P(\tau)$ by Mellin inversion at $e^\tau k$ and $2e^\tau k$. In the subtracted conductor-one term the residue is
$$
 N^{1-1}\widetilde F(1)(1-2^{-1})e^{(\alpha-1)\tau}
 =\tfrac12 e^{(\alpha-1)\tau}.
$$
Moving its contour to $1/4$ costs $O_B(N^{-3/4}e^{-(1/4-\alpha)\tau})$. Thus the explicit contribution before subtracting it is
$$
 e^{\alpha\tau}\mathscr P(\tau)-\tfrac12e^{(\alpha-1)\tau}+O_B(L^{-3+o(1)}).
$$
The two principal subtractions cancel exactly in the difference on the first interval. On the second interval the explicit term is bounded by $O_B(e^{-(1.04-\alpha)\tau}+e^{-(1-\alpha)\tau}+L^{-3+o(1)})$.

**Tail and integration.** For $\tau>L^2$ use the exact parity identity and move both lines to real part $1/2+2/L$. The strip has $0<\Re z<1$, the logarithmic derivatives stay to the right of the zeros, and the model is regular there. Local zero expansion bounds, finite Euler products and Stirling give at most $O_B(L^A)$ after integration for some fixed $A$. The shifted height transforms dominate all exponential gamma losses. The phase supplies $e^{-2\tau/L}$ and $|N^z|=e^4$. The squared tail is at most $O_B(L^{2A+1}e^{-4L})$.

Consequently $g(0)=\mathscr D(0)-\mathscr P(0)+o_B(1)$. On $[0,L/2]$ the non-error part has bound $O_B(e^{-(1.04-\alpha)\tau})$, and the second interval has the preceding decaying bounds. The uniform $L^{-3+o(1)}$ error on an interval of length $L^2$ costs $L^{-2+o(1)}$ in the norm. This proves the claimed $N$-independent $C_B$ on the positive half-line.

## 3. Short-box replacement

The comparison needed here is absolute in $u$. A bound only on the real part of a projected integral would be insufficient. Take absolute values after substituting the exact parity identity and change variables back to $(x,y)$. The region lost is $|x|>T$ or $|y|>T$ and $|1-2^{-z}|\le2$. For each character the integral of $|Y|$ on a unit interval about $v$ is $O((L+\log(3+|v|))\ell)$ by counting nearby zeros with multiplicity and integrating each singularity. The unweighted transform tail of the fixed window decays at least as fast as $\exp(-0.53 e^{-B}e^{|x|})$ on the moving line. Thus the actual double products on the lost region cost $O_B(L^2\ell^2 L^{-4.24})$. The explicit products satisfy the corresponding $O_B(L^2\ell^{O(1)}L^{-4.08})$ bound after absorbing polynomial factors.

For the differentiated parity correction Stirling leaves, after the transforms, a bound by a constant times
$$
 L e^{-0.52e^{-B}(e^{|x|}+e^{|y|})}
 \left(1+\frac1{\eta+|x+y|}\right)
$$
times the single logarithmic derivative, before normalized summation. Extract $L^{-4.08}$ on the omitted region. Integrate first in the variable without the logarithmic derivative to pay $O_B(\ell)$, then use the unit-interval estimate in the other variable. The total is $O_B(L^2\ell^2L^{-4.08})$. The same estimates without extraction establish $f_N^\infty\in L^1$ for each $N$. They prove $\|f_N-f_N^\infty\|_1=o_B(1)$ and permit multiplication by any measurable factor of modulus at most one. No half-line norm for the hard-cutoff function is needed.

## 4. Direction, norm and limiting step for the adaptive filter

Fix $N,\epsilon,\delta$ with $\epsilon,\delta>0$. The clipped logarithm $h$ is nonnegative, integrable and compactly supported. Put
$$
 F_\delta(u)=\frac1\pi\int\frac{h(v)}{\delta+i(u-v)}\,dv,\qquad
 k_\delta(\tau)=\frac{1_{\tau\ge0}}{\pi}e^{-\delta\tau}\int h(v)e^{iv\tau}dv.
$$
With $\widehat k(u)=\int k(\tau)e^{-iu\tau}d\tau$, direct integration gives $\widehat k_\delta=F_\delta$. The poles $u=v+i\delta$ lie above the real axis. This confirms the positive-time support and analyticity in the lower half-plane with the convention actually used in $g$. Since $k_\delta\in L^1\cap L^2$, the convolution series $\sum_{n\ge1}(-1)^n k_\delta^{*n}/n!$ converges in both spaces by Young's inequality, with support in $[0,\infty)$. Its transform is $A_\delta-1$.

On the real line $\Re F_\delta$ is the Poisson convolution of $h$, so $\int\Re F_\delta=b$ and $|A_\delta|\le1$. The real linear term is absolutely integrable even though $|F_\delta|$ need not be. Each $F_\delta^n$, $n\ge2$, integrates to zero since the lower semicircle has no singularities and the integrand is $O_{N,\epsilon,\delta,n}(|u|^{-n})$ there for large radius. The series from $n=2$ onward is dominated for fixed $\delta$ by a finite constant times $|F_\delta|^2$. Thus
$$
 \int\Re(1-A_\delta)=b,\qquad
 \|a_\delta\|_2^2
 =\frac{1}{2\pi}\int|1-A_\delta|^2
 \le\frac{1}{\pi}\int\Re(1-A_\delta)=\frac b\pi .
$$
This checks the $2\pi$ normalization in (4).

By Fubini for each fixed $\delta$, using $a_\delta,f_N^\infty\in L^1$,
$$
 \int N^{\alpha+iu} f_N^\infty(u)(A_\delta(u)-1)\,du
 =\int_0^\infty a_\delta(\tau)g(\tau)\,d\tau .
$$
The pairing is bilinear. In particular no conjugation reverses the time direction. Cauchy–Schwarz and (3) bound the modulus by $C_B\sqrt{b/\pi}$. The short-box replacement in the filtered integral costs at most $e^2\|f_N^\infty-f_N\|_1$, uniformly in $\delta$. At each fixed $N$ the Poisson approximation gives $|A_\delta|\to e^{-h}$ almost everywhere. Dominated convergence for $|f_N||A_\delta|$ suffices for the upper limit, with no phase convergence or uniform inverse $L^1$ bound required. The pointwise inequality $|f_N|e^{-h}\le\epsilon/(1+u^2)$ gives $e^2\pi\epsilon$. This proves (5) with the claimed constants.

## 5. Consumer and scope

Fix $B$ as in the candidate, then choose the two small constants after $C_B$ has been fixed. Equations (2) and (5) leave
$$
 C_2 B^2\frac{\varphi(N)L^2}{N^2}r_2(N)
 \ge c_1 B/2-C_1+o_B(1),
$$
with a strictly positive margin. The stated consequence for ordered prime pairs follows. The crude bound on the box from the same parity identity is polynomial in $L$, including the $(1+u^2)$ factor. Thus the clipped logarithm is $O_{B,\epsilon_B}(\ell)$ and the exceptional-set examples are valid, with the fixed multiple of $1/\ell$ chosen after the tolerance. An unspecified $o(1)$ measure does not imply the required budget. A uniform small bound on the original aggregated derivatives throughout the box would suffice since $(1-2^{-z})/d$ cancels the determinant loss and the fixed transforms dominate the remaining growth.

The adaptive choice is valid because the norm of the unfiltered full-line data and the absolute short-box error are controlled independently of the chosen multiplier. This establishes the implication for each modulus meeting the budget. It supplies no estimate of that budget at a particular unresolved modulus and no implication from a single signed lower bound back to a small logarithmic budget.

Reviewed and signed at paper level by **Astra, lean_check**.
