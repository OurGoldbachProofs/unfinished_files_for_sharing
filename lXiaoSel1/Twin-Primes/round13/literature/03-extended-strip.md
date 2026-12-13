# R13 | The larger recentered union, including its overlap

**Paper evidence class.** This deduction uses [Hughes, arXiv:2612.15815v1, Theorem 12, second inequality, and §2](https://arxiv.org/html/2612.15815v1#S1), [03 (T), pinned ffde79a](https://github.com/OurGoldbachProofs/anon-manuscript/blob/ffde79a89b96c8f37aa0bcf49f5bcbf573722112/03-polylog-short-interval-elliott/paper/main.tex#L310-L346) via [our intersection argument](03-high-band-intersection.md), and the classical Möbius BV input in [R11 §4](../../round11/lead/paper-only-hughes-strips.md). No claim of an independent proof of those source theorems or of a Lean check of the transfer. The two band sources are related, not independent confirmations of the same proof.

## 1. Quantitative single strip against the prime error

Take \(X\) large, \(L=\log X,\ 0<a<1/6,\ 1\le T\le\exp(C L^a)\), C fixed. Let \(C_\alpha(m)=1_{m\ \mathrm{odd}}\sum_{B\le T,\ B\mid m}\alpha_B\mu(m/B)\log B,\ |\alpha_B|\le1\). For each fixed \(\eta>0\) there is a fixed \(b>0\) so that \(w=L^b,\ \Lambda_w(n)=\prod_{p\le w}(1-1/p)^{-1}1_{p\nmid n}\) give, for any \(I\subset[X-2,2X+2]\) and \(\nu=\pm2\),
\[
 \left|\sum_{n\in I} C_\alpha(n+\nu)(\Lambda(n)-\Lambda_w(n))\right|
 \ll X L^{-1/2+3a+\eta}. \tag{P}
\]
In particular \(\alpha_B\) may be the sign of each inner sum over the other variable, so this single-strip bound permits summing absolute values over B. No such statement about absolute values over individual pairs B,Q follows from (P).

**Dyadic ranges.** For each end y of I, decompose the prefix up to y into \((x,2x]\) with \(x=y/2^j\) down to \(X/L^{100}\), with \(O(XL^{-97})\) total loss below that order by the divisor first moment. On each range \(\ell=\log x=L+O(\log L)\); use the original band construction with \(\ell\), its start \(\ell^\kappa\), and retain only \(w_i>(2+2C)\ell^a\). All retained primes exceed T. Parameters \(\vartheta,\kappa,c,\gamma\) as in the intersection argument give \(\gamma>1/2-a-\eta/4\). Choose Theorem 12 with \(A=60\), and take its own fixed \(K_0,B_0\). Increase b to \(B_0+1\) or more so \(\ell^{B_0}\le w\le\exp(\ell^{1-\kappa})\) throughout. All cutoffs T and coefficients on B stay fixed. Dyadic decomposition is on **n**, the argument of \(\Lambda\), not on \(n+\nu\).

**Heavy part.** Decompose \(C_\alpha(n+\nu)H(n+\nu)\), where H requires at least \(K_0\) occupied retained bands, as in the [intersection proof](03-high-band-intersection.md). With J a \(K_0\)-subset, let u be the product of one prime from each chosen band. Theorem 12 bounds
\[
 \sum_t\left|\sum_{u\in A_J,\ x<ut-\nu\le2x}
     \mu(u)(\Lambda-\Lambda_w)(ut-\nu)\right|\ll x\ell^{-60}.
\]
Its \(\xi_p=-1\) requirement here is satisfied; the absolute value on each t permits arbitrary bounded multipliers on t, in particular the clipped \(\Gamma_J(t)/\ell^{20}\) with \(C_\alpha(t)\) and the first-occupation/multiplicity factors from the companion argument. Restoring the norm and summing \(O((1+\log \ell)^{K_0})\) choices is harmless. The lost clipped tail is at most
\[
 O\left(\ell^{2-19}\sum_{m\asymp x}\tau(m)^2\right)=O(x\ell^{-14}),
\]
as \(\Lambda+\Lambda_w\ll\ell\). The large square exceptions are smaller than any log power by Cauchy as before. This uses the **second inequality** of Theorem 12 only, not the assertion about arbitrary multiplicative g, nor a variable shift.

**Light part, prime side.** Ignore higher powers of primes at cost \(x^{1/2+o(1)}\). Fix at most \(K_0-1\) omitted bands and one odd \(B\le T\), so \(m=n+\nu=Bd\). For odd primes \(p\le z=x^{1/100}\), \(p\nmid B\), forbid the single residue \(Bd-\nu=0\bmod p\) and also \(d=0\bmod p\) for all retained primes outside the omissions. These two residues are distinct. All retained primes eventually lie below z, and none divides B. Primes dividing B do not obstruct \(Bd-\nu\) because \((B,\nu)=1\). Write \(\rho(p)\in\{1,2\}\) for the number forbidden at each sieving prime and \(g(p)=\rho(p)/p\). The interval for d has length \(x/B\). For completeness the elementary upper sieve yields
\[
 \#d\ \ll \frac{x}{B}\prod_{p}(1-g(p))+x^{1/5+o(1)}
 \ \ll\ \frac{x}{\varphi(B)\ell}\ell^{-\gamma}+x^{1/5+o(1)}. \tag{S}
\]
To verify the first inequality put \(Y=x^{1/10}\), \(h(p)=g(p)/(1-g(p))\) and use squarefree products of the sieve primes. In the probability distribution proportional to \(h(r)\), the mean of \(\log r\) is \(\sum g(p)\log p\le2\log z+O(1)<(\log Y)/2\), so \(G=\sum_{r\le Y}h(r)\ge\prod_p(1-g(p))^{-1}/2\). The Selberg square with
\[
 \lambda_d=\frac{\mu(d)}{G}\prod_{p\mid d}(1-g(p))^{-1}
            \sum_{\substack{r\le Y/d\\(r,d)=1}}h(r)
\]
has \(\lambda_1=1,\ |\lambda_d|\le1\) (in G include all products of the displayed r and divisors of d). Its main quadratic form is \(1/G\): diagonalize \(g([d,e])=g(d)g(e)\sum_{u\mid(d,e)}1/h(u)\), then \(\sum_{u\mid d,\ d\le Y}\lambda_d g(d)=\mu(u)h(u)/G\) by inversion. The CRT counting errors are at most \(\sum_{d,e\le Y}\rho([d,e])\ll Y^2x^{o(1)}\). This proves the first inequality. For the second use Mertens, the omitted primes dividing B, and the incremental high-band product \(\prod(1-1/(p-1))\ll\ell^{-\gamma}\).
 
Multiply by \(O(\ell)\) for prime logarithms. Sum over B with \(\log B\), using \(\sum_{B\le T}\log B/\varphi(B)\ll(1+\log T)^2\) from \(B/\varphi(B)=\sum_{d\mid B}\mu^2(d)/\varphi(d)\) and the convergent product for \(\sum_d\mu^2(d)/(d\varphi(d))\). The omitted sets cost \(\ell^{o(1)}\). This yields \(O(x\ell^{2a-\gamma+o(1)})\). For example at \(B=3,\nu=2\), \(p=5\) if retained forbids \(d=4,0\bmod5\), whereas \(p=3\) is absent. This is a check of the local factors, not a real large-X band.

**Light part, model side.** Simply bound \(\Lambda_w\ll_b\log L\). Sieve only the remaining high primes for \(d\ne0\bmod p\) using (S) with these primes alone and one residue. This saves \(\ell^{-\gamma}\); the factor \(\log L\) is absorbed. Thus after summing the geometric ranges (P) follows.

## 2. Which union this changes

Use \(A'(m)=\sum_{d\le D,\ d\mid m}\mu(d)\log(m/d),\ R'=\Lambda-A'\). With
\[
 D=\sqrt X e^{-L^{1/10}},\qquad T=\exp\{2L^{1/10}-(\log L)^2\},
\]
each \(B\le T\) satisfies \(2D/\sqrt{X/B}\le2e^{-(\log L)^2/2}\). Thus the same Möbius BV and finite inclusion-exclusion proof as [R11 §4](../../round11/lead/paper-only-hughes-strips.md) applies, with arbitrary \(\alpha_B\) bounded by 1: after \(m=Bd\) the odd d occupy reduced classes modulo \(2e\), \(e\le D\), or the even-free small-prime products from the model. Each estimate \(O_A((X/B)L^{-A})\) absorbs all logarithms and summation over B. It follows from (P) that the sums of \(C_\alpha(m)R'(m+2)\) and \(R'(m)C_\beta(m+2)\) are \(O(X L^{-1/5+\eta})\), and the overlap costs \(O(X L^{-2/5+\eta})\) by (I). The fixed smooth weight \(V(m/X)\) is allowed by partial summation.

Taking all coefficients 1, the **signed** union of \(B\le T\) or \(Q\le T\) in the recentered two-long sum is therefore \(O(X L^{-1/5+\eta})\), by adding the two strips and subtracting the overlap once. It avoids the removed corner \(de\le X^{1.02}\) since one divisor is at least \(X/T\) and the other exceeds D. This is a strict range enlargement over R11 relative to that same D. It leaves both cofactors above T, still with \(BQ<5X^{.98}\) outside the small corner. For a separate decomposition one could choose \(D=\sqrt X e^{-L^a}, T=e^{L^a}\) with any fixed \(0<a<1/6\); the strip proof alone works there. Different D's do **not** yield simultaneous deletions. No fixed positive power of X is attained, and no true-prime pair asymptotic is inferred.
