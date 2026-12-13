## Verdict

The candidate is not valid as written. Section 3 applies Siegel–Walfisz at scale \(x\) although the prime interval has length \(U\), possibly as small as \(x^\eta\); its claimed \(O(U\log^{-A}x)\) therefore does not follow. Section 8 invokes an unproved Vaughan decomposition and does not justify its Type I/II estimates. Both are repaired below. No claim is made that the original erroneous algebra passes.

## Repaired source-premised estimate

Use only the cited physical source at commit `a988cba584d803ae2856a0de50efb582f4f3dd6a` (`argument.tex`, current-PP; `coefficient-appendix.tex` lines 238–249, 258–280, 321–331, 385–487, 632–640), Tao, 254A Notes 2, Exercise 64, and Kedlaya, Theorems 18.2 and 19.1.

### 1. Complete below-half support

Let
\[
e_{\rm up}=\frac{19}{48},\qquad e_{\rm low}=\frac{38}{125},
\qquad e_{\rm mark}=\frac{1527}{3584}.
\]
Suppose the complete support after attachments, meshes and rescaling satisfies
\[
D_F\le C_FN^{e_F+\kappa_F}.
\]
Choose \(\varepsilon_F>0\) such that
\[
2(e_F+\kappa_F+\varepsilon_F)<1-k_0. \tag{1}
\]
Since \(x\ge cN^{1-k_0}\), the constant \(C_F\) is absorbed into \(\varepsilon_F\) for large \(N\), and
\[
D_F\le x^{1/2-\delta_F},\qquad
\delta_F=\frac12-\frac{e_F+\kappa_F+\varepsilon_F}{1-k_0}>0.
\]
For finitely many physical families, take the minimum of the \(\delta_F\). With a common enlargement \(\kappa\), the strongest condition is
\[
k_0+2\kappa+2\varepsilon<\frac{265}{1792};
\]
the other margins are \(5/24\) and \(49/125\). This explicitly leaves strict slack for constant factors and polylogarithms.

### 2. Geometric charts and endpoint integration

On a fixed logarithmic box, extend a chart smoothly and compactly to \(\widetilde W\). Repeated integration gives
\[
\widetilde W(\mathbf t)=
\int \partial_{t_1}\cdots\partial_{t_k}\widetilde W(\mathbf u)
\prod_{i=1}^k\mathbf 1_{\{u_i\le t_i\}}\,d\mathbf u.
\]
After intersecting with the chart support, each factor is an indicator of an individual prime interval. The total absolute integration cost is
\[
\mathcal L_W=\sum_{\rm charts}
\|\partial_{t_1}\cdots\partial_{t_k}\widetilde W\|_{1}.
\]
All interval endpoints depend on the chart, \(N\), and the integration variable, but not on \(q\). Thus endpoint estimates may be integrated using \(\mathcal L_W\). The assumed polylogarithmic derivative bounds make \(\mathcal L_W\) polylogarithmic. Prime labels are retained, including repeated primes.

Let \(C_\rho\) denote the actual bound for \(|\rho(q)|\), or the sum of the bounds for its finite/polylogarithmic decomposition. Every estimate below is linear in \(C_\rho\); no convolution representation is used to infer this bound.

### 3. The case \(k\ge2\)

For one chart term, choose the first labelled prime interval \(I_1\subset[U,cU]\), and let the remaining interval product have scale \(V\), so that their convolution is supported in an interval of length \(O(V)\). Set \(x\asymp UV\), and define
\[
\alpha_m=\mathbf1_{m\ {\rm prime}}\mathbf1_{m\in I_1},
\qquad
\beta_n=\sum_{\substack{p_2,\ldots,p_k\\p_2\cdots p_k=n}}
\prod_{i=2}^k\mathbf1_{p_i\in I_i}.
\]
An integer has at most \((k-1)!\) ordered labelled factorizations into \(k-1\) primes, including repetitions. Hence
\[
\|\alpha\|_2^2\ll U,\qquad
\|\beta\|_2^2\ll V,\qquad
\sum_n|\beta_n|\ll V. \tag{2}
\]
The lower prime bounds and \(x\ll N\) give, for a fixed \(\eta>0\),
\[
x^\eta\ll U,V\ll x^{1-\eta}. \tag{3}
\]

For \(q>1\), \((q,N)=1\), Dirichlet orthogonality gives exactly
\[
\sum_{m,n}\alpha_m\beta_n
\left(\mathbf1_{mn\equiv N(q)}-\frac{\mathbf1_{(mn,q)=1}}{\phi(q)}\right)
=
\frac1{\phi(q)}
\sum_{\chi\ne\chi_0}\overline{\chi}(N)
A_\chi B_\chi, \tag{4}
\]
where the factors use the characters modulo \(q\). The principal term in (4) is precisely the coprime mean. For \(q=1\), both bracket terms equal \(1\), so the contribution is zero.

Group characters by conductor \(r\), writing \(q=rk'\). If \(\chi^*\) is primitive modulo \(r\), its induced character is
\[
\chi_q(n)=\chi^*(n)\mathbf1_{(n,k')=1}. \tag{5}
\]
This remains true when \((r,k')>1\): \(\chi^*\) already vanishes on primes dividing \(r\), while the indicator supplies the additional \(k'\)-filter. Thus both factors carry exactly
\[
(m,k')=1,\qquad(n,k')=1.
\]
Also, prime by prime,
\[
\phi(rk')\ge\phi(r)\phi(k'). \tag{6}
\]
The primitive conductor \(r=1\) gives only the excluded principal character.

#### Small conductors

Choose \(R_0=\log^{B_0}x\), with \(B_0\) fixed below. For \(r\le R_0\), apply Siegel–Walfisz at the true endpoints \(t\asymp U\). Since \(U\ge x^\eta\), moduli \(r\le\log^{B_0}x\) are \(O(\log^{B'}U)\). Partial summation and prime-power removal give, uniformly for primitive \(b\),
\[
\pi(v;r,b)-\pi(u;r,b)
=
\frac{\operatorname{Li}(v)-\operatorname{Li}(u)}{\phi(r)}
+O\!\left(Ue^{-c\sqrt{\log U}}+\sqrt U\log^2U\right). \tag{7}
\]
Summing (7) over primitive classes against a nonprincipal primitive character cancels the main term and costs at most \(\phi(r)\le r\). Deleting primes dividing \(k'\) deletes at most \(\omega(k')\) terms. Consequently, for arbitrary \(A_1\),
\[
\left|\sum_{\substack{p\in I_1\\(p,k')=1}}\chi^*(p)\right|
\ll \tau(k')^{C_0}r\,U\log^{-A_1}x. \tag{8}
\]
Here the exponential in (7), the prime-power term, and \(r\le\log^{B_0}x\) are all absorbed into the logarithmic saving.

There are at most \(\phi(r)\) primitive characters modulo \(r\), while the other factor is \(O(V)\) by (2). Therefore (6) gives
\[
\mathcal S_{\rm small}
\ll C_\rho\mathcal L_Wx\log^{-A_1}x
\sum_{r\le R_0}r
\sum_{k'\le D/r}\frac{\tau(k')^{C_0}}{\phi(k')}
\ll C_\rho\mathcal L_Wx\log^{-A_1}xR_0^2\log^{C_1}D. \tag{9}
\]
The \(r\)-factor is the classwise Siegel–Walfisz cost; the primitive-character multiplicity cancels \(\phi(r)\) in (6).

#### Large conductors

For filtered \(\alpha^{(k')}\) and \(\beta^{(k')}\), Kedlaya Theorem 18.2 and Cauchy–Schwarz give, for \(R<r\le2R\),
\[
\sum_{R<r\le2R}\frac1{\phi(r)}
\sum_{\chi\bmod r}^{*}|A_\chi B_\chi|
\ll
\frac1R
\bigl((U+R^2)\|\alpha\|_2^2\bigr)^{1/2}
\bigl((V+R^2)\|\beta\|_2^2\bigr)^{1/2}.
\]
The filters only reduce the \(\ell^2\)-norms. Using (2) and \(x\asymp UV\), this is
\[
\ll \log^C x\left(
\frac{x}{R}+\sqrt{x}(\sqrt U+\sqrt V)+R\sqrt x
\right). \tag{10}
\]
For fixed \(r\), summing over \(k'\le D/r\) costs
\[
\sum_{k'\le D/r}\frac1{\phi(k')}\ll\log D.
\]
Summing (10) over dyadic \(R\ge R_0\) therefore yields
\[
\mathcal S_{\rm large}\ll
C_\rho\mathcal L_W\log^{C_2}x
\left(
\frac{x}{R_0}
+\sqrt{x}(\sqrt U+\sqrt V)\log D
+D\sqrt x
\right). \tag{11}
\]
By (3), the middle term is \(O(x^{1-\eta/2}\log^C x)\), and the support bound gives \(D\sqrt x\le x^{1-\delta}\).

Choose \(B_0\) first so that \(x/R_0\) has the required logarithmic saving. Then choose
\[
A_1\ge A+2B_0+C_1+C_W+O(1)
\]
in (9). This ordering also fixes the Siegel–Walfisz modulus range before choosing its accuracy.

### 4. The case \(k=1\)

No Vaughan argument is needed. For \(q>1\), put
\[
B_q(n)=\mathbf1_{n\equiv N(q)}-\frac{\mathbf1_{(n,q)=1}}{\phi(q)}.
\]
For primitive classes \(b\bmod q\), set
\[
c_{q,b}=\mathbf1_{b=N}-\frac1{\phi(q)}.
\]
Then \(\sum_b c_{q,b}=0\) and \(\sum_b|c_{q,b}|\le2\), so
\[
\sum_{n\le y}\Lambda(n)B_q(n)
=\sum_b c_{q,b}\bigl(\psi(y;q,b)-y/\phi(q)\bigr). \tag{12}
\]
Thus the common-endpoint Bombieri–Vinogradov theorem gives, for every fixed \(K\),
\[
\sum_{q\le D}\left|\sum_{n\le y}\Lambda(n)B_q(n)\right|
\ll_K \frac{y}{\log^K y},\qquad y\asymp x. \tag{13}
\]
Indeed, choose the theorem parameter so that
\[
D\le \frac{\sqrt y}{\log^{L(K)}y};
\]
this follows from \(D\le x^{1/2-\delta}\).

The total prime-power contribution is bounded by
\[
\sum_{q\le D}\sum_{\substack{p^j\le y\\j\ge2}}
\log p\,|B_q(p^j)|
\ll
D\sqrt y\log^2y, \tag{14}
\]
because \(|B_q(p^j)|\le1+1/\phi(q)\) and \(\sum_{q\le D}1/\phi(q)\ll\log D\). This is power-saving.

Partial summation of (13), followed by subtraction of (14), gives the corresponding bound for \(\sum_{p\le y}B_q(p)\); interval differences are obtained by the same formula at their two endpoints. The integral in partial summation is legitimate because, for each common endpoint \(t\), Bombieri–Vinogradov is applied to the whole modulus sum before integrating in \(t\). There is no interchange of \(\sum_q\) with a per-modulus endpoint supremum. Hence every chart interval with endpoints \(t\asymp x\) has the required bound, and the one-variable chart integration costs \(\mathcal L_W\).

Combining the two cases and \(O(\log^{k_*}N)\) charts gives
\[
O_{A,W,C_\rho}\!\left(\frac{x}{\log^A x}\right)
=O_{A,W,C_\rho}\!\left(\frac{N}{\log^A N}\right),
\]
since \(N^{1-k_0}\ll x\ll N\).

### Self-audit and remaining source obligation

* For \(k=1\), the class \(N\bmod q\) moves with \(q\); (12) uses the exact primitive-class centering and the given uniform theorem.
* For \(k=2\), the two interval endpoints are independent; the large sieve is applied separately to the two supports.
* If \(r\) and \(k'\) share primes, (5) remains exact, and no assumption \((r,k')=1\) is made.
* Signed \(\rho\) is never cancelled; only \(|\rho(q)|\le C_\rho\) is used. Repeated labelled primes remain allowed.
* The proof is conditional on the actual physical coefficient bound, the stated geometric chart derivative control, the chart count, and the strict support inequality. A divisor-bounded convolution of one-bounded sequences does not itself supply \(C_\rho\). If the cited source verifies this only for the upper family, the theorem applies only to that family. This branch alone has no numerical Goldbach consequence.
