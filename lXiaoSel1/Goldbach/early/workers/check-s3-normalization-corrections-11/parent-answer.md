Let \(L=\log x\), \(Y=QD\), and
\[
M=\frac{VU^{2}}Y=\frac{xU}{Y}.
\]
The argument below is conditional on the stated translated-Shiu estimate and the parallel close-plus-diagonal premise. It does not assume the previous checker’s PASS.

## 1. Corrected small-\(f\) normalization

For \(N\neq0\), the given bound \(|\eta_d(r)|\le \tau(d)\tau(r)\) gives, with all prime powers retained,
\[
\sum_{r\mid N}|\eta_d(r)|
 \le \tau(d)\sum_{r\mid N}\tau(r)
 =\tau(d)\tau_3(N).
\]
Thus the two collapsed marginals have weight
\[
\tau(d)^2\tau_3(v_1)\tau_3(v_2),
\qquad v_i=mn_i-a\neq0.
\]
No squarefreeness is used.

Suppose \(n\equiv c\pmod f\). Then \(v=mn-a\) lies in one class modulo \(mf\), in an interval of length \(O(mU)\). Apply the translated-Shiu premise to the interval of \(v\)'s with modulus \(mf\) and \(\delta'=\delta/2\). The required margin is
\[
mf\le mU x^{-\delta/2},
\]
equivalently \(f\le Ux^{-\delta/2}\). Hence
\[
\sum_{\substack{n\asymp U\\n\equiv c\;(f)}}\tau(|mn-a|)^B
 \ll \frac Uf\,\tau(mf)^B L^{O_B(1)}. \tag{1}
\]
The exclusion \(v=0\) is exactly the hypothesis in the premise.

For the three rough classes, the relevant marginal moduli are:

- \(p\mid(r,s)\): both marginals have modulus \(\ell p\);
- \(p\mid(s,\ell)\): the first has modulus \(\ell\), the second \(\ell p\);
- \(p\mid(n_1,n_2)\): both variables lie in one class modulo \(\ell p\).

In the second class, \(p>z\), while \(d\) is \(z\)-smooth, so \(p\nmid d\). Since \(p\mid\ell=qd\), necessarily \(p\mid q\).

The \(m\)-weights are harmless without any pointwise \(x^\varepsilon\): for a fixed constant \(C_0\),
\[
\sum_{m\asymp V}\tau(m)^{C_0}\ll VL^{O_{C_0}(1)},
\]
and \(\tau(m\ell p)^{C_0}\ll \tau(m)^{C_0}\tau(\ell p)^{C_0}\). Thus the two applications of (1), together with the \(\eta_d\)-collapse, reduce the remaining normalization to weighted \(q,d\)-sums.

The unrestricted squared harmonic sum is
\[
\sum_{q\asymp Q}\sum_{d\asymp D}
 \frac{\tau(qd)^C}{(qd)^2}
 \ll \frac{L^{O_C(1)}}{QD}
 =\frac{L^{O_C(1)}}Y. \tag{2}
\]
There is only one outside \(1/Y\), not \(1/Y^2\).

For \(p\mid q\), write \(q=pk\), allowing further powers of \(p\) in \(k\). Since
\[
\tau(pk)\le 2\tau(k)
\]
for every prime power, uniformly in \(p\),
\[
\sum_{\substack{q\asymp Q\\p\mid q}}\frac{\tau(q)^C}{q^2}
 \ll \frac{L^{O_C(1)}}{pQ},
\qquad
\sum_{\substack{q\asymp Q\\p\mid q}}\frac{\tau(q)^C}{q}
 \ll \frac{L^{O_C(1)}}p. \tag{3}
\]
The first estimate is uniform also when \(p\asymp Q\); the sum is empty for \(p>2Q\).

Consequently, for fixed \(p>z\), the corrected small-\(f\) rows are
\[
\begin{array}{c|c}
\text{class}&\text{bound}\\ \hline
p\mid(r,s)&\displaystyle
 \frac{VU^2}{Yp^2}L^{O(1)}\\[1mm]
p\mid(s,\ell)&\displaystyle
 \frac{VU^2}{Yp^2}L^{O(1)}\\[1mm]
p\mid(n_1,n_2)&\displaystyle
 \frac{VU^2}{Yp^2}L^{O(1)}.
\end{array} \tag{4}
\]
For the middle row, the lifted marginal contributes one \(1/p\), while (3) supplies the other \(1/p\). Summing over \(p>z\) gives
\[
\ll \frac{VU^2}{Y}\,L^{O(1)}
 \sum_{p>z}\frac1{p^2}
\ll \frac{M}{z}L^{O(1)}. \tag{5}
\]

Thus the previous checker’s three entries \(VU^2/(Y^2p^2)\) are excluded. Its preceding evaluation (2) was correct, but it then inserted an additional outside \(1/Y\).

For the complementary range \(\ell p>Ux^{-\delta/2}\), the stated ranges imply \(p>x^{\delta/3}\) eventually. Choose the individual pointwise exponents so that the product of all collapsed divisor weights is at most \(x^{\delta/16}\). The unweighted counts retain both endpoint terms. For the two common-class rows they are
\[
\frac{U^2}{\ell^2p^2}+\frac U{\ell p};
\]
for the single lift they are bounded by
\[
\left(\frac U\ell+1\right)\left(\frac U{\ell p}+1\right).
\]
Using \(q=pk\) in the latter gives terms
\[
\frac{M}{p^2}+\frac{x}{p^2}+\frac{x}{p}+\frac{VY}{p}
\]
up to fixed logarithms and \(x^{\delta/16}\). Summing over \(p>x^{\delta/3}\), the terms with \(p^{-2}\) are below \(M/z\). The remaining term
\[
x^{1+\delta/16}L^{O(1)}
\]
must not be relabelled \(xL^{O(1)}\); instead,
\[
\frac Mz\ge x^{1+\delta-1/(\log\log x)^3}
\]
eventually absorbs it. Hence the large-\(f\) part also gives \(O(M/z\,L^{O(1)})\).

## 2. Correct kernel and full \(M+P\) restoration

The algebraic identity
\[
B_r\overline{B_s}
+\phi(\ell)\sum_{b\bmod\ell}^{*}D_r(b)\overline{D_s(b)}
=\phi(\ell)\sum_{b\bmod\ell}^{*}A_r(b)\overline{A_s(b)}
\]
is valid. Therefore the full zero mode has kernel
\[
K_\ell(r,s)=\phi(\ell)c_\ell(r,s)
=\frac1{\ell rs}
 \prod_{\substack{p\mid(r,s)\\p\nmid\ell}}
 \left1-\frac1p\right)^{-1}. \tag{6}
\]
The checker’s expansion
\[
\sum_{\substack{t\mid(r,s)\\(t,\ell)=1}}\frac1t
\]
is false. The exact expansion is
\[
\prod_{\substack{p\mid g\\p\nmid\ell}}
 \left(1-\frac1p\right)^{-1}
=
\sum_{\substack{t\mid\operatorname{rad}(g)\\(t,\ell)=1}}
 \frac1{\phi(t)},\qquad g=(r,s). \tag{7}
\]
For example, at \(g=p\), the product is \(p/(p-1)\), whereas the erroneous sum is \(1+1/p\).

Since every prime dividing \(r,s\) exceeds \(z\), and \(g\le x^K\) for a fixed \(K\),
\[
\log\prod_{p\mid g}\left(1-\frac1p\right)^{-1}
\ll \frac{\omega(g)}z
\ll \frac{\log x}{z\log z}.
\]
Thus the product is
\[
\exp\!\left(O\!\left(\frac{\log x}{z\log z}\right)\right)=O(1) \tag{8}
\]
uniformly. This avoids all \(x^\varepsilon\) losses in the log-sensitive restoration.

The required harmonic bounds follow directly from
\[
|\eta_d(r)|\le\tau(d)\tau(r),\qquad
\sum_{n\asymp X}\frac{\tau(n)^A}{n}\ll_A L^{O_A(1)}.
\]
Writing \(r=pk\) and using \(\tau(pk)\le2\tau(k)\) gives
\[
\sum_{\substack{r\asymp R\\p\mid r}}\frac{|\eta_d(r)|}{r}
\ll \frac{\tau(d)L^{O(1)}}p. \tag{9}
\]
Hence \(p\mid(r,s)\) supplies two genuine harmonic \(1/p\) factors. For \(p\mid(s,\ell)\), one comes from (9), and the other from \(p\mid q\):
\[
\sum_{\substack{q\asymp Q\\p\mid q}}\frac1q\ll \frac Lp,
\qquad
\sum_{\substack{q\asymp Q\\p\mid q}}\frac1{q^2}
\ll \frac1{pQ}. \tag{10}
\]
The unrestricted \(r,s\) norm is only \(L^{O(1)}\), since
\[
\sum_{r,s}\frac{|\eta_d(r)\eta_d(s)|}{rs}
\ll \tau(d)^2L^{O(1)}.
\]

For unrestricted \(n_1,n_2\asymp U\) in a common class modulo \(\ell\),
\[
\#\{n_1\equiv n_2\pmod\ell\}
\ll \frac{U^2}{\ell}+U. \tag{11}
\]
Combining (8)–(11), both \(p\mid(r,s)\) and \(p\mid(s,\ell)\) contribute, for fixed \(p\),
\[
\ll VL^{O(1)}
 \left(\frac{U^2}{Yp^2}+\frac U{p^2}\right). \tag{12}
\]
For \(p\mid(n_1,n_2)\), one has \(p\nmid\ell\), and writing \(n_i=pk_i\) gives
\[
\#\{n_1\equiv n_2\pmod\ell,\ p\mid n_1,n_2\}
\ll \frac{U^2}{p^2\ell}+\frac Up. \tag{13}
\]
Thus the corresponding contribution is
\[
\ll VL^{O(1)}
 \left(\frac{U^2}{Yp^2}+\frac Up\right). \tag{14}
\]
Summing over \(p>z\) yields
\[
O\!\left(
VL^{O(1)}
\left(\frac{U^2}{Yz}+U\right)\right). \tag{15}
\]

For close nonzero pairs, \(n_1-n_2=\ell k\), so
\[
\#\{0<|n_1-n_2|\le U/L^{C_{\rm sep}}\}
\ll \frac{U^2}{\ell L^{C_{\rm sep}}}+U.
\]
The diagonal contributes \(O(U)\). With the unrestricted kernel norm this gives
\[
O\!\left(
\frac{VU^2}{Y}L^{C-C_{\rm sep}}
+VU L^C
\right), \tag{16}
\]
where \(C\) is independent of \(C_{\rm sep}\). No second dirty CRT zero term is needed.

## 3. Equality, CRT, and final assembly

If \(a<0\), no positive factorization \(mn=a\) exists. If \(a>0\), an equality fixes a divisor \(n_1\mid a\) and \(m=a/n_1\). On a clean tuple, support gives \((a,\ell s)=1\), so the other variable satisfies \(n_2\equiv n_1\pmod{\ell s}\). Since \(n_2\neq n_1\), the count is at most \(U/(\ell s)\), with no \(+1\). Summing one of \(r,s\) unweighted and the other harmonically gives
\[
O(RU\,\tau(a)L^{O(1)})=RUx^{o(1)}. \tag{17}
\]
The symmetric equality is identical; both equalities would force \(n_1=n_2\).

On clean tuples, \((r,s)=(s,\ell)=1\), hence \(\gcd(\ell r,s)=1\). After retaining the common congruence modulo \(\ell\), the simultaneous congruences have modulus \(\ell rs\), compatibility \(n_1\equiv n_2\pmod\ell\), and zero coefficient
\[
\frac1{\ell rs}=\phi(\ell)c_\ell(r,s).
\]
Only the inverse modulo \(s\) is required; no assertion \((n_2,\ell r)=1\) is made. The nonzero phase is exactly
\[
e\!\left(
\frac{ah\,\operatorname{inv}(n_1s)}{qdr}
+\frac{ah\,\operatorname{inv}(n_2qdr)}s
\right).
\]
Thus the frozen \(E_2=\sum_dE_3(d)/d\) is unchanged, and the exponential decay of \(\widehat\psi\) pays the Fourier tail.

Combining the corrected direct dirty estimate, the stated parallel close-plus-diagonal premise, (15)–(17), and choosing \(C_{\rm sep}\) after the fixed divisor constants gives
\[
\boxed{
S_3'=M+P+VE_2+
O_A\!\left(
\frac{VU^2}{Y(\log x)^A}+RUx^{o(1)}
\right).
}
\]
Here \(z^{-1}\le L^{-A}\) eventually, while \(U/Y\ge x^\delta\) implies \(M\ge x^{1+\delta}\), absorbing all \(VU L^C=xL^C\) endpoint terms. The two excluded checker lines are precisely the \(1/Y^2\) small-\(f\) table and the false \(1/t\)-expansion of the kernel. No estimate of \(P\), spectral input, or claim about a parent \(G(a)\) is used.
