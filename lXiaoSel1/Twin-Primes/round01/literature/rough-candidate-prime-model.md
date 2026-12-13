# R1 / literature: precise extraction of the local prime model on fixed-power rough composites

**Scope:** paper derivation for internal checking; the true-prime discrepancy below is OPEN. No formalization, independent proof certification, external submission or priority claim. This supplements [the lead's B1 contract](../lead/B1-contract.md) and uses [R1-BV](../sieve/r1-bv.md) only in the last numerical examples. All logarithms are natural.

## A. A model that can be evaluated, without an independence assumption

Put \(L=\log X,\ M_0=X/L,\ \mathfrak S=2\prod_{q>2}(1-(q-1)^{-2}),\ H=\mathfrak S X/L^2\). In products indexed by \(q\), only primes are used. For fixed \(B>0\), put \(w=L^B\) and
\[
  \Lambda_w(n)=\prod_{q\le w}\frac{q}{q-1}1_{q\nmid n},\qquad
  \mathfrak S(w)=2\prod_{2<q\le w}\left(1-\frac1{(q-1)^2}\right)
  =\mathfrak S+O(1/w).
\]
This is the convention in [Hughes, Sec. 1](https://arxiv.org/html/2612.15815v1#S1); the following model calculation needs no result from that preprint.

**Proposition.** Suppose \(S\subset(X,2X]\) has a bijective parameterization \(m=dh\) with \(d\) from any subset of positive integers \(\le 2X^{1-\rho}\), \((d,\prod_{q\le w}q)=1\); for each \(d\), the variable \(h\) runs over primes in an interval contained in \((X/d,2X/d]\). Here \(\rho>0\) is fixed; a fixed finite number of disjoint intervals per \(d\) works also. For any fixed \(A>0\),
\[
 \sum_{m\in S}\Lambda_w(m+2)=\mathfrak S(w)|S|+O_{A,B,\rho}(X/L^A). \tag{1}
\]
The same holds, with the main term weighted in the same way, for an arbitrary multiplier of modulus at most one depending only on \(d\). A bounded number of endpoint changes in each interval costs \(O(X^{1-\rho}\log w)\).

**Proof.** Fix \(d\), write \(Y=X/d\gg X^\rho\), and let \(N_d\) count the primes in its interval. Then \(h>w\), and parity causes no exclusion at 2. At each odd \(q\le w\), precisely one nonzero class of \(h\bmod q\) is forbidden: \(-2d^{-1}\). For squarefree \(e\) composed of such odd primes all exclusions occur together in one reduced class modulo \(e\).

Apply the upper and lower Bonferroni sums through the adjacent even and odd orders \(2J,2J+1\), with \(J=\lceil\log L\rceil\), to the count of primes avoiding every forbidden class. Only \(e\le w^{2J+1}=\exp(O_B((\log L)^2))\) occur; each squarefree \(e\) occurs at most once in each sum. At each of the two endpoints apply classical Bombieri--Vinogradov with the maximum over reduced residue classes **inside** the sum over moduli, as stated after [Pascadi (1.1)](https://arxiv.org/html/2505.00653v2#S1.E1). The endpoints are comparable to \(Y\); the moduli are below \(Y^{1/2}/(\log Y)^C\) for any fixed \(C\) eventually. Thus we can replace counts by \(N_d/\varphi(e)\) at total cost \(O_{A,B,\rho}(Y/L^{A+4})\). No distribution for primes in a modulus comparable to \(d\) is used: \(d\) affects the residue only.

The corresponding product is \(\prod_{2<q\le w}(1-1/(q-1))\); its two Bonferroni approximations differ by at most
\[
 \frac{\big(\sum_{2<q\le w}1/(q-1)\big)^{2J+1}}{(2J+1)!}
 \le \left(\frac{O_B(1+\log\log L)}{2J+1}\right)^{2J+1}
 \ll_{A,B} L^{-A-4},
\]
using Mertens on the numerator. Multiplication by \(\prod_{q\le w}q/(q-1)=O(\log w)\) gives the asserted factor \(\mathfrak S(w)\), and summing the errors uses \(\sum_{d\le 2X^{1-\rho}}X/d=O(XL)\). This proves (1).

**Consumers.** Let \(R_\sigma=\{X<m\le2X:P^-(m)>X^\sigma\}\) for fixed \(\sigma>0\). Peel off a largest prime \(h=P^+(m)\) and put \(d=m/h\). For \(d>1\) require \(P^-(d)>X^\sigma,\ P^+(d)\le h,\ h>X^\sigma\); equality in the first comparison with \(h\) admits repeated largest factors and does not duplicate any integer. For \(d=1\) use just the prime interval. All conditions on \(h\) are interval conditions. Thus (1) works for \(P\), for \(C_1=R_a\setminus P\), for \(D_0=R_b\setminus R_c\) by subtraction, and for each exact \(\Omega\)-layer by restricting \(\Omega(d)\). For the latter two composite sets \(D_0\) can equivalently be selected by its least prime factor in \(d\). No rate for actual primality has been assumed.

## B. Exact residual and thresholds on the frozen example

Define \(E(S)=\sum_{m\in S}(\Lambda-\Lambda_w)(m+2)\), where \(\Lambda\) is von Mangoldt, not the primality indicator. Since every prime \(m+2\) in this window contributes at least \(L\),
\[
  N(S)\le\frac{\mathfrak S(w)|S|+E(S)+O(X/L^A)}{L}. \tag{2}
\]
For signed comparisons use
\[
 N(S)=\frac{\mathfrak S(w)|S|+E(S)+O(X/L^A)}{L}
       +O\big(N(S)/L+\sqrt X L\big), \tag{3}
\]
because the variation of \(\log(m+2)\) from \(L\) is bounded on this window and proper prime powers contribute \(O(\sqrt X L^2)\) before dividing by \(L\). The lead/sieve bounds imply \(N(C_1),N(D_0)=O(H)\) for their fixed cuts, so with \(A>1\) the additive costs are \(o(H)\).

* Taking \(a=c=1/8,\ b=1/32\), the proposed bounds \(T\ge4.392H,\ C\le3.62M_0\) make
  \(E(C_1)\le 0.76\,\mathfrak S X/L\) sufficient along arbitrarily large scales: then \(N(P)\ge(0.012-o(1))H\). It is not necessary.
* For \(k=C/D\), (1) cancels the entire truncated main term in \(N(C_1)-kN(D_0)\), leaving \((E(C_1)-kE(D_0))/L+o(H)\). Under the proposed bounds a sufficient fixed numerical inequality is \(E(C_1)-kE(D_0)\le0.44\,\mathfrak S X/L\), since \(4.392-(3.62/12.948)14.088-0.44>0.013\).
* For \(k_*=1/4\) one must retain \(\mathfrak S(w)(C-D/4)\). With the same conservative cardinality bounds \(C-D/4\le0.383M_0\), it suffices to show \(E(C_1)-E(D_0)/4\le0.47\,\mathfrak S X/L\); then \(\mathcal J\le(0.853+o(1))H\).

**No circular inference.** (1) is a local-model evaluation; (2) and (3) isolate the *unpaid* discrepancy. Applying (1) to primes \(P\) only evaluates their model, not their true shifted-prime count. These rewritings alone do not improve an unconditional bound on twins.

## C. What the recent shifted-primes paper can actually control

[Hughes, arXiv:2612.15815v1, Theorems 3, 7, 12 and Corollaries 10, 11](https://arxiv.org/html/2612.15815v1#S1) is a recent preprint, not independently certified here. This section records consequences **if those inputs are used**, not a premise of (1).

1. Set \((\mathfrak a,\nu)=(1,-2)\). For \(z=X^\sigma\) and real \(u\), \(f(m)=1_{P^-(m)>z}e^{iu\Omega(m)}\) is multiplicative, bounded by one and allowed to vary with \(X\). Integration against \(e^{-iju}\) isolates \(\Omega=j\) with no norm loss. Alternatively subtract the \(j=1\) class from the total. With \(L^{B_0}\le w\le\exp(\sqrt L)\) Theorem 3 gives \(O(XL^{-1/2+\eta})\), not the \(X/L\) scale of (2). Use the same \(w\) at both endpoints, choosing \(B>B_0\). Proper powers and boundary shifts of two integers are negligible.
2. Theorem 7 improves this for the majorant \(F(m)=1_{P^-(m)>z}\): one may take \(\delta=0,\ C=1\) there, and \(\sum_{q\le2X+2}F(q)/q=O_\sigma(1)\). Its error is \(O_{\sigma,\eta}(X L^{-1+\eta})\). A fixed positive \(\delta\) fails its hypothesis (1.1) on \(2<q\le z\). No gain over the trivial order-estimate from sieving both factors follows at fixed-power roughness. Letting \(\eta\) tend to zero without controlling the constants is invalid. Proposition 4 forbids a uniform \(o(X/L)\) error for all one-bounded multiplicative functions, not for this specific family.
3. The marked bands in [Sec. 2](https://arxiv.org/html/2612.15815v1#S2) lie below \(\exp(L^\vartheta),\ \vartheta<1/2\). For each fixed \(\sigma>0\), all of \(R_\sigma\) has zero marks eventually. The arbitrarily strong marked estimate thus has no direct support in \(C_1,D_0\); see also Remarks 41-42. Corollary 10 gives sign balance of squarefree \(p-2\) with \(\log z\le L^{1/2-2\eta}\), not \(z=X^\sigma\). Corollary 11's Sathe--Selberg asymptotic requires \((j-1)/\log L\) in a compact subset of \((0,3)\), excluding fixed \(j\).

**Positive but different control.** Fix \(c_*>1\) with \(c_*\ge2\), \(0<\vartheta<1/2\), and \(0<\kappa<\min\{\vartheta,(1-2\vartheta)/3\}\). Apply Theorem 12 with target accuracy \(A=4\). It supplies fixed \(K_0\ge1,B_0\). Choose the first \(K_0\) bands in that theorem: \(s_i=L^\kappa(8c_*)^{i-1}\) and \(e^{s_i}<q_i\le e^{c_*s_i}\). Take
\[
 D_*=\{m=dh\in(X,2X]:d=\prod_{i=1}^{K_0}q_i,\ q_i\ {\rm prime\ in\ band\ }i,\ h\ {\rm prime}\}.
\]
Then \(d=X^{o(1)},\ h=X^{1-o(1)}\); the factorization is unique, \(\Omega(m)=K_0+1\), and the small bands lie entirely above \(w=L^B,\ B>B_0\). Theorem 12 with \(\nu=-2,\xi=1\), restricting the outer cofactor to primes by its absolute values, gives \(E(D_*)\ll X/L^4\) (changing the \(m+2\) window at the endpoints costs \(O(L)\)). By the prime number theorem uniformly for these \(d\), followed by Mertens in each independent band, \(|D_*|\sim (X/L)(\log c_*)^{K_0}\). Applying (1) and then (3) gives
\[
  \frac{N(D_*)}{|D_*|}\sim \mathfrak S/L.
\]
This is a nontrivial **fixed \(\Omega\), fixed shift, composite-only** comparison set if the cited preprint is accepted; its least factor is subpower, not in the frozen annulus. It does not turn the prime-cofactor estimate with \(K_0\) compulsory marks into the zero-mark estimate that would be needed for the conjecture.
