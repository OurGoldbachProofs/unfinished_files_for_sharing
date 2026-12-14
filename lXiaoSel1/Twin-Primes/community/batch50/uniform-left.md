# A uniform fixed-class left-product estimate for B43

**Result.** Keep every original B43 (6) label, its coefficient, the common integer \(s\), and the original integral against \(dq'/\log q'\). Let \(L=\log X\), \(E_0=X^{.009}\), \(D=X^{.165}\), and \(f=v_1v_2v_3\) with the original three disjoint prime bands. For odd squarefree \(E_0<e\le D\), \((e,f)=1\), put
\[
 b=(e,3),\qquad M=pfe/b,\qquad K=bM=pfe,\qquad m=[6,pr'fe]=6r'M .
\]
For \(R=X^{.502}\), the part of [B43 (6)](../batch43/third-dispersion.md#4-the-only-remaining-error-and-a-one-sided-sufficient-target) with \(M\le R\) is \(O_A(X^2L^{-A})\) for every fixed \(A\). This includes \(3\mid e\) and the \(r'^2\) lift in \(m\) when \(r'\mid e\); reduced-class incompatibilities still give zero as in B43. In fact the same proof works for each fixed \(R=X^\theta\) with \(1/2<\theta<53/105\). At \(\theta=.502\), every \(e\le X^{.1076}\) is covered and the exact cutoff is \(e/(e,3)\le R/(pf)\). An even \(e\) contributes nothing. This proves a uniform extension of [B48](../batch48/minimum.zh.md), not a new estimate for the moving right residue or for the remaining one-sided inequality in B43 (8).

## 1. Do not put the mod-3 condition into the SW sequence

Whenever the two true windows intersect, \(r\asymp r'\) and \(r'<2X^{.016}\). Fix \(r'\asymp R_0\), and set \(U\asymp R_0\), \(V\asymp X/R_0\). Use the following two sequences, independent of \(K,p,f,e\):
\[
\begin{split}
 A_{r'}(r)&=1_{\text{original true }r\text{ window},\ r'/3<r<3r'}
                 \frac{r'}r\,\frac{2\log r}{\log(2X+2)},\\
 B_{r'}(s)&=1_{(s,6)=1,\ X<r's-2\le2X}
        \sum_{\substack{p'\ {\rm original\ true\ prime}\\p'\mid r's-2}}
                      \alpha_{p'}\,P((r's-2)/p').
\end{split}
\]
Both are nonnegative and bounded. The second has at most one nonzero representation, because its two prime factors lie in disjoint short and long ranges. In particular it is still the original **true** \(p'q'\) sequence, not an averaged semiprime density. With \(Z=rs\), the first row condition is exactly
\[
           X+2<Z\le 2X+2,\qquad Z\equiv2\pmod K.
\]
Thus **retain 3 in \(K\) when \(3\mid e\)**. The residue is the same fixed \(a=2\) for all odd \(K\). In the raw count for \(3\mid e\), \(B_{r'}\) forces \(r's\equiv1\pmod3\), and \(Z\equiv2\) then forces \(r\equiv2r'\pmod3\). No such restriction is put into \(A_{r'}\), where it would fail full Siegel–Walfisz already at modulus 3.

Apply the weight
\[
 W_{p,f,e;r'}(Z)=\frac Z{r'}\,\kappa_f((Z-2)/p,e),
 \qquad c_{p,r',e}=\mu(e)\alpha_p\frac{2\log r'}{\log(2X+2)} .
\]
On the left window \(W\) has sup norm plus total variation \(O(V)\): there are at most eight original terms in \(\kappa_f\), each with a fixed support choice \(f_S e\le D\) and monotone log ratio there. The factors \((Z/r')(r'/r)\) give **one** \(s\). In particular we do not replace \(\log q\), the original \(\alpha_{p'}\), or the original signed coefficient \(\mu(e)\kappa_f(q,e)\).

For \(M\le R\), \(K\le3R\) and \(e<3X^{\theta-.3921}\). Hence \(p\) is the unique possible prime factor of \(K\) above \(X^{.15}\); \(e\) cannot contain two further primes in the three tag bands, each \(>X^{.079}\). Thus \(K\) has at most two representations by \(p,f,e\), or at most four for the normalized \(M\) when \(b\) is not fixed. The modulus cut depends only on \(K\) and the recovered \(b\). Label-specific \(W,c\) are inserted **after** the summed maximum estimate.

## 2. The published estimate, maximal endpoint, and nonunits

Use [Fouvry–Radziwiłł, Ann. Sci. ENS 55 (2022), pp. 538–539, Definition 1 and Corollary 1.1(ii), eq. (3)](https://smf.emath.fr/sites/default/files/2023-04/ens_ann-sc_55_537-568__sample.pdf#page=5) ([preprint eq. (4)](https://arxiv.org/html/1811.08672v1)). The theorem bounds the sum over a modulus dyad of the absolute difference between the fixed-class product count and its \((rs,K)=1\) total divided by \(\phi(K)\). It allows an arbitrary bounded long sequence and requires the short sequence to be SW with an auxiliary coprimality test. Here the short sequence is \(A_{r'}\). Its support restrictions are intersections of intervals, and the prime multiplier has bounded sup norm and total variation, uniformly in \(r'\). At prime scale \(N\asymp U\), ordinary SW with partial summation gives the required estimate for \(q\le(\log N)^C\), with \((r,w)=1\) removing at most \(\omega(w)\) primes, absorbed by the allowed \(\tau_2(w)\) in the error. For \(q>(\log N)^C\) the elementary bound \(O(N/q+1+N/\phi(q))\) is enough for any prescribed log saving by increasing \(C\), using \(\phi(q)\gg\sqrt q\). Test dyads intersecting the support have size comparable to \(N\). Thus no SW assumption on \(B_{r'}\) is made.

For the corollary put the short and long sequences in dyads \((N,2N]\), \((T,2T]\) with \(NT\asymp X\). For a nonempty product window \(x<rs\le2x\), one has \(NT/2\le x\le4NT\). At \(\theta=.502\) take \(\varepsilon=.001\); \(N\gg X^{.015}\), \(N\ll X^{.016}\), and \(3R<x^{53/105-\varepsilon}\) for large \(X\), while \(N<x^{7/90-\varepsilon}\). For general fixed \(\theta<53/105\) choose \(0<\varepsilon<\min(.001,(53/105-\theta)/2)\). All these are strict exponent inequalities, and \(1\le |a|=2\le x/12\).

For a common upper endpoint \(y\) in the left window, expand \(rs\le y\) on a dyad rectangle as the union of the nonempty dyads \((y/2^{j+1},y/2^j]\), and subtract the analogous count at \(X+2\). There are \(O(1)\) nonempty product windows. Summing over modulus dyads costs only logs. To put the maximum over \(y\) inside the modulus sum, first use a common grid with mesh \(\asymp X/L^J\). The grid estimate follows by increasing the log saving in the corollary. Both fixed-class and unit-centred cumulative sums are nondecreasing. Between consecutive grid nodes the extra error, beyond the larger endpoint error, is at most the **unit-centred main** increment. This is \(O((X/L^J+R_0)/\phi(K))\), because the uncentred count per \(r\asymp R_0\) on an interval of length \(h\) is \(O(h/r+1)\). Use \(\sum_{K\le3R}1/\phi(K)\ll L\). Partial summation against \(W\), the bounded label multiplicity, and the \(O(R_0)\) choices of outer \(r'\) now give \(O_A(X^2L^{-A})\).

**Which nonunits are being paid?** The theorem's principal term is the true sum with \((r,K)=(s,K)=1\), not the unrestricted true product sum. If written using a primitive character \(\chi_d\) inducing one modulo \(K\), the nonprincipal packet contains
\[
 \chi_d(r)\chi_d(s)
       \sum_{\ell\mid(r,K)}\mu(\ell)\sum_{k\mid(s,K)}\mu(k).
\]
For \(\ell>1\) the short prime fixes \(r=\ell\asymp R_0\), necessarily \(\ell\mid e\); \(\ell=3\) cannot occur. These packets are included in the theorem. One can also bound them separately: write \(s=kj\); nonzero lifting forces \((d,\ell k)=1\), \(d[\ell,k]\mid K\). Summing \(1/\phi(K)\) costs \(O(L/(\phi(d)\phi([\ell,k])))\). For a primitive conductor dyad \(D_0\le 3R/[\ell,k]\), Cauchy and the one-sequence multiplicative large sieve (a dyadic prefix decomposition for the endpoint) give
\[
 L^{O(1)}
 \sqrt{(D_0^2+V/k)(V/k)}
 \ \ll\ L^{O(1)}\big(V/k+(3R/[\ell,k])\sqrt{V/k}\big).
\]
After \(1/\phi([\ell,k])\) and summing over \(\ell,k\), this is
\[
 L^{O(1)}\big(V+(3R)\sqrt V/R_0\big).
\]
Indeed, for \(\ell\nmid k\) factor \(\phi(\ell)\phi(k)\); for \(\ell\mid k\) let \(k=\ell h\) and use squarefreeness, giving at least another \(1/R_0\) in the \(V\) term, and \(1/\sqrt{R_0}\) in the latter. Both series in \(k\) or \(h\) converge. This has a fixed power saving since \(\theta+1/2-\tfrac32(.015)<.983\) and \(V\ll X^{.985}\). It does **not** use the half-level inequality \(D_0^2\ll V/k\), which can fail when \(k=\ell\). The remaining \(\ell=1\) packet with all \(k\) is handled through the published **unit-centred** estimate, not by separately extending B48's double large sieve above the half level.

## 3. Recover the original modulus and its original prime integral

The temporary removal of \(s(r-r')^2>X\) admits at most \(|r-r'|\le\sqrt{r'}\). Given \(r,r',K\), the raw count has \(O(V/K+1)\) choices of \(s\), or none if \(r\mid K\). On a scale \(R_0\) the resulting weighted error is
\[
 O(X^2L/\sqrt{R_0}+X\sqrt{R_0}\,(3R)).
\]
The last endpoint exponent is at most \(1+\theta+.008<1.513\); the unit principal term and the original integral have near-star cost \(O(X^2L^{O(1)}/\sqrt{R_0})\), by their \(1/\phi(K)\) or \(1/\phi(m)\) factors. Off that boundary \(p'=p\) is automatically impossible in the raw count: it would imply \(p\mid r-r'\), while \(0<|r-r'|<p\). Its left principal mass can be dropped before calibration, since for \(p'=p\) there is only one \(s\)-class modulo \(p\); it costs \(O((X^2/X^{.15}+XR_0)L^{O(1)})\). Removing \((r,M)=1\) **from both principal expressions** costs \(O(X^2L^{O(1)}/R_0)\): only \(O(1)\) short primes divide a given \(M\). In the raw count nothing is changed.

In the new principal expression \((s,K)=1\) is equivalent to \((s,M)=1\), since \(B_{r'}\) already imposes \((s,6)=1\). Expand in \(k\mid(s,M)\), and put \(T_0=L^B\). The \(k>T_0\) terms cost \(L^{O(1)}(X^2/T_0+XR_0)\): each \(k\) retains at most \(O(V/k+1)\) integers \(s\), and
\(\sum_{K\le3R,\,k\mid K}1/\phi(K)\ll L/\phi(k)\).
For \(k\le T_0\), expand \(B_{r'}\) at the actual prime \(p'\). In terms of \(t=p'q'=r's-2\) the conditions are
\[
 t\equiv-2\pmod{r'k},\qquad t\equiv5\pmod6 .
\]
They give one reduced class of \(q'\) modulo \(6r'k\): \(k\) is coprime to 6 and below \(r',p'\). For fixed \(k,p'\asymp P_0'\), apply ordinary maximal prime BV averaged over \(r'\) at length \(X/P_0'\), since the moduli \(6r'k\ll X^{.016}L^B\) are well within range. The weighted endpoint error costs \(V\), the free \(r\) costs \(O(R_0)\), \(\sum 1/\phi(K)\) costs \(O(L)\), and the dyadic \(p'\)-sum multiplies the \(X/P_0'\) BV scale by \(O(P_0')\). The finitely many dyads and the \(L^B\) choices of \(k\) are absorbed by the log saving. In particular the integral still has the original \(q'=\nu\), \(s(\nu)=(p'\nu+2)/r'\), \(q(\nu)=(rs(\nu)-2)/p\), and \(s(\nu)\kappa_f(q(\nu),e)\). Its new coefficient, besides the unchanged label weights, is
\[
 \frac{1}{\phi(K)\phi(6r')}
             \sum_{\substack{k\mid M\\k\le T_0}}\frac{\mu(k)}{\phi(k)}.       \tag{1}
\]

For comparison, the original \(m\)-principal term has the following exact additional class tests off the star edge and with \(p'\ne p\):
\[
 (r,M)=1,\qquad (r-r',M_*)=1,\quad
 M_*=\frac{M}{(M,r')},\qquad
 r\equiv2r'\pmod3\ \text{if } b=3 .
\]
Indeed, modulo a prime \(\ell\mid M\) different from \(r'\), \(s\equiv2/r\) makes \(t\equiv -2(r-r')/r\). At \(r'\), \(t\equiv-2\), and remains a unit at the lifted modulus \(r'^2\) if present. At 3 the test follows from the true unit \(t\), as above. The prime \(p'\ne p\) is coprime to the whole original \(m\). The original denominator is **still \(\phi(m)\)**. To compare, replace it by \(\phi(M)\phi(6r')\); their ratio (original over replacement) is exactly \(1\) if \(r'\nmid M\) and \(r'/(r'-1)\) otherwise. The error summed with the original weights is \(O(X^2L^{O(1)}/R_0)\).

Expand \((r-r',M_*)=1\) in \(k\mid r-r'\); the tail \(k>T_0\) costs \(L^{O(1)}(X^2/T_0+X^2/R_0)\) by \(O(R_0/k+1)\) integers in this class. For small \(k\), \(k\mid M_*\) iff \(k\mid M\). Apply prime SW on \(r\equiv r'\pmod k\), simultaneously with \(r\equiv2r'\pmod3\) when \(b=3\). This is one unit class modulo \(bk\) and contributes the factor \(1/(\phi(b)\phi(k))\) against the unrestricted short prime axis. The SW is applicable with the original integral weight: for fixed \(q'=\nu\) (hence fixed \(s\)), the left window trims \(r\) to a single interval and each of the at most eight logarithmic terms has bounded variation, with sup and total variation \(O(V)\) for the weighted integrand. Integrating in \(\nu\) costs \(O(X/p')\); then sum over \(p',r',M\). These bounds give arbitrary log savings. Since \(\phi(K)=\phi(b)\phi(M)\), the resulting old coefficient is exactly (1). In particular the half-factor at 3 occurs **once**, on matching the original right principal term, not as a loss in the short SW hypothesis. The \(r'\)-lift and nonunit restrictions were not silently removed.

Choose \(B\) before choosing the SW/BV saving powers; all tails, edge restorations, and transfers are now \(O_A(X^2L^{-A})\). This compares to **the original B43 main on the very same \(p',q',s\), with the original \(m\)-weight**, not to a new model on different samples.

## 4. Ledger boundary

Use the right and left halves of B48 to pay its old subsets, or use the present left estimate for the whole \(M\le R\); if retaining B48 unchanged, add only the strip \(\sqrt X\exp(-\sqrt L)<M\le R\). A term is never charged twice. The threshold at \(.502\) leaves exactly the original compatible \(M>X^{.502}\) terms, or \(M>X^\theta\) with the stated fixed \(\theta\). The cited corollary requires a positive exponent margin below \(53/105\); it does not pay the endpoint, all \(e\le D\), or the moving right class. For example, with B49's other label exponents unchanged, a single prime \(e\) at exponent \(.1110\) has left exponent \(.5050\) and right exponent \(.5209\) in the limit of narrow fixed boxes. It is a compatible geometry with nonzero \(\kappa_f\), outside this cited corollary and the old half-level estimates, not a claim that primes fail to distribute in those classes. No bound for the remaining signed dispersion or change to B43 (8) is inferred.
