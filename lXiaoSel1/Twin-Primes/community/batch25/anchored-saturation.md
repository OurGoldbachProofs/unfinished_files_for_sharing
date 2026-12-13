# The exact-shift term at nonlinear saturation

**Paper proof of (2) in [occupied-rows](occupied-rows.md).** All notation there. We require the fixed-order transfer in its §2, not ND. At most one actual twin pair is retained as an arbitrary function of a **single** direction; no model is substituted for it. All estimates below hold for \(1\le K\le L/\log z\).

## 1. One repeated column

Write \(c_v(n)=v(n)v(n+2)\) for \(v=f,g\), \(C_v=\sum_{n\in I_0}c_v(n)\). We have
\[
 C_f=D(X)/L^2+O(X/L^3),\qquad
 C_g=(\mathfrak S+o(1))X/L^2.
\]
Use the ordinary twin upper sieve \(D(X)=O(X)\) and the two-root CRT count for g as in [prime-index §1](prime-index.md), with the larger cutoff permitted by [occupied-rows §2](occupied-rows.md). In particular \(C_v\ll X/L^2\) with no lower bound required.

For each row give individual sites independent Bernoulli hits with means v. The columns in that row use disjoint sites since \(q>2\); no independence across different rows is needed. A singleton in any column sets the two final products in the difference \(T-N\) to zero. With no singleton, the contribution is 0 for an empty row and \((-1)^{j+1}\) for j positive double hits. Thus
\[
 T_v-N_v=\sum_{n\in I_0} c_v(n)
       \prod_{\substack{m\ne n,\ m\in I_0\\m\equiv n\bmod q}}
                    (1-v(m))(1-v(m+2))+o(X/L^2).                  \tag{1}
\]
Indeed the absolute error is bounded by the expected number of pairs of distinct double hits. For f there are \(O(1+K)\) displacements tq, \(t\ne0\), and four distinct shifts on each. The same uniform Selberg bound as in occupied-rows §3 gives \(O((1+K) XL^{-4} z^{O(1)})\). For g use \(g\ll z^2/L\). Both errors are uniform in r.

Fix an integer j. The degree-j elementary sum in the other **sites** in (1), anchored by \(c_v\), may be restricted to j distinct **columns** with total cost \(o_j(X/L^2)\). The omitted terms have at most \(j-1\) nonzero displacements chosen from \(O(1+K)\) and \(j+2\) distinct actual sites, including both sites of the anchor. The preceding sieve or trivial g estimate applies. In the remaining sum transfer f at all j nonzero displacements to \(g_0=W_{L^D}/\log\) via occupied-rows §2 with \(c_f(n)\) as coefficient, at cost \(O_j(XL^{-4})\) in mean absolute error. The anchor is not touched. For g use g itself for the remaining terms. In the proof below write \(w'=L^D\) or w accordingly; \(D>2\) is fixed sufficiently large for the chosen j.

## 2. The model with an arbitrary true anchor

For \(n\in I_0\) let
\[
 S(n,r)=\frac1L\sum_{\substack{t\ne0\\n+tWr\in I_0}}
     \ \sum_{b=0,2} W_{w'}(n+tWr+b).
\]
Use L in this auxiliary expression only. The column-restricted sum at order j, after the preceding replacement, differs from
\[
 \sum_n c_v(n)S(n,r)^j/j!
\]
by \(o_j(X/L^2)\) uniformly in the **model**. Indeed each reciprocal log can be changed at relative error \(O(1/L)\), the full sum per n before powering is \(O(z^2)\), and powering with repeated columns costs \(O_j((1+K)^{j-1}z^{2j}/L^j)\) per n. We show that for each fixed j,
\[
 \frac{L^2}X\mathbb E_r\sum_n c_v(n)
              |S(n,r)^j-(2\lambda_r)^j|=o(1).                    \tag{2}
\]
This statement is about a model sum around a possibly *true* double hit, not about the concentration of the actual number of other primes in one row.

We first record an upper bound. For squarefree d composed of primes \(>z\), \(d\le X^{1/10}\), and any a,
\[
 \sum_{n\equiv a(d)} c_v(n)
 \ll\frac{X}{d L^2}\prod_{\ell|d}(1-2/\ell)^{-1}.                 \tag{3}
\]
For f, use the two-root Selberg upper sieve in the progression: primes dividing d can be ignored; at the remaining primes the local roots are unchanged. For example take sieve support \(X^{1/40}\) and primes up to \(X^{1/400}\). In the denominator the unrestricted product of the reciprocal survival factors on these primes loses at most half its value on imposing that support, by the first log moment \(\sum_{\ell\le X^{1/400}}2\log\ell/\ell\le (1/200+o(1))L\). The rounded-form error is at most \(X^{6/40+o(1)}\) from the elementary Selberg argument in [batch22 §3](../batch22/uniform-row.md). For g count directly as in §1 with the progression fixed, omitting forbidden-root tests at \(\ell|d\) while keeping their normalizing factors if \(\ell\le w\). The rounding cost \(X^{o(1)}\) is harmless uniformly.

## 3. Averaging the moving local factors

For any fixed positive h expand \(S(n,r)^h\), possibly multiplied by a bounded weight \(u(r)\) of bounded variation on \((R,2R]\), both bounds independent of X. Repeated t costs \(o_h(1)\) per n by the same estimate as in §2. Fix distinct nonzero \(t_1,\dots,t_h\), \(|t_i|\le K+2\), and choices \(b_i\in\{0,2\}\). For each n with \(c_v(n)>0\) we have \(\ell\nmid n(n+2)\) through \(w'\). The overlap \(n+t_iWr\in I_0\) for all i gives an interval J in r. For primes \(\ell\le w'\) put
\[
 \beta_\ell=\frac1{\ell-1}
 \sum_{u\in(\mathbb Z/\ell)^\times}
 \prod_{i=1}^h\frac{\ell}{\ell-1}
       1_{\ell\nmid n+b_i+t_iWu}.
\]
In the prime average of \(1_{r\in J}u(r)\prod_i W_{w'}(n+b_i+t_iWr)\), the product can be replaced by the constant \(\prod_{\ell\le w'}\beta_\ell\), with absolute error \(O_{A,h}(L^{-A})\) for any fixed A. Indeed apply Bonferroni at consecutive orders near \(C_{A,h}\log L\); at primes through z no roots are forbidden in r, and beyond z at most h. The mean factorial width is smaller than any fixed inverse log power since the sum of forbidden proportions is \(O_h(\log z)\); the multiplier is \(O_h(z^{2h})\). All squarefree moduli used are at most \(\exp(O_{A,h}(z^3))=R^{o(1)}\). The multiplicity per modulus is at most \(h^{C_{A,h}\log L+2}=L^{O_{A,h}(1)}\). Classical maximal Bombieri–Vinogradov, with an accordingly larger **fixed** log saving, pays the errors for every n, using reduced classes and subtracting the prime number theorem error on the normalizing mean. For the latter the total reciprocal-class weights are at most \(\prod_{z<\ell\le w'}(1+h/(\ell-1))=z^{O_h(1)}\). Use interval endpoints first, then partial summation. No progression estimate conditional on a twin-prime conjecture was used.

The factors through z give \((W/\phi(W))^h\). Uniformly over the lists,
\[
 \frac{L^2}{X}\sum_n c_v(n)
       \left|\prod_{z<\ell\le w'}\beta_\ell-1\right|=o_h(1).        \tag{4}
\]
Indeed above z there are h distinct forbidden units except at primes dividing a \(t_i\) or
\(\Delta_{ij}=t_j(n+b_i)-t_i(n+b_j)\).
These differences are nonzero and \(O(XL)\); \(t_i\ne t_j\) and \(n>X\). With h roots \(\beta_\ell=1+O_h(\ell^{-2})\), and with fewer roots it lies between that value and \(1+O_h(1/\ell)\). The primes dividing any \(t_i\) contribute only \(1+O_h(1/\log z)\) since \(\log(K+2)=O(z)\). For each other exceptional product consider
\[
 H_{ij}(n)=\prod_{\substack{\ell>z,\ \ell|\Delta_{ij}\\
                    \ell\nmid\prod t_i}}(1+C_h/\ell).
\]
For every fixed positive integer a,
\((L^2/X)\sum c_v(n)(H_{ij}(n)^a-1)=o_{h,a}(1)\).
In its expansion the coefficient at squarefree d is at most \(C_{h,a}^{\omega(d)}/d\). If \(t_j-t_i\) vanishes at one of its primes then either no solution occurs, or \(b_i=b_j\). In the latter case the root condition is simply \(\ell|t_j-t_i\) since \(n+b_i\) is a unit **through the working cutoff**. To avoid using any unit property beyond that cutoff, take the deterministic contribution of **all** primes dividing \(t_j-t_i\) first, at cost \(1+O_h(1/\log z)\), and omit them in the expansion. Now \(d|\Delta_{ij}\) specifies just one class mod d. Up to \(X^{1/10}\) use (3) and sum the resulting \(O_{h,a}(1/\ell^2)\) local costs. Above this the total per n is \(X^{-1/10+o(1)}\) by the divisor bound. This proves the claim. Hölder for the finite measure \(c_v(n)L^2/X\) (with bounded total mass, **not assumed bounded below**) applies to the product of the \(H_{ij}\); e.g. bound the product minus one by a telescoping sum containing a factor \(H_{ij}-1\) in each term. This proves (4).

## 4. Return to the empty-row probability

For bounded u as in §3, sum over the lists. Since \((1+K)W/(L\phi(W))=O(1)\), the error in (4) stays \(o_h(1)\) after normalization. At fixed n,r the number of possible other columns is \(Y+O(1)\), each with two signs. Thus
\[
 \frac{L^2}X\mathbb E_r u(r)\sum_n c_v(n)
          [S(n,r)^h-(2\lambda_r)^h]=o_h(1).
\]
In particular use \(h=2j,u=1\) and \(h=j,u=(2\lambda_r)^j\) to get a vanishing weighted mean square for (2); Cauchy–Schwarz proves (2). The argument does not require that an arbitrary unknown sign on r have bounded variation: that sign was needed only for the earlier transfer, not for this mean square.

Use the alternating Bonferroni bounds for the product in (1) at two consecutive **fixed** orders. Each transferred order j contributes \(C_v(2\lambda_r)^j/j!+o(X/L^2)\) in mean absolute error, including order zero without any transfer. Because \(\lambda_r\) is uniformly bounded, the gap between successive truncations, divided by \(X/L^2\), is bounded in the limit by \(O(C^j/j!)\) for an absolute C. Let j grow only after the limit in X. This gives
\[
 \mathbb E_r |T_v-N_v-C_v e^{-2\lambda_r}|=o(X/L^2).
\]
Subtract the two formulas for (2) of occupied-rows. In contrast, a truncation for the unanchored N at saturation has mass scale \(X/(L\log z)\), not \(X/L^2\). This is why the same successive limits do not settle ND.
