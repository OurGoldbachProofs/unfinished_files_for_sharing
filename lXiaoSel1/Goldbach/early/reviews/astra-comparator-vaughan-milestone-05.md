# Independent review of the adapted comparator and Vaughan reduction

**I — PASS with the cutoff choice below. P — PASS with the normalization justification below. Parent implication — CONDITIONAL PASS.** The two estimates use classical distribution theorems. The specified Type II estimate is open. There is no numerical improvement or assembled Lean theorem in this review.

Fix even \(N\), \(x=N/2\), \(I=(x/2,x]\), \(Q=(\log x)^L\). Write \(c_d\) for the Ramanujan sum and define
\[
 T(k)=\sum_{\substack{d\le Q\\(d,N)=1}}\frac{\mu(d)c_d(k)}{\phi(d)},\qquad
 b_j^*=\frac N{\phi(N)}{\bf1}_{(j,N)=1}T(N-j),\qquad
 w_j^*=\Lambda(N-j)-b_j^* .
\]

## I. Maximal intervals

For each fixed \(D>0\), a sufficiently large fixed \(L=L(D)\) gives, for every sufficiently large even \(N\),
\[
 \sum_{m\le x^{.49}}\tau(m)^D
 \max_{J}\left|\sum_{mn\in I,\ n\in J}w_{mn}^*\right|
 \le x/(\log x)^D ,
\]
where \(J\) runs over integer intervals and \(\tau\) counts divisors.

For \((m,N)=1\), expand the mask over \(r\mid\operatorname{rad}(N)\). Since \((r,d)=1\), the complete mean of \(c_d(N-mrj)\) vanishes unless \(d\mid m\), when it is \(\mu(d)\). Summing \(\mu(r)/r\) cancels \(N/\phi(N)\). The main term is the number of all integer positions \(n\in J\) with \(mn\in I\), multiplied by \(A_Q(m)=\sum_{d\mid m,\ d\le Q}\mu^2(d)/\phi(d)\). Even the crude incomplete-period bound costs only \(x^{o(1)}Q^2\) per \(m\), uniformly in the interval.

In the reflected prime sum \(x\le N-mn<3x/2\), the residue \(N\bmod m\) is reduced. The maximal-endpoint Bombieri–Vinogradov theorem at \(X=2x\) covers these moving residues. Its divisor-weighted form follows by Cauchy–Schwarz from arbitrary logarithmic savings in the unweighted theorem and the trivial progression bound \(E_m\ll (X/m)\tau(m)\log X\) for the maximal error. Endpoint rounding costs \(O(m/\phi(m))\) per modulus. If \((m,N)>1\), the benchmark vanishes and any contributing reflected prime power must use the unique prime dividing that gcd. There is at most one such power in \([x,3x/2)\).

For \((m,N)=1\) the full mean is \(m/\phi(m)\). The interval length is at most \(2x/m\), so the weighted truncation tail retains \(1/m\). Expanding over \(d\mid m,\ d>Q\) gives a total \(O_D(x(\log x)^{C_D}/Q)\). To infer the claimed saving directly from the checker's (3.17), choose **\(L>C_D+D\)** and the BV saving exponent \(D+2\). The printed \(L>C_D\) alone does not imply the claimed saving from that display. [I/P proof, §§1–4](../workers/check-n-adapted-ramanujan-04/parent-answer.md)

## P. Positive prime-weighted benchmark

For every fixed \(L>0\), eventually for all even \(N\),
\[
 \sum_{n\in I}\Lambda(n)b_n^*\ \ge\ \tfrac14(1-\pi^2/24)x .
\]
Siegel–Walfisz applies at both endpoints in each reduced class \(n=N\bmod e,\ e\mid d\le Q\). Before the mask and normalization the main term is \((x/2)S\), where \(S=\sum_{d\le Q,(d,N)=1}\mu(d)/\phi(d)^2\). The squarefree local factor in the inner Ramanujan average is \(p/(p-1)-1=1/(p-1)\). Removing the largest prime from each negative summand charges a positive admissible index, with total relative charge at most \(\sum_{k\ge1}(2k)^{-2}=\pi^2/24\). The index \(1\) contributes, so \(S\ge1-\pi^2/24\).

The unnormalized progression error is \(O_L(xQ\log^3(2Q)e^{-c_L\sqrt{\log x}})\). The mask removes at most \(Q\log N\) in absolute value since each \(p\mid N\) has at most one power in \(I\). Both errors are \(o(x)\) inside the bracket. First make that bracket positive, then multiply by \(N/\phi(N)\ge1\). To claim the normalized error itself is \(o(x)\), use \(N/\phi(N)\ll\log\log(3N)\). The weaker \(x^{o(1)}\) comparison alone does not prove it. No separate PNT input is needed for I or P beyond the stated distribution results. The recorded finite fixture checks sample arithmetic identities. Fixture · Run output

## Conditional parent reduction and exact missing estimate

With \(U=V=x^{.24}\), the identity
\[
\Lambda=\mu_{\le U}*\log-\mu_{\le U}*\Lambda_{\le V}*1+\Lambda_{\le V}
+\mu_{>U}*\Lambda_{>V}*1
\]
follows from \(\log=\Lambda*1\) and \(\mu*1\) equal to the convolution identity. Maximal-interval partial summation costs one \(\log x\) in the first term. In the second term the coefficient has modulus at most \(\log m\) and support \(m\le UV=x^{.48}\). The third term vanishes on \(I\).

For the last term the exact outstanding obligation is
\[
\left|\sum_{\substack{(x/2)^{.24}<m\le x^{.76}\\ mn\in I}}
\underbrace{\mu(m){\bf1}_{m>U}}_{\xi_x(m)}
\underbrace{\frac{\sum_{d\mid n,\ d>V}\Lambda(d)}{\log x}}_{\kappa_x(n)}
w^*_{mn}\right|\ll_{D,L}x/(\log x)^D .
\]
The unnormalized last term equals this signed sum times \(\log x\), before taking absolute values. The weights have modulus at most one on the support. A nonzero second weight forces \(n>V\), hence \(m\le x/n<x/V\). The first inequality allows \(mn=x\). The arbitrary-coefficient Type II bound would suffice. This deduction needs only the displayed pair. [Vaughan derivation](../workers/derive-exact-vaughan-consumer-04/parent-answer.md) · [Fresh check](../workers/check-exact-vaughan-consumer-05/parent-answer.md)

Cancellation must survive in \(w^*\). In the all-coefficient version, take \(N=2^j\), select odd \(x^{.30}<m\le2x^{.30}\) with \(\xi_m=1\) there and zero elsewhere, and take \(\kappa_n=1\). BV gives the reflected \(\Lambda\) piece \((x/2)\sum_m1/\phi(m)+o(x)\gg x\), and I gives the same main term for the comparator. Thus the separate smallness proposals (6.2) and (6.3) fail for this allowed pair.

For a requested saving \(B>0\), fix \(D=B+2\), then a single sufficiently large \(L\) for which the displayed missing estimate is assumed. Use the same \(Q\) throughout and take the maximum of the eventual thresholds. I and that estimate give \(\sum_{j\in I}\Lambda(j)w_j^*=O_{D,L}(x/(\log x)^{D-1})\). By P the actual nonnegative \(\Lambda(j)\Lambda(N-j)\) correlation is then \(\gg x\). Either argument being a proper prime power costs in total \(O(\sqrt N\log^3N)=o(x)\), including the retained midpoint. This conditionally gives a prime pair for each sufficiently large even \(N\). This last deduction requires no pointwise envelope for \(b^*\).
