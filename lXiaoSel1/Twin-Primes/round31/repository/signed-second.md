# R31 · One signed rough-divisor test instead of a distribution hypothesis

**Paper reduction on actual neighbouring integers.** The inequality below uses ordinary Bombieri–Vinogradov and the large sieve, not Elliott–Halberstam (EH). The required lower bound on its one remaining signed test is **open**. It concerns a genuine arithmetic sequence, not the existence or statistical performance of a log-partition model.

## 1. Statement

Use the notation of [R30](../../round30/repository/eh-transfer.md): \(h=\pm2\), \(V\ge0\) a fixed smooth weight of integral one supported in \((1,2)\), \(L=\log X,\ H=\mathfrak S X/L^2,\ I_h=\int V(u/X)\,du/\log(u+h)\). Let P denote primes, \(b_0=[P,P]\), \(I=(a,b]=(.144,.272]\), F the four-factor event with exactly three prime exponents in I and the last above b, and \(J_h=H^{-1}\sum_m V(m/X)P(m+h)F(m)\). Thus \(J_{-2}+J_2=PF+o(1)\), and \(f=m(F)\in(.10639,.10642)\). In particular F does **not** denote semiprimes here.

Fix \(0<\epsilon\le.001\), and define
\[
 K(z)=\frac z\epsilon\int_\epsilon^{2\epsilon}(z-r)_+\,dr,\qquad
 \kappa=174/24=7.25,\qquad
 W(x,y,z)=\frac{1_{x,y,z\in I,\ v=1-x-y-z>b}}{6xyzv^2}
\]
with W zero off the indicated region. One has \(0\le W\le174\): minimise the concave \(\log(xyzv^2)\) at the vertices; up to permutation the triples are \((a,a,a),(a,a,b),(a,b,b),(1-3b,b,b)\). For a list D of prime exponents write \(\sum_{A\subseteq_o D,\#A=j}\) for all **ordered** choices of j distinct indices, and \(x_A=\prod_{i\in A}x_i\), including one empty choice of weight 1. Use the bounded label price
\[
 \Psi(D)=\kappa\sum_{j=0}^3(j+1)!\!
                 \sum_{A\subseteq_oD,\#A=j}x_A
       -\sum_{A\subseteq_oD,\#A=3}x_A W(A).                             \tag{1}
\]
On lists of total at most one, \(|\Psi|\le33\kappa+174\), since the ordered products sum to at most the j-th power of the total.

For a fixed small \(\sigma>0\), \(w=X^\sigma\), define
\[
\begin{split}
 \mathcal D_{h,\sigma}(X)={1\over H}
 \sum_{\substack{X^{.49}<d<X^{1-\epsilon}\\ P^-(d)>w\\
              \#\{p\mid d:p>X^{.001}\}\le40}}
   \mu(d)\,\Psi(D_d)K(1-\log_X d)
   \left(\sum_{\substack{m:\ d\mid m\\P^-(m)>w}}
              V(m/X)P(m+h)
       -{ I_h\over\varphi(d)}\prod_{2<p\le w}(1-1/(p-1))\right).
                                                                    \tag{2}
\end{split}
\]
Here \(D_d\) consists of \(\log_Xp\) over \(p\mid d\); \(\mu(d)\) is Möbius. The cap of 40 concerns **only** the exponents above .001. The other factors are unrestricted above the presieve. The bracket is not absolutised. There is no hypothesis on individual d or on unrelated progressions.

Then, for either fixed sign,
\[
 \liminf_{\sigma\downarrow0}\ \liminf_{X\to\infty}
     \big\{J_h+\kappa b_0-\mathcal D_{h,\sigma}(X)\big\}
       \ \ge\ 2f-1823\epsilon-.00001 .                              \tag{3}
\]
The lower endpoint .49 in (2) can be replaced by any fixed exponent below \(1/2\) and above zero. For example, choose \(\epsilon=.00005\). If the two-sign **average** of (2) has iterated liminf at least \(-.03\), then
\[
                  \liminf (PF+14.5b_0)>.183 .                      \tag{4}
\]
If \(b_0\to0\), this exceeds the PF threshold .18. By itself (4) does not imply twin primes. Together with \(\limsup ZZ\ge3.53\) at the same V, [batch 05](../../community/batch05/arithmetic-targets.md) would give them. The signed hypothesis and this ZZ condition are not established. The threshold may also be applied along a common unbounded subsequence, taking the same subsequence in all the measurements.

## 2. A uniform upper measure on genuine prime rows

Keep squarefree \(m\) with \(P^-(m)>w\), weighted by \(V(m/X)P(m+h)/H\). Regard the exponents as an unordered partition of total \(1+O(1/L)\). At fixed \(\sigma\) these measures have bounded mass and every subsequential limit \(\nu\) satisfies
\[
                    0\le\nu\le4\mu_{\sigma,1}.                     \tag{5}
\]
Here \(\mu_{\sigma,\rho}\) is the ordinary measure at sum \(\rho\) in [R30 §1](../../round30/repository/parity-split.md), with density \(1/(k!\prod u_i)\) eliminating the last coordinate. The constant in (5) does not grow with the number of prime factors. We include the proof because applying a separate two-prime sieve after freezing all but one of many factors would not give this uniformity.

Take the ordinary input sieve sequence on m restricted by fixed independent exponent intervals on k labelled prime factors, all above \(\sigma\), with V. Denote its ordinary weighted sum by M. For \(D=X^{1/2-\delta}\) with fixed \(\delta>0\), the summed absolute discrepancies of the input in the classes \(-h\bmod d\), odd squarefree \(d\le D\), from \(M/\varphi(d)\) are \(O_A(X/L^A)\) for every fixed A. For \(k=1\) this is ordinary prime Bombieri–Vinogradov. For \(k\ge2\) group a prime and the other product into dyadic axes \(M_1,M_2\gg X^\sigma,\ M_1 M_2\asymp X\), bounded coefficients at fixed k. Repetitions may be included here. Separate V by Mellin inversion; the tail \(|t|>L^B\) costs arbitrarily many logarithms by rapid decay, since the unweighted counts in each progression are \(O_k(X/d+1)\). The remaining twists cost polynomial logarithms only in applying Siegel–Walfisz.

Indeed character orthogonality about the coprime mean gives nonprincipal characters of primitive conductor r with \(d=rq\). Keep the restrictions of coprimality to q on both axes. For \(r\le L^C\), Siegel–Walfisz on the prime axis with partial summation saves any prescribed logarithmic power; the omitted primes dividing q cost \(O_\sigma(1)\) there. For \(r\asymp R>L^C\), Cauchy–Schwarz and the primitive multiplicative large sieve, at each fixed q, give the bound
\[
 {O(L^{O(1)})\over\varphi(q)R}
   \sqrt{X(M_1+R^2)(M_2+R^2)}
 \ll {L^{O(1)}\over\varphi(q)}
  \left({X\over R}+\sqrt{X(M_1+M_2)}+\sqrt X\,R\right).
\]
The absolute values allow dropping the conductor restrictions after separating the two axes. This sums suitably by choosing C large, since \(R\ll D,\ \sum_{q\le D}1/\varphi(q)\ll L\). Replacing the coprime mean by the full mean costs \(O_\sigma(X L X^{-\sigma})\) summed over d, by charging each prime dividing m. This proves the stated discrepancy, including after division by the ordering factorial and linear combination of fixed boxes. Large square repeats in the terminal count alone are negligible. The ordinary asymptotic is \(M\sim (X/L)\) times the corresponding ordinary box mass when positive, by the prime number theorem as in batch 05.

For clarity, transfer this input to the rough factorisations of \(m+h\) at a **separate** cutoff \(X^\tau\) by [R30 transfer §§2–3](../../round30/repository/eh-transfer.md), with \(I_h\) replaced by M, selection budget \(2r<1/2-\delta\), and the above discrepancy in place of its assumption (D). All block and small-factor estimates there only require the fixed slack in the selection budget; they do not need that budget close to one. Oddness of \(m+h\) is automatic. Repeated large factors of \(m+h\) are negligible as input multiplicity is bounded. The limit projections are the ordinary ones times the input box mass, with relative errors \(O_A(\tau^A)\). Evaluate \(S_r^2\) of [R30 §2](../../round30/repository/parity-split.md) on this output: its ordinary mean tends to r, and the absolute expansion costs \(O(\tau^{-4})\), so the projection error vanishes as \(\tau\to0\). On primes its value is \(r^2\). The resulting upper is the ordinary input mass divided by r. Let \(\delta\downarrow0,\ r\uparrow1/4\). Applying to all boxes, with narrow open enlargements first, gives (5) by regularity. The empty-total bound follows by summing over the finitely many k. Every later limiting argument first keeps \(\sigma\) fixed.

Write \(\delta\nu=\nu-\mu_{\sigma,1}\), so \(|\delta\nu|\le3\mu_{\sigma,1}\). For prefix \(A=(x_1,\ldots,x_j)\), \(\rho=1-\sum A\), disintegrate as in R30 against \(\prod dx_i/x_i\) and use \(\delta_A\) for the signed remainder measure, dominated in absolute value by \(3\mu_{\sigma,\rho}\). Let \(h_j(A)\) denote the **relative** signed density on the complete \(j+1\) part configuration with last part \(\rho\); equivalently \(h_j=\rho\delta_A(\{(\rho)\})\). These functions are symmetric in all \(j+1\) parts, with \(-1\le h_j\le3\). For \(j=0\), \(h_0\) is the limiting \(b_0-1\). The notation for the signed densities is unrelated to the fixed integer shift h.

## 3. One quadratic kernel recovers two adjacent lengths

For a residual partition U with sum \(\rho\), use the exact selection polynomial
\[
  C(U)=\sum_{T\subseteq U}(-1)^{\#T}K(\rho-\textstyle\sum T),
       \qquad C(\varnothing)=0.
\]
Put \(Q(z)=z\epsilon^{-1}\int_\epsilon^{2\epsilon}(r-z)_+\,dr\) for \(z\ge0\). Since \(K(z)=z^2-1.5\epsilon z+Q(z)\), finite differences of a quadratic give
\[
 C(U)=(\rho^2-1.5\epsilon\rho)\,1_{\#U=1}
          +2u_1u_2\,1_{\#U=2}
          +(-1)^{\#U}E(U),\qquad
 E(U)=\sum_{T\subseteq U}(-1)^{\#T}Q(\textstyle\sum T).              \tag{6}
\]
This replaces two reflected first-degree tests by one second-degree test and leaves a small-factor error which can be paid without any arithmetic projection assumption.

Here are uniform ordinary bounds for that error, writing \(\mathcal N_\sigma\) for the free-list measure with atom one on the empty list and density \(\prod du_i/u_i\) divided by the length factorial:
\[
 \begin{split}
  \int|E|\,d\mu_{\sigma,\rho}&\le 2\sqrt{10}\,\epsilon+o(1)
                    &&(\rho\ge7\epsilon),\\
  \int_{\sum U\le7\epsilon}|E|\,d\mathcal N_\sigma
                    &\le65\epsilon^2+o(1).                          \tag{7}
 \end{split}
\]
In this proof \(o(1)\) is for \(\sigma\downarrow0\) at fixed \(\epsilon\). Indeed \(Q(0)=0\), \(Q,Q'\) vanish at \(2\epsilon\), and \(Q''=-2\) on \((0,\epsilon)\), \(Q''=3z/\epsilon-4\) on \((\epsilon,2\epsilon)\); hence \(\|Q''\|_2^2=5\epsilon\). By two integrations \(E=\int_0^{2\epsilon}Q''(r)S_r\,dr\), with \(S_r\) as in R30. Appending a part u gives \(\Delta_u E\). On any ordinary residual of total at least \(5\epsilon\),
\[
                   \|\Delta_u E\|_2\le u(\sqrt{5\epsilon}+o(1)).
\]
To see uniformity, the limiting Gram profile of E in [R30 (2)](../../round30/repository/parity-split.md) is \(-Q'(x)\) on the positive half-line. Translation to the left by u costs at most \(u\|Q''\|_2\). The translating difference of the coefficient \(Q''\), extended by zero, has \(L^1\) norm \(O(u)\) by bounded variation, so the uniform Gram error in the squared norm is \(o(u^2)\).

In the first integral of (7) E vanishes if there is no part below \(2\epsilon\). Mark the least such u, use mass \(\le1/u\) of the remaining u-rough partition by Buchstab, and integrate \(u\sqrt{5\epsilon}/\sqrt u\) against \(du/u\). For the free-list integral the remaining rough list has mass \(\le7\epsilon/u\) including the empty list: the density is zero below u and at most \(1/u\) above u. Append a unique part of size \(15\epsilon-\sum U'\ge8\epsilon\) to this remaining list \(U'\), invisible to the small test; the fixed-total measure pays its reciprocal at least \(1/(15\epsilon)\). Thus the squared integral of \(\Delta_u E\) over these lists is at most \(15\epsilon u^2(5\epsilon+o(1))\). Cauchy–Schwarz and integration against \(du/u\) give \(2\sqrt{7\cdot15\cdot5\cdot2}\,\epsilon^2+o(1)\), proving (7).

## 4. Telescoping with a nonnegative five-factor remainder

Write \(M_j=\int h_j(A)\,dA\) with **Lebesgue** measure on the j labels and all \(j+1\) parts \(\ge\sigma\); \(M_0=h_0\). Define
\[
 U_j(\phi)=\int \phi(A)\int C(U)\,d\delta_A(U)\,dA,\qquad U_j=U_j(1).
\]
Terms with an empty residual can be ignored because \(C(\varnothing)=0\). By (6) the singleton terms give \((\rho-1.5\epsilon)h_j(A)\), and the pair terms give \(\int_\sigma^{\rho-\sigma}h_{j+1}(A,t)\,dt\) with zero for an empty range. The pair factor 2 cancels the unordered factorial. Symmetry gives \(\int\rho h_j\,dA=M_j/(j+1)\), since the sum of the \(j+1\) parts is one. For \(0\le j\le3\),
\[
 \left|U_j-\frac{M_j}{j+1}-M_{j+1}\right|
       \le\frac{25\epsilon}{j!}+o(1).                              \tag{8}
\]
Indeed the domain has volume \(\le1/j!\) and for \(j\ge1\) the volume density in \(\rho\) is bounded by \(1/(j-1)!\). By (5) and (7) the error is at most \(3(1.5+2\sqrt{10}+65j\epsilon)\epsilon/j!+o(1)\), including the singleton correction. For the W test only totals \(\rho>b\) occur, so \(\int W\,dA\le f/b\) and
\[
 \left|U_3(W)-(J_h-f)-\int W(A)h_4(A,t)\,dA\,dt\right|
           \le10\epsilon+o(1).                                    \tag{9}
\]
In (8)–(9) integer quantities mean their chosen subsequential limits. The factor \(1/6\) in W accounts for the three permuted marks, while the additional reciprocal \(\rho^{-1}\) converts the singleton contribution into the true four-factor density. Boundary planes have zero mass by (5).

Now \(h_4+1\ge0\) is the **actual five-factor density relative to the ordinary one**. Thus
\[
 \int W h_4\,dA\,dt\le174(M_4+1/24)-f+o(1).
\]
Here the ordinary ordered simplex for the four labels has volume at most \(1/24\); the integral of W over those labels is \(\int W(A)(\rho-2\sigma)dA=f+o(1)\) since \(t\in[\sigma,\rho-\sigma]\). Consequently
\[
 J_h \ge 2f+U_3(W)-174(M_4+1/24)-10\epsilon-o(1).
\]
On summing (8) with alternating factorials the three middle lengths cancel:
\[
 \left|24M_4-(b_0-1)+U_0-2U_1+6U_2-24U_3\right|
       \le 250\epsilon+o(1).
\]
Combining these gives
\[
 J_h+\kappa b_0
 \ \ge\ 2f+U_3(W)+\kappa(U_0-2U_1+6U_2-24U_3)-1823\epsilon-o(1).    \tag{10}
\]
This is a one-sided use of positivity, **not** an assumption that the signed defects have a fixed sign.

In each \(U_j\) convert the Lebesgue integral to the ordered selection measure by paying \(x_A\). The remaining subset in C is disjoint from A. If D is the union of all selected indices, its K argument is \(1-\sum D\) regardless of which marks were distinguished. **The sign changes**: the residual subset contributes \((-1)^{\#D-j}\), not \((-1)^{\#D}\). Thus the signed sum on the right of (10) is the integral against \(\delta\nu\) of
\[
     \sum_{D\subseteq U}(-1)^{\#D}K(1-\textstyle\sum D)\,\Psi(D),
\]
with the price (1), including this sign change.

## 5. The large-label tail and actual modulus restriction

Here are the details of the truncation; one cannot simply majorise all \(2^{1/\sigma}\) subsets. At each fixed mark list A let \(\alpha=.001\), and \(k_A=\#\{x\in A:x>\alpha\}\). Overbudget means that at least \(M=41-k_A\ge38\) indices above \(\alpha\) were additionally selected in C. Möbius inversion over these large indices gives the exact overbudget contribution at residual U:
\[
   \sum_{\substack{B\subseteq U_{>\alpha}\\ l=\#B\ge M}}
          (-1)^{l-M}{l-1\choose M-1}(-1)^l C(U\setminus B).         \tag{11}
\]
Indeed \(1_{k\ge M}=\sum_{l=M}^k {k\choose l}(-1)^{l-M}{l-1\choose M-1}\), by binomial inversion. For a selected subset containing B, the remaining K argument after extraction is computed with total \(\rho-\sum B\), exactly the total of \(U\setminus B\). This keeps **all** smaller-factor cancellations inside C.

By (6)–(7), if \(\rho'\ge7\epsilon\) the ordinary integral of \(|C|\) at this total is bounded by \(2\rho'+2\sqrt{10}\epsilon+o(1)<3\). For \(0\le\rho'\le7\epsilon\) its integral against the free-list measure is at most
\[
     (1.5\cdot49+65)\epsilon^2+o(1)<.001.
\]
For the latter bound the singleton and pair terms integrate to at most \((49+1.5\cdot7)\epsilon^2\) together, and the empty atom contributes zero. For \(l\) free labels above \(\alpha\), of total at most one, ordinary mass is at most \(7^l/l!\) since \(\log(1/\alpha)<7\). Its density in their sum is at most \(\alpha^{-1}7^{l-1}/l!\), by eliminating the last label. Handling the two \(\rho'\) ranges separately shows that the absolute ordinary integral after the l labels are extracted is at most \(4\cdot 7^l/l!\), uniformly in A.

Thus (11) has absolute ordinary integral at most
\[
        4\sum_{l\ge M}{l\choose M}\frac{7^l}{l!}
          =4e^7\frac{7^M}{M!}\le4\cdot1100\,\frac{7^{38}}{38!}.
\]
Using (5), \(\int dA\le1,\ W\le174\), and summing with coefficients bounded in total by \(33\kappa+174\), the overall cost in (10) is less than .00001. This estimate is independent of the number of smaller labels permitted as \(\sigma\to0\).

Finally identify the truncated signed sum with (2). At fixed \(\sigma\) every selection is a squarefree divisor, with \((-1)^{\#D}=\mu(d)\); use \(K(1-\log_Xd)\) from the outset in the arithmetic test. The dependence on the total \(\log_Xm\) disappears in the weak limit, and the bounded tests are continuous except on null planes by (5). A full selection has zero K weight. The ordinary comparison with the subtracted main term in (2) is exactly [R30 transfer §3](../../round30/repository/eh-transfer.md) applied **only to the main term**, not to prime discrepancies. The residual interval is at least \(\epsilon\), the absolute selected-list mass is \(O(1/\sigma)\) and the coefficient is bounded, so the difference is \(o(1)\) as \(\sigma\downarrow0\).

For d through \(X^{.49}\) alone the signed discrepancy vanishes in this double limit by ordinary prime Bombieri–Vinogradov. Indeed use the R30 §2 Bonferroni blocks with cost \(X^{O(\sqrt{\sigma})}\), inside a fixed level below \(1/2\). The two signs of the bounded divisor coefficient can be treated separately; the superpolynomial relative error in \(\sigma\) beats the total \(O(\sigma^{-2})\). This justifies dropping that part even with the large-label cap. All repeated-factor corrections vanish at fixed cutoff. Taking subsequences realising the inner liminf and then sending \(\sigma\) to zero proves (3). [signed_second.py](signed_second.py) checks the directed numerical inequalities.

**Interpretation.** The signed remainder is not asserted small merely because its support has been restricted. A cancellation theorem for this specific weighted large-divisor sum on the real shifted-prime row would suffice for (4); the full absolute-error input of R30 is one much stronger option. The four-factor and five-factor identities in §4 explain why such a theorem still tests parity-sensitive information.
