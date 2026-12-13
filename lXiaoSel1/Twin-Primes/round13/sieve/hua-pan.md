# R13 | Two fixed-target manuscripts, a signed correction, and a new smooth composite test at +2

**Scope.** Local research only. The project library's START-HERE and its archival restrictions apply. No book, scan or OCR layer is included here or sent elsewhere. I checked the two records in bibliography.jsonl, their reading cards, the historical-leads report and relevant printed equations directly against the two local PDF page images (not OCR). The equations below use our own notation. Bibliographic pointers are for identification only. No broad historical priority claim, independent validation of either complete paper, or proof of either conjecture is made.

## 1. Hua: the denominator in the fractional part matters

**Source.** GL-T0022, Loo-keng Hua, *A Direct Attempt to Goldbach Problem*, Acta Mathematica Sinica, New Series 5(1) (1989), 1–8, [DOI](https://doi.org/10.1007/BF02107617); local source SHA-256 738f14e96521e6acb256e2f88854f9aadabdc789e25842e373649bcf075a7aa0. Card GL-T0022--temple-night-queue.json. Checked pp. 1–3 (1.1)–(1.14), (2.1)–(2.3) and p. 7 §6 theorem.

For a large even N, let \(H_0=\prod_{p\le\sqrt N}p\). Expand the two indicators for coprimality with \(H_0\) at \(j,N-j\) as Möbius sums. The indicator also accepts 1; the endpoint contribution is bounded, and omitting primes up to \(\sqrt N\) costs \(O(\sqrt N)\). Extract \(d\mid(H_0,N)\) as the common divisor of the two labels. Now \(a,b\mid H_0/d,\ a,b\le N/d,\ (a,b)=1\), and the weight is \(\mu(a)\mu(b)\). For \(M=N/d\), counting nonnegative solutions \(a l+b t=M\) gives
\[
 \frac M{ab}+
 \left(\tfrac12-\{b^{-1}M/a\}\right)+
 \left(\tfrac12-\{a^{-1}M/b\}\right),                              \tag{H}
\]
where the inverse in each numerator is modulo the denominator, and a fractional part with denominator one is zero. This follows by choosing the least possible t modulo a and then counting its translates. Inclusion of the two zero endpoints cancels in the full divisor expansion because \(\sum_{b\mid(H_0,N)}\mu(b)=0\). The first term yields \(\Phi_1\); the paper states
\(\Phi_1=N\mathfrak S(N)/\log^2 N+O(N\log\log N/\log^{5/2}N)\), not a bound on the other two terms. Here \(\mathfrak S(N)=2\prod_{p>2}(1-(p-1)^{-2})\prod_{p\mid N,\ p>2}(p-1)/(p-2)\).

**Print check.** On the inspected p. 2, (1.14) shows N in the fractional numerator, whereas (1.8) and (1.10) require \(N/d\) in this notation. I use the directly counted (H), not that literal substitution. For \(N=14,d=2,a=3,b=1\), \(M=7\) gives exactly three solutions; using 14 in the fractional parts alone gives \(8/3\). Even summing the formal substitution over both normalized labels gives \(11/3\) instead of the exact sifted count 3. This checks the finite identity, not the effect of a typo on any asymptotic remainder.

## 2. Pan: what the asymmetric coprimality does

**Source.** GL-A0036, Chengdong Pan, *A New Attempt on Goldbach Conjecture*, Chinese Annals of Mathematics 3(4) (1982), 555–560, [journal scan identifier 03B414](https://camath.fudan.edu.cn/cambcn/ch/reader/create_pdf.aspx?falg=1&file_no=03B414&quarter_id=4&year_id=1982); local SHA-256 a631fb8e937e31e0a1734711bd5ccc493f37295c3959dfb2709dfd205f5eb0e2. Card reading-GL-A0036--baseline.json. Checked pp. 555–556 (4)–(7), pp. 558–559 (14)–(17) and proof of Theorem II, p. 560 abstract.

For large even N put \(L=\log N\). The paper takes \(Q=\sqrt N L^{-20}\) and \(a(d)=\mu(d)\log d\). Write \(a_s(j)=\sum_{d\mid j,\ d\le Q}a(d)\), \(a_l\) for the complementary sum, and \(a_s^*,a_l^*\) for the same sums with \((d,N)=1\). Theorems I–II state the decomposition of \(\sum_{1\le j<N}\Lambda(j)\Lambda(N-j)\) into \(\mathfrak S(N)N+R_1+R_2+R_3+O(N/L)\), with \(R_1,R_2=O(N/L)\) and
\[
  (R_1,R_2,R_3)
    =\sum_{1\le j<N}
     (a_s(j)a_l^*(N-j),\ a_l(j)a_s^*(N-j),\ a_l(j)a_l^*(N-j)).
                                                                    \tag{P}
\]
The p. 560 abstract has apparent differing cutoff symbols on the first two displayed rows; use the English p. 556 definitions and p. 558 split. The weighted sum is not an unweighted count without the conversion on p. 555. In particular, **R3 is not estimated by Theorem II**.

Write \(t=h\ell\) where h contains all prime powers of t supported at primes dividing N. The exact identities are
\[
 a_s(t)+a_l(t)=-\Lambda(t),\quad a_s^*(t)+a_l^*(t)=-\Lambda(\ell).
\]
The replacement in the final display on p. 558 thus needs both a sign check and a separate treatment of the removed common factors. I do not transfer the printed line term by term. For \(N=32,t=6\) this restricted complete sum is \(-\log3\), not \(\Lambda(6)=0\). At \(N=32,j=15,t=17\), using **toy** cutoff 4, the marked \(d=5>4\) in \(R_3\) contributes \(+\log5\log17\), but adding the \(d=15\) term gives \(-\log3\log17\). The marked-fiber substitution \(j=Bd,\ N-j=Q'e\) imposes \(Bd+Q'e=N,\ (e,N)=1,\ d,e>Q\), including the moving cutoff \(B<N/d\) and the congruence \(Bd\equiv N\bmod e\). For the indicated \(d=5,e=17\), \(B=3,Q'=1\) satisfies every condition. These small tests are not applications of an asymptotic cutoff.

### 2a. Independent repair for a different moving cutoff

Take instead \(D=\sqrt N\exp(-L^{1/10})\) in every short/long definition in (P). For this choice the claimed two mixed remainders are \(O_A(NL^{-A})\) for any fixed A using ordinary BV. This does **not** prove that error for the original printed Q. Here are details.

First, the short-short product sums to \(N\mathfrak S(N)+O_A(NL^{-A})\). Indeed, the second divisor e is coprime to N, so CRT requires \((d,e)=1\) and gives \(N/(de)+O(1)\) solutions, total rounding \(O(D^2L^2)\). The bivariate generating function with coefficients \(\mu(d)\mu(e)/(de)\), \((d,e)=(e,N)=1\), factors off \(1/[\zeta(1+s)\zeta(1+t)]\). Writing \(u=p^{-1-s},v=p^{-1-t}\), the local factors left over are \(1-uv/[(1-u)(1-v)]\) for \(p\nmid N\), and \((1-v)^{-1}\) otherwise. Their product at zero is \(\mathfrak S(N)\). The scalar series for \(\mu(q)/\varphi(q)\), \((q,N)=1\), after factoring off \(1/\zeta(1+s)\), has the same value at zero. For both kernels, the absolute coefficient sum is \(O(L^C)\), and after weighting by \((ij)^{1/8}\) or \(i^{1/8}\) is \(N^{o(1)}\): use convergence away from primes dividing N and \(\prod_{p\mid N}(1-p^{-7/8})^{-1}=N^{o(1)}\), by splitting off finitely many primes then making each remaining factor \(\le p^\epsilon\).

Thus coefficient indices above \(N^{.1}\) cost a power saving. Below, the classical PNT with arbitrary log savings gives \(\sum_{k\le U}\mu(k)/k=O_A(L^{-A})\) and \(\sum_{k\le U}\mu(k)\log k/k=-1+O_A(L^{-A})\) for \(N^{.3}\le U\le N\), by partial summation (the limit uses \(1/\zeta\) at 1). This proves the short-short evaluation. In particular, uniformly for \(a\le\exp(L^{.05})\),
\[
 \sum_{\substack{q\le D/a\\(q,N)=1}}
     \frac{\mu(q)\log(aq)}{\varphi(q)}
   =-\mathfrak S(N)+O_A(L^{-A}).                                \tag{P1}
\]

For \(R_2\), completing the first coordinate gives \(-\sum_j\Lambda(j)a_s^*(N-j)\); ordinary BV in the reduced residue \(N\bmod e\) and (P1) with \(a=1\) give \(N\mathfrak S(N)+O_A(NL^{-A})\). Subtract the short-short product. For \(R_1\), complete the second coordinate instead, obtaining
\[
 -\sum_{h:\,p\mid h\Rightarrow p\mid N}
    \ \sum_{\substack{\ell<N/h\\(\ell,N)=1}}\Lambda(\ell)a_s(N-h\ell).
\]
Large \(h>H_*=e^{L^{.05}}\) are negligible. Use a variable Rankin exponent. Put \(\xi=1/\log L\). Then
\[
 \sum_{h>H_*,\ p\mid h\Rightarrow p\mid N}\frac1h
 \le H_*^{-\xi}\prod_{p\mid N}(1-p^{-1+\xi})^{-1}\ll_A L^{-A}.
\]
For \(p\le L^2\), \(p^\xi\le e^2\), giving at worst a fixed power of L by Mertens; for \(p>L^2\), use \(\omega(N)\le L/\log 2\) and monotonicity of \(p^{-1+\xi}\). Each j corresponds to a unique pair \(h,\ell\), so Cauchy with \(|a_s(j)|\le L\tau(j)\), \(\sum_{j\le N}\tau(j)^2\ll NL^3\), absorbs the extra weights.

For \(h\le H_*\), a nonzero divisor coefficient \(d\mid N-h\ell\) splits uniquely as \(d=aq\), \(a\mid\operatorname{rad}(h), (q,N)=1\), since \((\ell,N)=1\) and d is squarefree. For each such a, the remaining condition is \(\ell\equiv N\bar h\bmod q\). Drop \((\ell,N)=1\) only after this split, with cost \(O(L^2)\) per modulus for powers of primes dividing N; even summing trivially over \(h,a,q\) costs \(N^{1/2+o(1)}\). Now BV is uniform in the reduced residue, and \(D\ll_A\sqrt{N/h}L^{-A}\). Sum the errors using \(\sum_{h\le H_*}\tau(h)/h\ll L^2\). The main term by (P1) is
\[
 N\mathfrak S(N)\sum_{h\le H_*,\ p\mid h\Rightarrow p\mid N}
           h^{-1}\sum_{a\mid\operatorname{rad}(h)}\mu(a)
       =N\mathfrak S(N).
\]
This cancels the short-short product as required. Finally using both complete convolutions costs \(O(L^4)\) versus the unrestricted Mangoldt correlation: discrepancy requires \((j,N)>1\) and \(\Lambda(j)\ne0\), hence j is a power of a prime dividing N. This proves the signed decomposition with the changed cutoff, without estimating \(R_3\).

## 3. Hua's two fractional parts at +2, and their true main term

Now let \(X\to\infty\) through integers, \(L=\log X,\ I=(X,2X],\ n=m+2,\ U=2X+2,\ z=\sqrt U,\ S=\mathfrak S(2)\). For V smooth, compactly supported in (1,2), nonnegative with integral 1, put \(B_V=\sum_{m\in I} V(m/X)1_{\mathbb P}(m)1_{\mathbb P}(n)\). Put \({\cal D}=\{a\le U:a\ {\rm odd},\ P^+(a)\le z\}\). Only squarefree labels matter. For coprime \(a,b\in{\cal D}\), let \(r\bmod 2ab\) be odd with \(r=0\bmod a,\ r=-2\bmod b\). Define
\[
 E_{a,b}=\sum_{m\equiv r\bmod 2ab} V(m/X)-\frac{X}{2ab}.
\]
For the analogous sharp interval the endpoint difference is
\(\{(X-r)/(2ab)\}-\{(2X-r)/(2ab)\}\), and for V the corresponding integration by parts is exact. Sieve both integers against all primes up to z. Neither integer equals 1; any composite has a prime factor at most z. Oddness and the shift 2 force \((a,b)=1\). Consequently
\[
 B_V=\frac{SX}{L^2}+
    \sum_{\substack{a,b\in{\cal D}\\(a,b)=1}}\mu(a)\mu(b) E_{a,b}
    +o(X/L^2).                                                    \tag{H2}
\]
Here the **truncated** main-term evaluation is essential. Allowing all labels of any size supported on primes up to z leaves the total unchanged but changes the formal principal term to
\((X/2)\prod_{2<p\le z}(1-2/p)\sim4e^{-2\gamma}SX/L^2\), not the coefficient in (H2).

For the truncation proof, put \(M(Y)=\sum_{j\le Y}\mu(j)/j\), and \(M_z(Y)\) the same sum restricted to \(P^+(j)\le z\). For \(Y=U/i,\ i\le L^{64}\), no j up to Y has two prime factors above z. Thus
\[
 M_z(Y)=M(Y)+\sum_{z<p\le Y}\frac{M(Y/p)}p,\qquad
                   L M_z(Y)=1+o(1)                               \tag{H3}
\]
uniformly there. For the second claim replace the prime sum by the corresponding integral: after expanding \(M(Y/p)\), every reciprocal prime sum from z to \(Y/j\) has \(O_A(L^{-A})\) error by PNT, and summing \(1/j\) costs \(O(L)\). The result, times L, is
\(\int_1^{Y/z} M(v)L\,dv/[v(\log Y-\log v)]\).
The ratio is bounded and tends to 1 on compact v-intervals. The integral \(\int_1^\infty M(v)dv/v=1\) converges absolutely by PNT and the limit of \(\sum\mu(j)\log(Y/j)/j\). This proves (H3).

In the two-variable product \(\prod_{2<p\le z}(1-p^{-1-s}-p^{-1-t})\), factor off the finite products \(\prod_{p\le z}(1-p^{-1-s})(1-p^{-1-t})\). The remaining factor has coefficients \(c_{ij}(z)\) with bounded absolute \((ij)^{1/8}\)-moment, by the bivariate local calculation of §2a away from 2; at 2 both inverse factors occur. Its value at zero tends to \(2S\). The truncated main coefficient is
\(\sum_{i,j}c_{ij}(z) M_z(U/i)M_z(U/j)\).
Indices above \(L^{64}\) on either side cost \(O(L^{-8}L^2)\) by the moment bound, even using trivial harmonic sums. Apply (H3) on the rest to obtain \((2S+o(1))/L^2\). The same scalar argument works for sharp I. This proof is for fixed +2, not an unverified application of Hua's Goldbach theorem.

## 4. Pan to Lichtman to 007: what transfers

On the same odd pair and \(D=\sqrt X\exp(-L^{1/10})\), set
\[
 T_0(j)=-\sum_{d\mid j,\ d>D}\mu(d)\log d,\qquad
 T_1(j)=\sum_{d\mid j,\ d>D}\mu(d)\log(j/d).
\]
With \(\Sigma\) denoting the sum over odd m weighted by \(V(m/X)\), one has
\[
 L^2\sum_{\substack{a,b\in{\cal D}\\(a,b)=1}}\mu(a)\mu(b) E_{a,b}
   =\Sigma T_0(m)T_0(n)+o(X)
   =\Sigma T_1(m)T_1(n)+o(X).                                    \tag{4}
\]
Indeed, \(\Lambda-T_0\) and \(\Lambda-T_1\) are the corresponding short-divisor sums. Their difference is \(\pm\log j\sum_{d\mid j,d\le D}\mu(d)\) and its correlations with \(\Lambda\) or either short sum are \(o(X)\) by BV and CRT: one of the harmonic Möbius factors is now \(M(D/i)\) rather than the logarithmic sum, with arbitrary log savings for \(i\le\sqrt D\); the remaining coefficient tail is power-saving. The two mixed and double-short terms for each choice have main term \(SX\) as in [R10 §§2–3](../../round10/lead/007-fixed-fibers.md). The conversion from Mangoldt weights to \(L^2B_V\) costs \(o(X)\) by the two-form prime upper sieve and the elementary count of powers. Combine with (H2). This is an **aggregate** equivalence; recentering does not preserve individual fibers, as \(15,17\) at cutoff 4 demonstrates.

In \(m=Bd,n=Q'e\) the equation is now \(Q'e-Bd=2\), not Pan's sum. The elementary row parametrization underlying [the Lichtman comparison](../../round09/lead/lichtman-integer-window.md) applies to coprime odd B and \(Q'\). For example \(B=3,Q'=5,\ d=10j+1,\ e=6j+1\) gives \(m=30j+3,n=30j+5\); at \(j=1\) this is 33 and 35. Fixed B and \(Q'\) yield affine forms of nonzero determinant. The [R10 pin and proof path](../../round10/lead/007-fixed-fibers.md) for OpenAI/math, SHA 0a7d702ba75db81ba09de7600adeefcd637588c1, TwoPointCorrelations/FinalMain.lean:10–16, OAI.OrdinaryTwoPointCorrelations.liouville_log_saving, is an input **only** for the following fixed-row statement. It gives an absolute \(c>0\), then for each fixed pair of natural affine forms with positive slopes and nonzero determinant a constant depending on the forms, bounding the Liouville pair sum through T by \(CT/\log^c T\) for \(T\ge3\). To pass to Möbius, insert \(\mu=\lambda\mu^2\) and delete square divisors above a fixed cutoff in the squarefree expansion by the ordinary progression tail; use the input on the finitely many residual progressions and then let the square cutoff grow as in R10. For a fixed pair of slopes, the \(T_1\) weights \(\log B\log Q'\) are constants, so this gives \(o(X)\). It gives no uniformity over all moving slopes, does not pay the \(\log d\log e\) cost on a raw \(T_0\) row, and does not by itself handle the friability cut on a Hua label.

## 5. An extra composite-only test from the two kernels

Fix real smooth \(\chi=1\) through .48, 0 from .49 on, \(0\le\chi\le1\). On \(j\asymp X\) put
\[
 M_\chi(j)=\sum_{d\mid j}\mu(d)\chi(\log_X d),\qquad
 K_\chi(j)=-\sum_{d\mid j}\mu(d)(\log_Xd)\chi(\log_Xd).
\]
Thus on primes in the ranges here the pair is exactly \((1,0)\). Write \(H=SX/L^2,\ b=B_V/H\), and \([A,B]=H^{-1}\Sigma_{m,n\ {\rm both\ composite}} A(m)B(n)\). Then
\[
 \begin{pmatrix}[M_\chi,M_\chi]&[M_\chi,K_\chi]\\
 [K_\chi,M_\chi]&[K_\chi,K_\chi]\end{pmatrix}
       =\begin{pmatrix} b&-1\\-1&1 \end{pmatrix}+o(1).            \tag{5}
\]
The matrix is a **shifted** bilinear form, not a positive semidefinite Gram matrix. Its determinant cannot be assumed nonnegative.

To prove it, short-short CRT gives normalized means \(0,0,0,1\) respectively on the whole odd interval by [the smooth convolution calculation](../../round12/sieve/smooth-composite-mass.md), since one derivative-free Möbius factor has arbitrary log savings and the log-divisor factor has harmonic main value \(1/L\). BV against a neighbor prime gives respectively 0 and 1 for \(M_\chi,K_\chi\), in either orientation. Here one can use prime-counting BV directly: the slowly varying logarithmic density is integrated against V, not replaced under an absolute sum of signed coefficients. Inclusion-exclusion of the two prime events, using the exact values on primes, proves (5).

For every composite j with \(P^+(j)>3X^{.52}\), \(M_\chi(j)=0\) exactly: its cofactor lies below \(X^{.48}\), so the contributing divisor sum is the complete Möbius sum of a nonunit. Thus the b entry can be sought entirely on **two smooth composites**, without any term on the original prime labels. The Fourier bound of [R12 §§3–4](../../round12/sieve/smooth-composite-mass.md) applies verbatim to both smooth profiles \(\chi(u),-u\chi(u)\), with no L multiplier. After normalization all entries have absolute \(O_\chi(1)\) mass, a \(P^-(mn)\le X^\epsilon\) tail \(O_\chi(\epsilon)\), a nonsquarefree tail \(o(1)\), and an \(\omega(m)+\omega(n)\ge J\) tail \(O_{\chi,w}(w^{-J})\) for every fixed \(w>1\). In particular the first entry is neither an estimate on primes disguised as an equality on each integer nor a signed sum requiring arbitrarily many factors at fixed accuracy.

The sign remains real: on squarefree balanced semiprimes with both exponents above .49 the pair is \((1,0)\); on squarefree balanced three-prime products with all exponents near \(1/3\), it is \((-2,\log_X j)\). Such single-side examples are not a count of simultaneous pairs. For a genuinely shifted example, at \(X=10000\) the odd squarefree pair \(19511=109\cdot179,\ 19513=13\cdot19\cdot79\) has \(M_\chi\) values \(1,-2\); no divisor touches the unspecified transition. A general consequence of (5) is
\[
 b=2c-c^2+[M_\chi+cK_\chi,M_\chi+cK_\chi]+o(1),\qquad c\in\mathbb R\ \text{fixed}.
\]
For \(0<c<2\) the newly exposed main term is positive, but the same linear combination is negative on balanced triples for large X and positive on balanced semiprimes. No universal pointwise lower sign follows. Finding a strictly positive lower bound for the b entry on unbounded scales would suffice and is **not accomplished**.

**Reproduction.** The companion [historical_check.py](historical_check.py) checks the normalized Hua count, Pan's signed toy coefficient and a finite gap-2 example. It does not test the limiting analytic estimates.
