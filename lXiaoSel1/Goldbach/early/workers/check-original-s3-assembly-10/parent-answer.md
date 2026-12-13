## Conditional check: PASS, with one corrected intermediate arithmetic step

Let \(L=\log x\), \(M=VU^{2}/Y=xU/Y\), and \(v_i=mn_i-a\). I use the stated parallel premise for the direct close-plus-diagonal estimate, but none of rough09’s partial conclusions.

### 1. Direct off-close dirty classes

The divisor collapse is valid. For \(N\neq0\),
\[
\sum_{r\mid N}|\eta_d(r)|\le \tau(d)\tau_3(N),
\]
and, if \(p^e\Vert N\),
\[
\sum_{\substack{r\mid N\\p\mid r}}\tau(r)
=\frac{e(e+3)}2\tau_3(N/p^e)\le\tau_3(N).
\]
Thus the three collapsed weights are bounded by
\[
\tau(d)^2\tau_3(v_1)\tau_3(v_2)
 \le \tau(d)^2\tau(v_1)^2\tau(v_2)^2.
\]
No squarefreeness or restriction on prime powers is used.

The invariants are also correct:

* If \(p\mid(r,s)\), then \(p>z\), \(\ell p\mid v_1,v_2\), and support gives \(p\nmid a\). The congruences force \(p\nmid m\), so both \(n_i\) lie in the same class modulo \(\ell p\).
* If \(p\mid(s,\ell)\), then \(p>z\), hence \(p\nmid d\) because \(d\) is \(z\)-smooth, and therefore \(p\mid q\). Moreover \(\ell p\mid v_2\). Here \(n_1\) is only restricted modulo \(\ell\), while \(n_2\) is restricted modulo \(\ell p\).
* If \(p\mid(n_1,n_2)\), the original coprimalities imply \(p\nmid\ell\), and the two variables lie in one CRT class modulo \(\ell p\). No condition on \(p\mid a\) or \(p\mid m\) is needed.

For \(n\equiv c\pmod f\), the numbers \(v=mn-a\) lie in one class modulo \(mf\), in an interval of length \(O(mU)\). The supplied shifted-divisor estimate with \(\delta'=\delta/2\) therefore applies whenever
\[
f\le Ux^{-\delta/2},
\]
and gives
\[
\sum_{\substack{n\in I\\n\equiv c\;(f)}}\tau(|v|)^B
\ll \frac Uf\,\tau(mf)^B L^{O(1)}. \tag{1}
\]
The nonzero exclusion is exactly \(v\neq0\). The factor \(\tau(mf)^B\) is harmless after summing over \(m\), using
\[
\sum_{m\asymp V}\tau(m)^C\ll VL^{O(1)}.
\]

There is a minor arithmetic omission in rough09’s small-\(f\) table. Applying (1) to both marginals gives two factors \(1/\ell\), hence
\[
\sum_{q\asymp Q,d\asymp D}\frac{\tau(qd)^C}{(qd)^2}
 \ll \frac{L^C}{QD}=\frac{L^C}{Y},
\]
not the single-\(Y\) factor suggested by its displayed table. This is favorable. In the single-lift class, writing \(q=pk\) gives uniformly in \(p\), including \(p\asymp Q\),
\[
\sum_{\substack{q\asymp Q\\p\mid q}}\frac{\tau(q)^C}{q^2}
 \ll\frac{L^C}{pQ},\qquad
\sum_{\substack{q\asymp Q\\p\mid q}}\frac{\tau(q)^C}{q}
 \ll\frac{L^C}{p}.
\]
The sums are empty when \(p>2Q\), and no exponent of \(p\) in \(q\) is lost.

Consequently, for \(f=\ell p\le Ux^{-\delta/2}\), the corrected bounds are
\[
\begin{array}{c|c}
\text{class}&\text{contribution for fixed }p\\ \hline
p\mid(r,s)&\displaystyle \ll \frac{VU^2}{Y^2p^2}L^C\\[1mm]
p\mid(s,\ell)&\displaystyle \ll \frac{VU^2}{Y^2p^2}L^C\\[1mm]
p\mid(n_1,n_2)&\displaystyle \ll \frac{VU^2}{Y^2p^2}L^C .
\end{array}
\]
For the middle row, one marginal has modulus \(\ell\), the other \(\ell p\), and the restriction \(p\mid q\) supplies the second \(1/p\). Thus all small-\(f\) rows are \(O(M/(Yz))\), hence certainly \(O(M/z)\).

For the complementary range, choose the individual pointwise divisor exponents so that the product
\[
\tau(d)^2\tau(v_1)^2\tau(v_2)^2\le x^{\delta/16}.
\]
Here all arguments are polynomial in \(x\). Since
\[
\ell\le Ux^{-\delta},\qquad \ell p>Ux^{-\delta/2},
\]
one has \(p>x^{\delta/3}\) eventually.

For the two common-class classes, a class modulo \(\ell p\) contains \(N\) integers, and
\[
N(N-1)\le \frac{U^2}{\ell^2p^2}+\frac{U}{\ell p}.
\]
Summing \(q,d\) gives
\[
\ll x^{\delta/16}\left(\frac{M}{p^2}+\frac{x}{p}\right).
\]
For the single-lift class, retaining both endpoint terms,
\[
\#\{n_1\bmod\ell\}\#\{n_2\bmod\ell p\}
\ll
\left(\frac U\ell+1\right)\left(\frac U{\ell p}+1\right).
\]
The restriction \(p\mid q\) gives at most \(O(Y/p)\) weighted \(q,d\)-choices, so this row is
\[
\ll x^{\delta/16}
 \left(\frac{M}{p^2}+\frac{x}{p^2}+\frac{x}{p}+\frac{VY}{p}\right).
\]
Since \(VY\le x^{1-\delta}\), the prime tails are bounded by
\[
Mx^{\delta/16}\sum_{p>x^{\delta/3}}p^{-2}
 +x^{1+\delta/16}L^C
 \ll \frac Mz+xL^C.
\]
Indeed \(M=xU/Y\ge x^{1+\delta}\), while
\[
\frac Mz\ge x^{1+\delta-1/(\log\log x)^3}
\]
eventually dominates \(x^{1+\delta/16}L^C\). Thus the direct dirty union is
\[
O\!\left(\frac{VU^2L^C}{Yz}+xL^C\right). \tag{2}
\]
This proves all three rough09 classes; its claimed final estimate is correct, although its small-\(f\) arithmetic was misstated.

### 2. Clean zero mode versus the full \(M+P\)

First,
\[
B_r\overline{B_s}
+\phi(\ell)\sum_{b\bmod\ell}^{*}D_r(b)\overline{D_s(b)}
=\phi(\ell)\sum_{b\bmod\ell}^{*}A_r(b)\overline{A_s(b)}.
\]
Hence \(M+P\) is exactly the zero-mode expansion with kernel
\[
K_\ell(r,s)=\phi(\ell)c_\ell(r,s)
=\frac1{\ell rs}
 \prod_{\substack{p\mid(r,s)\\p\nmid\ell}}
 \left(1-\frac1p\right)^{-1}. \tag{3}
\]
Thus full \(M+P\) has only the compatibility \(n_1\equiv n_2\pmod\ell\), not modulo \(\ell\gcd(r,s)\).

For restoration estimates, expand (3) as
\[
K_\ell(r,s)
=\frac1{\ell rs}
 \sum_{\substack{t\mid(r,s)\\(t,\ell)=1}}\frac1t.
\]
Because \(r,s\) are \(z\)-rough, this extra product is bounded by a fixed divisor power of \(r\), and all shared-prime-power effects are absorbed by fixed divisor moments. In particular,
\[
\sum_{r,s\asymp R}|\eta_d(r)\eta_d(s)|K_\ell(r,s)
 \mathbf1_{p\mid(r,s)}
 \ll \frac{\tau(d)^2L^C}{\ell p^2},
\]
and analogous estimates hold for \(p\mid(s,\ell)\), with the additional restriction \(p\mid q\).

For unrestricted \(n_1,n_2\asymp U\) in the same class modulo \(\ell\),
\[
\#\{n_1\equiv n_2\pmod\ell\}\ll \frac{U^2}{\ell}+U. \tag{4}
\]
Using (4), the \(p\mid(r,s)\) and \(p\mid(s,\ell)\) restorations are
\[
\ll VL^C\left(\frac{U^2}{Y}+U\right)
 \sum_{p>z}\frac1{p^2}
\ll VL^C\left(\frac{U^2}{Yz}+U\right). \tag{5}
\]
For \(p\mid(n_1,n_2)\), necessarily \(p\nmid\ell\). Writing \(n_i=pk_i\), the nonzero-difference count is
\[
\ll \frac{U^2}{p^2\ell}+\frac Up.
\]
The first term gives the same \(U^2/(Yz)\) contribution; the second uses
\[
\sum_{p>z}\frac1p\ll\log\log x,
\]
and is \(O(VUL^C)\).

For close nonzero differences, \(n_1-n_2=\ell k\), so
\[
\#\{0<|n_1-n_2|\le U/L^{C_{\rm sep}}\}
\ll \frac{U^2}{\ell L^{C_{\rm sep}}}+U.
\]
The diagonal contributes \(O(U)\). After the kernel sums this is
\[
O\!\left(
\frac{VU^2}{Y}L^{C-C_{\rm sep}}+xL^C
\right). \tag{6}
\]
Thus the full clean-zero restoration is
\[
O\!\left(
VL^C\left(\frac{U^2}{Yz}+U\right)
+\frac{VU^2}{Y}L^{C-C_{\rm sep}}
\right). \tag{7}
\]
No second dirty CRT zero term is needed.

### 3. Equality restoration

If \(a<0\), no positive \(m,n\) satisfy \(mn=a\). If \(a>0\), an equality fixes a positive divisor \(n_1\mid a\) and \(m=a/n_1\). On a clean tuple, support gives \((a,\ell s)=1\), so the other residue condition reduces to
\[
n_2\equiv n_1\pmod{\ell s}.
\]
Because \(n_1\) itself is one member of this class and \(n_2\neq n_1\), the remaining count is at most \(U/(\ell s)\), with no \(+1\). Summing \(s\) harmonically, \(r\) unweighted, and \(q,d\) harmonically gives
\[
O(RUL^C\tau(a))=RUx^{o(1)}.
\]
The symmetric equality is identical; both equalities would force \(n_1=n_2\), already excluded. This also retains the original signed \(a\).

### 4. CRT and final identity

On clean tuples, \((r,s)=1\) and \((s,\ell)=1\), so \(\ell r\) and \(s\) are coprime. The congruences reduce to
\[
m\equiv a\,n_1^{-1}\pmod{\ell r},
\qquad
m\equiv a\,n_2^{-1}\pmod s,
\]
with compatibility \(n_1\equiv n_2\pmod\ell\). No coprimality \((n_2,\ell r)=1\) is asserted. The CRT modulus is \(\ell rs\), and the two-inverse phase is exactly
\[
e\!\left(
\frac{ah\,\operatorname{inv}(n_1s)}{qdr}
+\frac{ah\,\operatorname{inv}(n_2qdr)}s
\right).
\]
The zero mode is \(Vh_0/(\ell rs)\). Poisson truncation at
\[
H\asymp \frac{YR^2L^5}{V}
\]
leaves only the stated nonzero \(h\)-sum; the exponential Fourier decay makes the omitted tail smaller than any fixed power of \(L\), uniformly after the divisor-moment sums.

Therefore, with
\[
E_2=\sum_{d\sim D}\frac{E_3(d)}d
\]
and the frozen \(E_3\) summand and phase,
\[
\boxed{
S_3'=M+P+VE_2+
O_A\!\left(
\frac{VU^2}{Y(\log x)^A}+RUx^{o(1)}
\right)
}
\]
for every fixed \(A\), after choosing \(C_{\rm sep}\) after the fixed divisor constants. The absorption uses \(U/Y\ge x^\delta\), hence \(M\ge x^{1+\delta}\), and \(z^{-1}\le L^{-A}\) eventually. All shifted-divisor applications satisfy the required length-to-modulus margin, and all inherited translated-Shiu conditions remain in force.
