# R13 — Turán's fixed even difference, stripped to high-order central zeros

**Status.** A paper reduction. The unqualified version uses classical prime distribution, the Montgomery density theorem and the explicit formula, not G₀. Two optional refinements are separately labeled. No Lean run was made. This narrows the correction term for difference 2, not its final sign.

## 1. Sources, conventions, and the exact target

Primary source: P. Turán, [*On the twin-prime problem, II*, Acta Arith. 13 (1967), 61–89](https://doi.org/10.4064/aa-13-1-61-89), [scan](https://matwbn.icm.edu.pl/ksiazki/aa/aa13/aa1315.pdf#page=3). Local library card **bn-read-3241438--extra-open-distribution**; read the images of printed pp. 61–67, 84–89 in **pdf/05-zeros-l-functions/1967-turan-on-the-twin-prime-problem-ii-ZB3241438.pdf**, SHA256 d91971260d6fd809576b45b15dde5cf014cc5de98f68895265b4add3beedc1e5. These are scanned spreads (p. 65 on PDF 3; appendix on PDF 13–15); the OCR alone is unreliable for exponents.

* Page 61, (1.1)–(1.2), gives a **heuristic** for a fixed positive even D; \(B_1=S=2\prod_{p>2}(1-(p-1)^{-2})\). Page 63 n. 2 defines \(\rho=\beta+i\gamma\) for nontrivial zeros, and a star for primitive characters. Page 65, Theorem I (1.11), concerns \(\pi_D(N)=\#\{p_1-p_2=D,\ p_2\le N\}\) with uniform error for even \(2\le D\le N/\log^{10}N\). It counts the **smaller** prime up to N; it does not impose \(p_1\le N\). No averaging over differences is required. Theorem II on p. 66 is different.
* Write \(L=\log N,\ Y=N+D,\ j=\lfloor\epsilon(N)L\rfloor\) where \(\epsilon\downarrow0,\ \epsilon\sqrt L\to\infty\). The integration line \(a>1\) in (15.5) is free, **not** a selected real part of a zero. There is no additional roughness exponent \(\alpha\) or zero-free hypothesis in Theorem I. The kernel from (15.5), (19.2), with \(\omega_2=L,\ \omega_3=.99L\), is
\[
 K(s)=\frac{N^s-N^{s/100}}{s(1+s/L)^{j+1}}.
\]
The value \(K(0)=.99L\) is removable. The appendix tail at p. 88 is \(\omega_2(N+D)^{3/(2j)}\); the displayed theorem cutoff is \(L\exp(3/(2\epsilon))\). We use a full absolutely convergent sum then bound its own tail, not a literal equality between those two cutoffs.
* The weighted display at the end of §19, p. 88, has the shape
\[
 \sum_{\substack{p_2\le N\\p_1=p_2+D}}\log p_1\log p_2
 =(1+O(\epsilon)) S N\prod_{\substack{p\mid D\\p>2}}\frac{p-1}{p-2}
 -\sum_{\substack{k\le Y\\(k,D)=1}}
  \frac{\mu(k)\log(Y/k)}{\varphi(k)}
  \sum_{\chi\bmod k}\overline{\chi(-D)}
         \sum_{\rho(\chi^*)} K(\rho),
 \tag{1}
\]
with the height restriction above or its absorbed tail. The inner sum uses all nontrivial zeros with multiplicity of the primitive inducer; induced characters are counted separately for each k. The minus sign matters. In particular the arithmetic multiplier is \(\bar\chi(-2)\), **not** \(\chi(2)\). For \(N=10,D=2\), the pairs are \((5,3),(7,5)\). For \(k=7\), \(n\equiv5=-2\bmod7\) is selected; if \(\chi(3)=e^{\pi i/3}\), then \(\chi(2)=e^{2\pi i/3}\), \(\bar\chi(-2)=e^{\pi i/3}\), and the six-character average picks precisely the desired class. This example checks conventions, not an asymptotic.
* Source audit: p. 65 has \(p\mid B\) in the singular product and \(\log(N/k)\) on the modulus, while p. 88's intermediate display appears to read \(\log((N+k)/D)\). We use \(p\mid D\) and \(\log((N+D)/k)\) from (15.1), (18.1), and the **final** display on p. 88; these are forced by the divisor identity. No termwise equivalence of the different printed logarithms is assumed. Keep (15.10) explicitly rather than inferring it from \(N>D\log^{10}D\) alone. The opening of the appendix describes the even positive case. All new estimates below take **D=2 only**.

For that fixed gap, take \(\epsilon=1/\log L\), and replace the cutoff by the full zero sum as justified below. Let \(\mathcal Z\) denote the correction in (1), *before* the minus sign. Then
\[
              L^2\pi_2(N)=S N-\mathcal Z+o(N).                   \tag{2}
\]
In fact the two-prime upper sieve gives \(\pi_2(N)\ll N/L^2\); on \(p_2>N/L^4\) replacing the log product by \(L^2\) costs \(O(N\log L/L)\), and the omitted smaller range costs \(O(N/L^2)\). Hence it suffices that \(\mathcal Z/N\le S-\eta\) along unbounded scales for a fixed \(\eta>0\). Finitely many twins would require \(\mathcal Z/N\to S\). Formula (2) does not estimate that sign.

## 2. A restricted-modulus certificate, including imprimitive terms

The following details also allow the deletion of arbitrary **sets of k** when justified. Let \(\mathcal K\) be any subset of odd \(k\le Y=N+2\), \(w_k=\mu(k)\log(Y/k)/\varphi(k)\). Put
\[
 \Phi(x)=\frac1{2\pi i}\int_{(a)}\frac{x^s}{s(1+s/L)^{j+1}}\,ds,\qquad
 b(n)=\Phi(N/n)-\Phi(N^{1/100}/n).
\]
By p. 67 (3.2)–(3.5), \(\Phi(x)=0\) for \(x\le1\), and otherwise is the integral of \(e^{-t}t^j/j!\) from 0 to \(L\log x\). Thus \(0\le b\le1\), supported on \(n\le N\), with total variation at most 2. Define
\[
 E_d=\sum_{n\equiv-2\bmod d}\Lambda(n)b(n)-K(1)/\varphi(d).
\]
Then uniformly over \(\mathcal K\),
\[
 \mathcal Z(\mathcal K)=
 -\sum_{k\in\mathcal K}\mu(k)\log(Y/k)\,E_k+o(N).                 \tag{3}
\]
For the full set, \(\sum_{k\mid n+2}\mu(k)\log(Y/k)=\Lambda(n+2)\) at odd n. Even powers of 2 in \(\Lambda(n)\) and higher prime powers on either side cost \(O(N^{1/2+o(1)})\) by the divisor bound. The omitted top interval \(n>N\exp(-2j/L)\) contributes \(O(Nj/L)=o(N)\) by the short interval two-prime upper sieve as on p. 86, and the bottom \(n\le N^{.01}\) costs \(o(N)\); between these the gamma tail is exponentially small in j by p. 67 Lemma I. Also \(K(1)=(1+o(1))N\) and \(\sum_{k\le Y,\ k\ {\rm odd}} w_k=S+o(1)\) by p. 87 (18.1). This gives (2) directly with the specified modulus logarithm.

Here is a verification of (3) rather than applying the theorem to a subset it does not state. For each primitive \(\psi\bmod f\) with odd \(f\le Y\), shift the integral of \(-L'/L(s,\psi)K(s)\) to \(\Re s=-.99\). The pole at one contributes \(K(1)\) only for \(f=1\); the nontrivial zeros contribute with negative sign; a nonprincipal even primitive character has a zero at 0 contributing \(-K(0)\). No pole at \(-L\) is crossed. By the functional equation the logarithmic derivative on the new line is \(O(\log(2f(2+|t|)))\). The contour cost is \(O(N^{-.0099}L^C)\) per character by integration, as in (17.2); use ordinary zero-avoiding heights and the kernel decay on the horizontal sides. Weighted by \(|w_k|\varphi(k)\) the total is \(o(N)\). The unit-strip zero count is \(O(\log(2f(2+|t|)))\), so the zero sums converge absolutely. This uses classical Dirichlet L-function facts independently of the finite statements in Lean.

For odd squarefree f and a unit x, primitive orthogonality gives
\[
 \sum_{\psi\bmod f}^{*}\psi(x)=\sum_{\substack{d\mid f\\d\mid x-1}}
       \mu(f/d)\varphi(d).
\]
Hence the absolute sum **after summing primitive characters** is at most \((f,x-1)\); restricting to even characters costs the average of this and \((f,x+1)\). Thus the zero at 0 summed against \(\bar\psi(-2)\) costs \(O(L)\) per f by \(2\pm1\), and \(L^{O(1)}\) after summation over \(f\mid k\) with \(|w_k|\).

Passing from a primitive \(\psi\) to its lift modulo k removes prime powers \(p^v\) with \(p\mid k/f\). Summing over primitive characters first bounds the correction, as in (15.3) and §17, by
\[
 \sum_{k\in\mathcal K}|w_k|\sum_{f\mid k}
 \sum_{p\mid k/f}\log p\sum_{p^v\le N}(f,p^v+2)=N^{o(1)}
 \quad\text{as an upper bound}.
\]
Indeed \(|w_k|\ll L^2/k\). Put \(k=fph\), drop restrictions after taking absolute values, sum \(1/h\ll L\) in total, and use \(\sum_{f\le Y}(f,m)/f\ll L\tau(m)\) from the divisor expansion. Now \(m=p^v+2\le Y,\ \tau(m)=N^{o(1)}\) as an upper bound, and \(\sum_{p\le Y}\sum_{p^v\le N}\log p/p\ll L^2\). This accounts for the Euler-factor zeros on the boundary instead of silently treating every character as primitive. Orthogonality of all characters modulo k now proves (3). The same bounds hold termwise in k **after** summing over characters and over the exceptional prime powers.

## 3. Actual conductor, not just modulus: deleting low groups by BV

For each odd squarefree f put
\[
 A_f(\mathcal K)=\sum_{\substack{k\in\mathcal K\\f\mid k}}w_k,\quad
 U_f=\sum_{\psi\bmod f}^{*}\bar\psi(-2)\sum_{\rho(\psi)}K(\rho).
\]
Then \(\mathcal Z(\mathcal K)=\sum_f A_f U_f\), \(|A_f|\ll L^3/f\). In particular if the full cutoff were \(Y=21\), k divisible by \(f=3\) carrying a nonzero Möbius value are \(3,15,21\), with the last coefficient zero. Simply replacing the list by \(k=f\) would change the coefficient.

Let \(V_d=\sum_{\chi\bmod d}\bar\chi(-2)\sum_{\rho(\chi^*)}K(\rho)\). Then \(V_d=\sum_{f\mid d}U_f\). By (3) and its termwise proof,
\[
 V_d=-\varphi(d)E_d+\mathcal R_d,\qquad
 \sum_{\substack{d\le Y\\d\ {\rm odd,\ squarefree}}}
       |\mathcal R_d|/d=o(N L^{-C})
\]
for each fixed C. Indeed the contour cost is \(O(N^{.9901}L^{O(1)})\) in this sum, the other two costs \(N^{o(1)}\). Möbius inversion and triangle inequality now give
\[
 \sum_{f\le F_0}|A_f U_f|
 \ll L^4\sum_{\substack{d\le F_0\\d\ {\rm odd}}}|E_d|+o(N),
 \qquad F_0=\sqrt N/L^{B}.
\]
Here the outer sum is over odd squarefree f. The usual [maximal-endpoint Bombieri–Vinogradov theorem](../../round01/repository/two-shell.md), odd reduced class \(-2\), gives \(o(N)\) for B sufficiently large, since b has bounded variation and \(\int_0^\infty b(x)\,dx=K(1)\) by its Mellin transform. This deletes **entire primitive groups**, not the absolute sum over all zeros separately. It holds for arbitrary \(\mathcal K\). Under G₀ one can instead use the unit-strip count and \(K(\rho)\) on \(\Re\rho=1/2\) to remove \(f\le\sqrt N/L^{10}\) absolutely: per-character cost \(O(\sqrt N L^3)\) suffices.

## 4. A direct Ostmann density transfer to the remaining zero family

Classical primary input: [Inoue, JTNB 33 (2021), Lemma 1, printed p. 282](https://www.numdam.org/item/JTNB_2021__33_2_273_0.pdf#page=11), recording Montgomery's theorem for all primitive characters. The same bound is the [pinned source declaration **OAI.Ostmann.publishedComplexZeroDensity**, ComplexDensityProof.lean:28–75](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Ostmann/ZeroDensity/ComplexDensityProof.lean#L28-L75). I read the latter body at that pin: lines 29–30 use density_near_critical_family and density_all_zero_count; [PublishedComplexZeroDensity.lean:57–63](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Ostmann/ZeroDensity/PublishedComplexZeroDensity.lean#L57-L63) is the predicate and [Complete.lean:16–22](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Ostmann/Complete.lean#L16-L22) uses the proved instance in both final theorems. See [R12 lead §1](../../round12/lead/ostmann-transfer.md) for the enumeration and proof paths. For integer \(R\ge1,\ T\ge2,\ 1/2\le\sigma\le1\), any finite family of primitive **nonprincipal** characters of conductor \(\le R\) has at most
\[
 O\big((R^2T)^{3(1-\sigma)/(2-\sigma)}\log^{13}(RT)\big)
\]
zeros with \(\beta\ge\sigma,\ |\gamma|\le T\), counted with multiplicities. The bound does not remove the possible exceptional primitive character. Conductor one is already gone.

First cut at \(T=L^{5/2}\). On \(|\gamma|\ge T\), \(|K(\rho)|\le 2N|\gamma|^{-1}(L/|\gamma|)^{j+1}\). Dyadic summation by the unit-strip bound and \(\sum_{f\le Y}|A_f|\varphi(f)\ll N L^3\) costs \(O(N^2 L^{C}(L/T)^{j+1})=o(N)\). For smaller heights \(|K(\rho)|\le L N^\beta\), **also for a zero near zero**, by writing \((N^\rho-N^{\rho/100})/\rho=\int_{L/100}^L e^{t\rho}dt\).

On \(f\asymp R=N^v,\ .5-o(1)\le v\le1+o(1)\), bin \(\beta\) in intervals of width \(1/L\). For \(\beta\ge.74\), write \(d=1-\beta\le.26\). The exponent in units N for absolute contribution is at most
\[
 -d+v\left(\frac{6d}{1+d}-1\right)+o(1)\le -.0219+o(1).
\]
For \(\beta\le.37\) apply the functional equation to the conjugation-closed family and count at real part \(1-\beta\). The corresponding exponent is
\[
 \beta-1+v\left(\frac{6\beta}{1+\beta}-1\right)+o(1)
 \le -.0095+o(1).
\]
Both expressions increase in d or \(\beta\), respectively, on the stated ranges; the upper endpoint then takes \(v=1+o(1)\). The \(1/L\) grid and height cost only log powers. Thus one may discard all but
\[
  F_0<f\le Y,\qquad .37<\beta<.74,\qquad |\gamma|\le L^{7/4}.      \tag{4}
\]
The last height improvement follows by repeating the dyadic tail estimate with \(N^{.74}\) in place of N and \((L/L^{7/4})^{j+1}\le N^{-.75}\). No possible exceptional zero at \(\beta\) near 1 survives this estimate; none was assumed absent.

One may in addition retain only characters with
\[
             {\rm ord}(\psi)>\frac{L}{5\log L}.                    \tag{5}
\]
For \(m=\lfloor L/(5\log L)\rfloor\), a squarefree f supports at most \(m\,m^{\omega(f)}\) characters of order \(\le m\): sum over candidate orders, using cyclicity on each prime field. The reciprocal mass over f is bounded by \(m\prod_{p\le Y}(1+m/p)\le N^{.2+o(1)}\) by Mertens. In (4), even with no phase cancellation each zero costs \(N^{.74}L\) and there are only \(L^{O(1)}\) per character. Thus these small orders, including all real characters, cost \(o(N)\).

**Optional G₀ refinement.** With the precise [R11 pinned primitive GRH input](../../round11/correlation/grh-window.md) independently accepted, take \(\beta=1/2\) and
\[
 |\gamma|\le L\exp\big((L/2+10\log L)/j\big)=(1+o(1))L^{3/2}.
\]
The omitted absolute mass is \(O(N L^{-6})\) using the dyadic tail with total conductor weight \(O(NL^3)\) and a unit-strip cost \(O(L)\) at the first dyad. In (5) the cutoff can then be increased to \(.4L/\log L\). Even on the critical line, counting zeros and summing absolute values by these caps alone gives only \(N^{3/2}L^{O(1)}\), not the required signed upper bound \((S-\eta)N\). Averaging \(\bar\psi(-D)\) over D has no analogue at the one fixed \(-2\).

## 5. Optional upper-modulus strip using Hughes, separately from G₀

Assume the uniform [Hughes v1, Theorem 3, p. 2](https://arxiv.org/pdf/2612.15815v1#page=2) as in [R11 paper-only §§2–4](../../round11/lead/paper-only-hughes-strips.md), along with classical Möbius BV. This is not an OAI Lean result. Let \(P=\exp(L^{1/64})\). Then
\[
          \mathcal Z(\{k>Y/P\})=o(N)                               \tag{6}
\]
where odd k stop at Y as before. In particular the remaining \(A_f\) may be computed with \(k\le Y/P\), so \(f\le Y/P\). This does **not** say that the unrestricted coefficients on all \(f>Y/P\) separately give a small sum: smaller f also occur in the deleted k.

To prove (6) use (3). The scalar \(\sum_{Y/P<k\le Y}w_k=o(1)\) by PNT for the Möbius function with arbitrary log savings. For example the Dirichlet series \(\prod_{p>2}(1-p^{-s}/(p-1))=\zeta(1+s)^{-1}C(s)\) has C coefficients absolutely summable with a small positive power moment by cancellation of the first-degree Euler terms to \(O(p^{-2})\). Convolve and use partial summation, cutting the C-variable at \(N^{.1}\). This leaves the arithmetic expression
\[
 \sum_n b(n)\Lambda(n)
  \sum_{\substack{B\mid n+2\\B<P(n+2)/Y}}
       \mu((n+2)/B)\,[\log B+\log(Y/(n+2))]                      \tag{7}
\]
up to sign, prime powers and the parity at 2. Higher powers and \(n=2\) cost \(N^{1/2+o(1)}\). Terms \(n\le N/L^4\) are negligible even absolutely by \(\Lambda(n)\le L\), the divisor first moment and the bound \(\log P\) on the bracket.

On dyads \(n\asymp X,\ N/L^4\ll X\le N\), any subinterval and any fixed \(U\le P\), R11's argument gives, for \(i=0,1\),
\[
 \sum_{p\ {\rm in\ interval}}\log p
       \sum_{\substack{B\mid p+2\\B\le U}}\mu((p+2)/B)(\log B)^i
     \ll X L^{-.09} .                                            \tag{8}
\]
For detail, use the same \(f_s\) with prime cutoff P, \(\Re s=1/\log P\), the same odd restriction, Perron height \(P^4\), and coefficient circle \(|z|=1/2\) through degree \(\lfloor(\log L)/2\rfloor\). The representation costs \((\log P)^2\) at most for either i, uniformly in U; for i=1 use \(\log B=\log U-\int_B^U du/u\). Hughes with \((\mathfrak a,\nu)=(1,2),\ \eta=1/32\) and the R11 prime and model tail estimates give exponents \(-1/2+1/32+(\log2)/2+2/64<-.0909\) and \(-(\log2)/2+5/64+o(1)<-.26\). For the model term, the R11 §4 Bonferroni expansion gives moduli \(\le w^{\log L+1}\) where \(w=L^{B_0+1}\) for a sufficiently large fixed \(B_0\); with \(p+2=Bd\) the model has argument \(Bd-2\). Möbius BV applies to d over the common interval for each B at scale \(X/B\), with \(B\le P\), as \(\log(X/B)\asymp L\). The sum of \((1+\log B)/B\) is \(O((\log P)^2)\), so arbitrary log savings suffice. This checks uniformity when the ambient cutoff P uses N rather than X. Multiplying by b and by the second outer logarithm of (7) costs at most \(O(1+\log L)\) by partial summation on each dyad.

Finally freeze the variable threshold for B at the left endpoint on each of \(O(L^{1/16})\) subintervals per dyad of length \(\ll X L^{-1/16}\). By (8) these frozen costs sum to \(o(N)\). The transition error is **not** paid by a uniform assertion over arbitrary selectors. For a given B the omitted n satisfy
\[
 |n+2-YB/P|\ll(YB/P)L^{-1/16},\qquad n\equiv-2\bmod B.
\]
Only odd B arise for odd primes, and the covering length divided by B has logarithm comparable to L. Brun–Titchmarsh gives a log-weighted prime count \(O((YB/P)L^{-1/16}/\varphi(B))\). By \(\sum_{B\le P}B/\varphi(B)\ll P\) (expand the Euler factors), summing even with the bracket gives \(O(NL^{-1/16}\log P)=o(N)\). Strict endpoints or equality are included in the same error. This proves (6).

**Remaining test.** In (2) insert \(\sum_f A_f U_f\) restricted by (4)–(5), with the full k-list or, only under the extra input, the truncated list from (6). A cancellation estimate below \(S N\) by a fixed margin is still missing. These reductions are not several separate numerical discounts to subtract from the same main term.
