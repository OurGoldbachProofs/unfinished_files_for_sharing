### Source and scope

I use only the cited source locations—commit `a988cba584d803ae2856a0de50efb582f4f3dd6a`, `argument.tex` “current-PP”, and `coefficient-appendix.tex` lines 238–249, 258–280, 321–331, 385–487, 632–640—together with:

* Tao, 254A Notes 2, Exercise 64, for classical Siegel–Walfisz;
* Kedlaya, *Analytic Number Theory*, Theorem 19.1, for the common-endpoint form;
* Kedlaya, Theorem 18.2, for the primitive-character large sieve.

The argument proves the estimate for every physical family satisfying the hypotheses below. It does not infer those hypotheses from a convolution representation.

---

## 1. Below-half support after the trim

Let
\[
e_{\rm up}=\frac{19}{48},\qquad
e_{\rm low}=\frac{38}{125},\qquad
e_{\rm mark}=\frac{1527}{3584}.
\]
Suppose the complete support in family \(F\) after all attachments, meshes and rescalings is
\[
D_F\ll N^{e_F+\kappa_F},
\]
where \(\kappa_F\) is the total exponent enlargement caused by those attachments. Since
\[
x\ge cN^{1-k_0},
\]
we have \(N\ll x^{1/(1-k_0)}\), and hence
\[
D_F\ll x^{(e_F+\kappa_F)/(1-k_0)}.
\]
Thus it is enough that
\[
2(e_F+\kappa_F)<1-k_0. \tag{1}
\]
Then one may take
\[
\delta_F=\frac12-\frac{e_F+\kappa_F}{1-k_0}>0,
\qquad
\delta=\min_F\delta_F>0.
\]
If a common enlargement exponent \(\kappa\) is used, the strongest condition is
\[
k_0+2\kappa<1-2\frac{1527}{3584}=\frac{265}{1792}. \tag{2}
\]
The other two margins are \(5/24\) and \(49/125\), respectively. Constants in the support do not affect (1).

---

## 2. Geometric charts

Put \(t_i=\log p_i/\log N\). On a fixed logarithmic box, let \(\widetilde W\) be a smooth compactly supported extension of a chart. Repeated integration from the left edge gives
\[
\widetilde W(\mathbf t)
=
\int_{\mathbb R^k}
\partial_{t_1}\cdots\partial_{t_k}\widetilde W(\mathbf u)
\prod_{i=1}^k \mathbf 1_{\{u_i\le t_i\}}\,d\mathbf u. \tag{3}
\]
Intersecting the half-line indicators with the fixed chart support gives product indicators of individual prime intervals. Thus the absolute cost of one chart is
\[
\mathcal L_W
=
\left\|\partial_{t_1}\cdots\partial_{t_k}\widetilde W\right\|_{L^1}. \tag{4}
\]
For a finite or polylogarithmic family of charts, replace this by the corresponding sum of \(L^1\)-norms. All endpoints in (3) depend on \(\mathbf u\), \(N\), and the original dyadic decomposition, but not on \(q\). The integral is over a fixed box, so fixed polylogarithmic mixed-derivative bounds give a polylogarithmic \(\mathcal L_W\).

No prime labels are sorted or merged. If equal primes are permitted by the original smooth weight, they remain permitted; the resulting convolution has only the bounded labelled-factorization multiplicity used below.

---

## 3. Small-conductor prime estimate

Let \(I=(u,v]\) be one of the prescribed prime intervals, with
\[
u\ge x^\eta,\qquad v\ll x^{1-\eta},
\]
and let \(\chi\) be a nonprincipal primitive character modulo \(r\le \log^B x\). Then, for every \(k'\ge1\),
\[
\sum_{\substack{p\in I\\(p,k')=1}}\chi(p)
\ll_{B,A_1}
\tau(k')^{C_0}U\log^{-A_1}x, \tag{5}
\]
where \(I\subset[U,cU]\) and \(c\) is fixed.

Indeed, apply the cited Siegel–Walfisz theorem at the two fixed endpoints \(u,v\). Since \(u\ge x^\eta\), a modulus \(r\le\log^Bx\) is also \(O_{B,\eta}(\log^B u)\). Subtracting the two \(\psi\)-estimates gives
\[
\psi(v;r,b)-\psi(u;r,b)
=
\frac{v-u}{\phi(r)}
+O_{B,M}(x\log^{-M}x)
\]
uniformly in primitive \(b\). Removing prime powers costs \(O(\sqrt x\log^2x)\), and partial summation gives
\[
\pi(I;r,b)
=
\frac{\operatorname{Li}(v)-\operatorname{Li}(u)}{\phi(r)}
+O_{B,M}(x\log^{-M}x). \tag{6}
\]
For a nonprincipal character,
\[
\sum_{(b,r)=1}\chi(b)=0,
\]
so summing (6) over primitive classes yields one factor \(\phi(r)\le r\). Finally,
\[
\sum_{\substack{p\in I\\(p,k')=1}}\chi(p)
=
\sum_{p\in I}\chi(p)
-
\sum_{\substack{p\in I\\p\mid k'}}\chi(p),
\]
and the deleted sum has at most \(\omega(k')\le\tau(k')\) terms. This proves (5).

This uses the common endpoint theorem only at the two endpoints belonging to a fixed chart. There is no interchange of \(\sum_r\) with a per-modulus supremum over varying endpoints. Uniformity in the endpoints permits integration of (3) afterward.

---

## 4. The low-rank large-sieve estimate

Let \(\alpha\) be supported in an interval of length \(O(U)\), and \(\beta\) in one of length \(O(V)\). For \(k'\ge1\), set
\[
\alpha^{(k')}_m=\alpha_m\mathbf 1_{(m,k')=1},
\qquad
\beta^{(k')}_n=\beta_n\mathbf 1_{(n,k')=1}.
\]
For a primitive character \(\chi\bmod r\), write
\[
A_\chi=\sum_m\alpha^{(k')}_m\chi(m),
\qquad
B_\chi=\sum_n\beta^{(k')}_n\chi(n).
\]
For \(R<r\le2R\), Kedlaya Theorem 18.2 and Cauchy–Schwarz give
\[
\begin{aligned}
\sum_{R<r\le2R}\frac1{\phi(r)}
 \sum_{\chi\bmod r}^{*}|A_\chi B_\chi|
&\le \frac1R
\left(
\sum_{r\le2R}\frac r{\phi(r)}
 \sum_{\chi\bmod r}^{*}|A_\chi|^2
\right)^{1/2} \\
&\qquad\times
\left(
\sum_{r\le2R}\frac r{\phi(r)}
 \sum_{\chi\bmod r}^{*}|B_\chi|^2
\right)^{1/2}.
\end{aligned} \tag{7}
\]
The filters only decrease the \(\ell^2\)-norms. Thus
\[
\sum_{R<r\le2R}\frac1{\phi(r)}
 \sum_{\chi\bmod r}^{*}|A_\chi B_\chi|
\ll
\frac1R
\bigl((U+R^2)\|\alpha\|_2^2\bigr)^{1/2}
\bigl((V+R^2)\|\beta\|_2^2\bigr)^{1/2}. \tag{8}
\]
If
\[
\|\alpha\|_2^2\ll U\log^C x,\qquad
\|\beta\|_2^2\ll V\log^C x,
\]
and \(x\asymp UV\), expansion of (8) gives
\[
\ll \log^C x
\left(
\frac{x}{R}
+\sqrt{x}\,(\sqrt U+\sqrt V)
+R\sqrt{x}
\right). \tag{9}
\]
This is the required proof of the `coef:low-rank-BV` step; it is not being assumed as a black box.

For later divisor losses, fixed \(C\) gives
\[
\mathfrak S(X):=\sum_{n\le X}\frac{\tau(n)^C}{\phi(n)}
\ll_C(\log X)^{C'} . \tag{10}
\]
This follows directly from the Euler product for
\(\sum \tau(n)^C/\phi(n)n^{-s}\). If the two coprimality filters are exposed by inclusion–exclusion rather than absorbed in the sequences, each costs at most such a divisor sum; hence even two such sums are only polylogarithmic.

---

## 5. Exact character decomposition

For a chart, write the product of prime intervals as one prime slot \(p_1\in[U,cU]\) and the product \(n=p_2\cdots p_k\) of the remaining labelled slots in \([V,cV]\). Choose the first original slot; no relabelling is needed. Set
\[
\alpha_m=\mathbf 1_{\{m\text{ prime}\}}\mathbf 1_{m\in I_1},
\]
and
\[
\beta_n=
\sum_{\substack{p_2,\ldots,p_k\\p_2\cdots p_k=n}}
\prod_{i=2}^k\mathbf 1_{p_i\in I_i}. \tag{11}
\]
Because prime factorization is unique, the number of ordered factorizations into \(k-1\) primes is at most \((k-1)!\), including repeated primes. Hence
\[
\|\alpha\|_2^2\ll U,\qquad
\|\beta\|_2^2\ll V,\qquad
\sum_n|\beta_n|\ll V. \tag{12}
\]
The original lower bound \(p_i\ge cN^{a_*}\) and \(x\ll N\) give
\[
U\gg x^{a_*},\qquad
V\gg x^{(k-1)a_*}.
\]
Since \(x\asymp UV\), after fixing
\[
0<\eta<\min(a_*,(k-1)a_*),
\]
we have
\[
x^\eta\ll U,V\ll x^{1-\eta}. \tag{13}
\]

For \((q,N)=1\), Dirichlet orthogonality gives the exact identity
\[
\begin{aligned}
&\sum_{m,n}\alpha_m\beta_n
\left[
\mathbf 1_{mn\equiv N\pmod q}
-\frac{\mathbf 1_{(mn,q)=1}}{\phi(q)}
\right] \\
&\qquad =
\frac1{\phi(q)}
\sum_{\substack{\chi\bmod q\\\chi\ne\chi_0}}
\overline{\chi}(N)
\left(\sum_m\alpha_m\chi(m)\right)
\left(\sum_n\beta_n\chi(n)\right). \tag{14}
\end{aligned}
\]
The principal-character term is exactly
\[
\frac1{\phi(q)}
\sum_{m,n}\alpha_m\beta_n\mathbf1_{(mn,q)=1};
\]
it is not replaced by an approximate mean.

Group the nonprincipal characters by conductor. Write uniquely
\[
q=rk',
\]
where \(r\) is the conductor. If \(\chi^*\) is primitive modulo \(r\), extended by zero off the units modulo \(r\), its induced character modulo \(q\) is
\[
\chi_q(n)=\chi^*(n)\mathbf1_{(n,k')=1}. \tag{15}
\]
This formula remains valid when \((r,k')>1\): the zero extension of \(\chi^*\) supplies the filter at primes dividing \(r\), while the displayed indicator supplies the filter at primes dividing \(k'\). Thus both factors in (14) carry the exact filters
\[
(m,k')=1,\qquad(n,k')=1. \tag{16}
\]
Moreover,
\[
\phi(rk')\ge \phi(r)\phi(k'), \tag{17}
\]
as follows prime by prime.

The conventions are:

* \(q=1\): \(\phi(1)=1\), both terms in the bracket equal \(1\), so the contribution is identically zero.
* \((q,N)>1\): these moduli are absent by the support hypothesis. If desired, set the physical coefficient there equal to zero; no character expansion is used for them.

---

## 6. Small conductors, \(r\le R_0\)

Let
\[
R_0=\log^{B_0}x.
\]
Apply (5) to the chosen prime slot. For every primitive nonprincipal \(\chi\bmod r\),
\[
\left|\sum_m\alpha^{(k')}_m\chi^*(m)\right|
\ll \tau(k')^{C_0}U\log^{-A_1}x. \tag{18}
\]
The other factor is bounded absolutely:
\[
\left|\sum_n\beta^{(k')}_n\chi^*(n)\right|
\le \sum_n|\beta_n|\ll V. \tag{19}
\]
There are at most \(\phi(r)\) primitive characters modulo \(r\). Using (17), the contribution of all \(r\le R_0\) is therefore
\[
\ll C_*UV\log^{-A_1}x
\sum_{r\le R_0}r
\sum_{k'\le D/r}\frac{\tau(k')^{C_0}}{\phi(k')}. \tag{20}
\]
Thus
\[
\mathcal S_{\rm small}
\ll
C_*\mathcal L_W
x\log^{-A_1}x
R_0^2(\log D)^{C_1}. \tag{21}
\]
The factor \(r\) in (20) is precisely the factor arising when the classwise Siegel–Walfisz error is summed over primitive residue classes; the primitive-character multiplicity \(\phi(r)\) cancels the \(1/\phi(r)\) from (17).

Choose
\[
A_1\ge A+2B_0+C_W+C_1+O(1). \tag{22}
\]
Then (21) is \(O(x\log^{-A}x)\).

---

## 7. Large conductors, \(r>R_0\)

For a dyadic interval \(R<r\le2R\), apply (9) to
\[
\alpha^{(k')},\qquad \beta^{(k')}.
\]
The \(k'\)-factor from (17) is bounded by
\[
\sum_{k'\le D/r}\frac1{\phi(k')}\ll\log D. \tag{23}
\]
If the two filters are exposed by inclusion–exclusion, the corresponding two divisor sums are bounded by (10); absorbing them in the sequences gives the stronger estimate directly.

Summing (9) over dyadic \(R\ge R_0\) gives
\[
\mathcal S_{\rm large}
\ll
\mathcal L_W\log^{C_2}x
\left[
\frac{x}{R_0}
+\sqrt{x}(\sqrt U+\sqrt V)\log D
+D\sqrt{x}
\right]. \tag{24}
\]
By (13),
\[
\sqrt{x}\sqrt U\ll x^{1-\eta/2},
\qquad
\sqrt{x}\sqrt V\ll x^{1-\eta/2},
\]
and by the support hypothesis,
\[
D\sqrt{x}\le x^{1-\delta}.
\]
Choose \(B_0\) first so that
\[
B_0\ge A+C_2+C_W+O(1). \tag{25}
\]
Then all three terms in (24) are \(O(x\log^{-A}x)\).

Combining (21), (24), the chart integral (3), and the \(O(\log^{k_*}N)\) charts gives
\[
O_{A,W,C_*}\!\left(\frac{x}{\log^A x}\right).
\]
Since \(x\ll N\) and \(x\ge cN^{1-k_0}\), \(\log x\asymp\log N\), so this is
\[
O_{A,W,C_*}\!\left(\frac{N}{\log^A N}\right). \tag{26}
\]

---

## 8. The case \(k=1\)

For one prime slot, the small-conductor argument is the same, with the beta factor omitted. The class \(N\bmod r\) is allowed to move with \(r\); the cited theorem is uniform in the primitive residue class, so no fixed-class assumption is made.

For large conductors, one needs the linear-prime consequence of the same large sieve. It follows from the elementary finite Vaughan decomposition obtained by expanding
\[
\Lambda=\mu*\log=\mu*1*\Lambda
\]
with truncated Möbius factors. After choosing a cutoff \(z=\log^{B_1}x\), it is a finite sum of:

1. Type I convolutions, in which one factor is at most \(z\); and
2. Type II convolutions, in which both factors are at least \(z\).

The coefficients are divisor- or logarithmically bounded, not assumed one-bounded. On Type II terms, (9) gives
\[
\frac{x}{R_0}
+\frac{x}{\sqrt z}
+D\sqrt{x}.
\]
On Type I terms, the small factor is summed explicitly; the remaining factor is a finite combination of \(1\)- and \(\log\)-sequences. Its primitive-character sum over an interval is \(O(r\log x)\) by periodicity and partial summation. This gives
\[
O\!\left((D^2z+x/z)\log^C x\right).
\]
The two coprimality filters in (16) cost only the divisor sums (10). Thus, for \(r>R_0\),
\[
\mathcal P_1
\ll
\log^C x
\left(
\frac{x}{R_0}
+\frac{x}{\sqrt z}
+\frac{x}{z}
+D^2z
+D\sqrt{x}
\right). \tag{27}
\]
Choose \(B_1\) sufficiently large. Since \(D^2z\ll x^{1-2\delta}\log^{B_1}x\), all terms are \(O(x\log^{-A}x)\).

Finally, passing from \(\Lambda\) to the actual prime indicator uses:

* removal of prime powers, at cost \(O(\sqrt x\log^2x)\);
* partial summation on each fixed interval;
* exact character subtraction of the principal term.

This proves the required \(k=1\) estimate uniformly in the moving primitive class. Integrating the one-variable version of (3) preserves the same endpoint uniformity.

---

## 9. Self-audit

* **\(k=1\), moving primitive class.** The residue is \(N\bmod r\), which varies with \(r\). The classwise SW estimate is uniform in that residue, and no per-modulus endpoint supremum is summed. The principal character gives exactly the coprime mean.

* **\(k=2\), disjoint interval endpoints.** One has \(\alpha\) on the first original interval and \(\beta\) on the second. The large sieve is applied separately on their integer intervals; disjointness is irrelevant. No common endpoint is assumed. The chart integral has endpoints independent of \(q\).

* **Overlapping conductor/cofactor support.** If a prime divides both \(r\) and \(k'\), the primitive character is already zero there and the explicit \((n,k')=1\) filter remains present. No assumption \((r,k')=1\) is used. The exact principal mean deletes primes dividing the full modulus \(q=rk'\).

* **Labels and repeated primes.** The beta convolution counts ordered labelled prime factorizations. Its multiplicity is at most \((k-1)!\), including repeated primes. No distinct-prime restriction has been inserted.

* **Signed coefficients.** The proof uses only \(|\rho(q)|\), so the same signed \(\rho\) remains in both terms and no cancellation is claimed.

### Physical obligations

The following must be verified in the physical source:

1. The actual modulus coefficient satisfies \(|\rho(q)|\le C_*\), or is a finite/polylogarithmic absolute sum of coefficients with such bounds. A representation as a divisor-bounded convolution of one-bounded sequences does **not** by itself provide this bound.
2. The geometric weight has the stated compact extension and mixed logarithmic derivative \(L^1\)-control, with no additional sharp joint arithmetic filter.
3. The attachment exponents and trim satisfy (1), equivalently (2) for a common enlargement.
4. The number of charts is \(O(\log^{k_*}N)\), with all endpoints independent of \(q\).

If the physical size hypothesis is verified only for the upper family, then (26) is a theorem only for that upper family. It does not automatically cover the ordinary lower or marked rank-at-most-two families. This branch, by itself, has no numerical Goldbach consequence.
