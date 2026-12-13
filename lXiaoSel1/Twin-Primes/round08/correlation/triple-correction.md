# R8c. Restoring a triple-product output through its large common divisor

**Paper candidate.** This extends [R8b, (1)](adaptive-zero-window.md) to the second output choice of [R8 literature](../literature/adaptive-hybrid-arcs.md), including the full signed R7 statistics. It does not reach the rest of the circle. We use the exact same conventions, fixed $0<\delta<1/12$, $\theta=5/6-\delta$, $Q=X^{5/12-\delta}$, $Y_r=X^\theta/r^2$ and smallest-denominator assignment of $\mathfrak D_*$. For
$$
 G(n)=1_{I'}(n)R_\beta(n)(1-\lambda(n))/2,\qquad 1/4\le\beta<1/3,
$$
the normalized integral of the R8b adaptive F and this G over $\mathfrak D_*$ equals
$$
 (1+c_3(\beta))\,\frac L X\sum_{m\in I} F(m)+o(1).\tag{1}
$$
All terms are normalized by $H=SX/L^2$. Only the prime and three-prime layers of G occur. For a prime F paired with a triple G reverse the roles, use the R8b proof with shift $-2$, and keep the same cutoff X and shifted interval. The only changes are conjugate rational phases, the frequency $-2$ Gauss sum with identical bound, and $p\nmid n-2$ for the large prime p dividing n. The signed integral is real because the frequency set is symmetric. Thus it remains to prove (1) for the two adaptive product terms of F and the three-prime part of G.

## 1. Exact nonunit correction

Keep the smooth triple replacement of [R8a §2](zero-window.md), i.e. a common smooth product interval, identical prime-axis cutoffs and a symmetric ordered triple sum divided by six. The logarithmic dyad partition can be expanded after this symmetric description. The sharp-to-smooth change is allowed once on the disjoint union.

For c a unit modulo r, use the primitive extension
$$
 E_{r,c}(n)=\frac{1}{\varphi(r)}
    \sum_{\chi_r\bmod r}\tau_r(\overline{\chi_r})\chi_r(c)\chi^*(n),
$$
where $\chi^*$ denotes the primitive character inducing $\chi_r$. This is $e(cn/r)$ on units. If $(n,r)>1$ on the triple support, there is **exactly one** prime $p>X^\beta$ dividing r; it has exponent one, since $2\beta>5/12$. Write $r=pv,\ n=ph$. Then $(h,v)=1$. Characters nonprincipal at p vanish in the extension at n. For those principal at p, CRT gives
$$
 \tau_{pv}(\overline{\chi_r})=-\overline{\chi_v}(p)\tau_v(\overline{\chi_v}).
$$
Indeed the p component of the additive Gauss sum is $-1$, and multiplication by p in the v component removes the inverse of p. Since $\chi^*(ph)=\chi_v(p)\chi_v(h)$ on the remaining terms, we obtain
$$
 E_{r,c}(ph)=-\frac{e(ch/v)}{p-1}.
$$
Therefore the correct additive transform is the primitive-extension transform **plus** the correction
$$
 \frac{p}{p-1}\sum_{n=ph} G_*(ph)e(ch/v)e(\xi ph).\tag{2}
$$
There is no correction for r without such p. In the primitive-extension transform, (2) of R8b now applies with *all* primitive polynomials over the smoothed triples. In particular there are no exclusions depending on r inside the polynomial. The common-window estimate [R8a (4)](zero-window.md) applies to these three prime axes using $J>100/\delta$. The rest of R8b §§2–6 applies to this part unchanged, because that proof uses the units of **F** only after its explicit nonunit payment, and only the form (2)–(3) of R8b on the G side. On the polylogarithmic arcs every input and output is a unit, so the ordinary SW main term is unchanged. We show that the additional correction costs $o(H)$ in the signed integral.

In (2) we may use the ordered pair h of the other two primes divided by two, with the same cutoffs, times the prime cutoff factor at p. If $p^2\nmid n$ this is exact, even if the two other factors are equal. The discrepancy at $p^2\mid n$ is bounded with support of size $O(X/p^2)$. For each fixed p it is the additive transform of that discrepancy restricted to arcs with $p\mid r$ and multiplied by $p/(p-1)$. Since the assigned arcs are disjoint and a correcting p is unique for each r, its total squared norm is $O(\sum_{p>X^\beta}X/p^2)=o(XL^{-A})$ for all fixed A. Thus it is negligible against F. This prevents an extra charge for repeated p.

## 2. The regular part of (2)

Fix $R\le r<2R$ and p as above; write $Y=X^\theta/R^2$, $M=X/p$ and $v=r/p\asymp R/p$. Both prime factors of h exceed $X^\beta>2R/p$ for large X. Use the primitive expansion on h modulo v. Its polynomial $D_{\chi,p}(t)$ is on two prime dyads with product scale M, **the same t** on both axes. A possible phase of p has modulus one. With the common cutoff $w(ph/X)$, the kernel in [R8a §3](zero-window.md) has variable $z=X\xi$, not $M\xi$; one may absorb $M^{-it}$ in the polynomial. Thus for each primitive conductor $f\le2R/p$ the exact same calculation has length M in the amplitude estimate and still $X^{-1}$ in the squared-norm change of measure.

Specifically the primitive family has parameter
$$
 (2R/p)^2(200Y)=800 X^\theta/p^2\le 800 M^\theta .
$$
Since $M\gg X^{7/12}$, its log is comparable to L and the same choice of near-one constant, increased if necessary, pays the regular terms. We use **one common sparse list for all p in the dyad**: the conductors and height windows in the full $2R,200Y$ family of [R8b §2](adaptive-zero-window.md), including the pole. Restricting it to $f\le2R/p$ only enlarges the list relative to what the shorter length requires if the constant was chosen to include all zeros with $\sigma\ge1-D\log(\log M)/\log M$. For instance taking the X-based D at least twice the required M-based D suffices for large X. Removing the log-power windows then gives, uniformly in p,
$$
 \sum_{f\le2R/p}\sum_{\chi\bmod f}^*
 \int_{|\xi|\le Y/X}|P_{\chi,p}^{\mathrm{reg}}(\xi)|^2\,d\xi
 \ll (M^2/X)L^{-90}= (X/p^2)L^{-90}.
$$
Here regular means the complementary part of the polynomial, including the part outside sparse windows on selected characters. The tail $|t|>100Y$ has negligible cost uniformly over all p by taking the fixed integration order sufficiently large in terms of $\delta$.

When summing over the reduced c modulo $pv$, each reduced numerator of v occurs $p-1$ times. The remaining orthogonality bound $\sum_{v\asymp R/p,\, f\mid v} f/\varphi(v)\ll L$ is as before, even when $R/p\asymp1$. Hence summing over p costs $\ll X L^{-89}\sum_{p>X^\beta,\ p\le Q}1/p\ll X L^{-89}$ per dyad. This is enough by Parseval on the assigned arcs. We have not summed a bound of size X separately for every p.

## 3. Sparse corrections: why no factor p is lost

Each sparse term in (2) has coefficient
$$
 \frac{p}{p-1}\frac{\tau_v(\overline{\chi_v})}{\varphi(v)}\chi_v(c)
 =-p\chi_v(p)\frac{\tau_r(\overline{\chi_r})}{\varphi(r)}\chi_r(c),\qquad f\mid v,
$$
where the extension to r is principal at p. The factor p cancels against the shorter polynomial length M in the amplitude: the kernel can again be written with X in front, exactly as [R8b (3)](adaptive-zero-window.md). Its $h_{\chi,p}(t)$ now has pointwise bound $\ll L^{C}$ on the **same** common frequency windows, zero outside, since the normalized polynomial has denominator M and trivial length $O(M)$ per box. The coefficient $-\chi_v(p)$, the fixed prime cutoff and all phases from the scale change are bounded. Summing boxes costs only log powers. This proves a common integrable pointwise majorant of mass $\le L^{C'}$ for the varying $h_{\chi,p}$; a separate L1 bound per p without a common pointwise majorant would not suffice.

It follows that the edge and transition estimates in R8b §2 apply on all r with a valid p by using the full dyad as an upper bound. At fixed character and t, apply R8b (4)–(9) on the subset of r with a correcting p and $f\mid r/p$, extending coefficient weights by zero off that subset. The extra factor $h_{\chi,p}(t)$ varies only with r and t, not the reduced numerator nor the axes of F; the estimate there allows absolute values after each modulus sum. Integrate the common envelope over t only after using that dyadic estimate. **No new sum over p** is taken after (9), because each r has at most one such p. The correction therefore contributes $o(H)$, proving (1).

Consequently the normalized signed constants in [R7 §5](../../round07/correlation/signed-arcs.md) and exactly the same sufficient thresholds hold with $\mathfrak D_*^c$ as the complementary set. The unique correcting prime argument uses $\beta\ge1/4$ here and is not a blanket assertion for a much smaller output cutoff. The dense regime $2\rho+\tau>5/6-\delta$ still lacks the necessary estimate.
