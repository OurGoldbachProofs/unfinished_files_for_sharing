# R51b · Power-size common multipliers of growing harmonic mass

**Paper implication.** The inputs are the arbitrary-mask estimate [R50 ordinary §2 (2)](../../round50/lead/ordinary.md) with its linear precision scaling, extended to the range of [R51a](factor-range.md) by the growing-slot argument, and the two-axis [R49 near-half (1)](../../round49/correlation/near-half.md). For the original R50 range no wider operator estimate is needed. This note specifies the precise inputs to avoid relying on the single-prime *conclusion* of R50 for a two-prime test. The proof of either analytic input and their external assumptions is separate. In particular the absolute-mask input is an extension via [R49](../../round49/repository/tensor-rows.md) of [Hughes v1](https://arxiv.org/html/2612.15815v1), not the stated theorem of that source.

## 1. Conclusion

Fix \(0<c<1/2,\ 0<\rho<1/2,\ \beta>0\). Put \(L=\log Z,\ \ell=\log L,\ H=ZL^{-\beta}\). There is a set of odd squarefree common multipliers a with
\[
        Z^c<a<Z^{1-c},\qquad
        \sum_a\frac1a\gg L^\rho,\qquad
        \Omega(a)=\rho\ell+O(\sqrt\ell).                           \tag{1}
\]
Each a has a unique factorization \(a=er\) with r a true power-size prime and
\[
           \exp(L^\rho/2)<e\le\exp(L^\rho).
\]
Here uniqueness concerns factorizations of this form. For each a and **each** \(h=\pm2\) there are
\[
       \gg H/(aL^2)\quad\text{primes }y\nmid a,\quad
       Z^c<y<Z^{1-c},\qquad ay,\ ay+h\in(Z,Z+H),\qquad ay+h\in\mathbb P.
                                                                         \tag{2}
\]
The represented inputs ay can be chosen distinct across all the multipliers for each sign. Thus there are \(\gg H L^{\rho-2}\) different inputs of each sign. Moreover by pigeonhole there is **one** integer \(k=\rho\ell+O(\sqrt\ell)\) for which restriction to \(\Omega(a)=k\) retains \(\gg L^\rho/\sqrt\ell\) in (1) and hence \(\gg H L^{\rho-2}/\sqrt\ell\) inputs per sign. This k may depend on Z. Constants can depend on the fixed parameters.

This strengthens the harmonic mass in [R49 harmonic](../../round49/lead/harmonic.md) by allowing ordinary small factors e and more prime divisors. It does **not** retain a fixed number of factors or the old lower cutoff on every prime factor. The varying partners for the two signs are necessarily different modulo 3. The count is not of twin primes.

## 2. Ordinary rows and simultaneous rectangles

Take \(\tau\in(0,.04]\) with \(1/2-2\tau>c\), an integer \(R_0\ge5\) large enough as in §3, and set
\[
 W=\prod_{p\le R_0}p,\qquad S_W=\frac W{\varphi(W)}\prod_{p>R_0}
       \left(1-\frac1{(p-1)^2}\right),\qquad
 G(e)=\prod_{\substack{p\mid e\\p>2}}\frac{p-1}{p-2}.
\]
Use \(x=Z+H/4,\ x_*=Z+H/3,\ \Delta=L^{-\beta}/100\). Let \(D<e\le2D\) be a dyadic block contained in the range in §1. Partition the block into groups \(C<e\le C(1+\Delta)\), cutting the last one short if needed. Use the same P mesh for **all** groups:
\[
    P=x_*^{1/2-2\tau}(1+\Delta)^j,\quad j\ge0,\qquad
       (1+\Delta)P\le x_*^{1/2-\tau}.
\]
Its size \(M\asymp_\tau L/\Delta\). At each group and P set \(Q=x_* /(CP)\); take p and q independent uniform primes from
\[
 (P,P(1+\Delta)],\quad (Q,Q(1+\Delta)],\qquad
          p\equiv u,\ q\equiv v\bmod W,\qquad u,v\in\{-1,1\}.
\]
Restrict to \(e\equiv1\bmod W\). For all these tuples \(x<epq-2uv\le2x\), and both epq and its two shifts are in the interval of (2). We claim that except for \(o(D)\) such e, simultaneously at **all** P and all four class pairs,
\[
             z_{uv}(e,P)=\frac{L}{S_WG(e)}
                         \Pr_{p,q}(epq-2uv\text{ prime})=1+o(1).    \tag{3}
\]
Uniformity here and below is over the displayed dyadic blocks. It suffices to show that the fraction failing any fixed accuracy tends to zero.

Here is the complete precision requirement. For each fixed \(T\) sufficiently large, take a cutoff \(z_T=L^T\), allowing a residual integer \(b\le L^{\lambda T}\) with some fixed \(\lambda>0\). For the colored prime factors of \(e/b\) in [R51a](factor-range.md) we require (2) of R50 ordinary with error \(\ll_T x L^{-900T/(2M_0)}\), where \(M_0\) is the fixed threshold constant in that estimate and \(\lambda=1/(2M_0)\) suffices. Indeed one takes the precision multiplier \(T/(2M_0)\), using \(L^T>(\log x)^{T/2}\), and \(w=(\log x)^{B_0T/(2M_0)}\). The logarithmic starts and their multiples are unchanged; there is strict slack in the allowed upper exponent since the last band ends at most at \((2D)^2\). The required extension in §1 is only for these k, band endpoints and increasing heights. The same reasoning works with any fixed positive linear slope for the precision, taking \(\lambda\) smaller if necessary.

For fixed T and a fixed group, P, class pair and b, use \(\nu=2uv\) and \(\gamma(n)\) the indicator of integers \(n=bpq\) in those two cells. There is no multiplicity since the two scales are disjoint. The product weight on \(e/b\) masks the allowed e and supplies the conjugate phase of each discrepancy. Thus we bound the sum of the **absolute** errors in the weighted prime count against its model. Apply (4) of [R50b](../../round50/correlation/ordinary-labels.md) with the costs of R51a. For one group and P this gives, over all T-acceptable e in that group, an upper bound
\[
                         \ll_T x L^{2.21-899\lambda T}.
\]
The costs being averaged over colors here must be independent of the coloring: the model cutoff w and the p,q cells are fixed throughout. The number of groups is \(O(L^\beta)\), and the P count is \(O(L^{1+\beta})\). Each rectangle has
\(\asymp_{W,\tau} (Z/D)L^{-2-2\beta}\) tuples by PNT in fixed progressions, including at the moving endpoints. Since \(G(e)\ge1\), division by this tuple count and by D bounds the average of the maximal absolute *model discrepancy* by
\[
                         O_T(L^{5.21+4\beta-899\lambda T}).
\]
Proper powers of the outputs are negligible even per row and cell, since there are \(O(\sqrt Z\log Z)\) possible proper powers and each output determines p,q. Choose the starting fixed T large enough to force decay. The [finite-cover argument](../../round50/correlation/finite-cover.md) and R51a then give vanishing exceptional proportion, provided the models yield the same normalized answer for every T. The argument first fixes a finite set of T's, then takes the height limit, and only then lets the uncovered fraction tend to zero.

To verify the model, at fixed e,p the W primes and all divisors of e are automatically avoided by \(epq-2uv\), and \(p>w\). At other primes \(\le w\) one reduced q class is removed. Bonferroni at two adjacent orders around \(100\ell\), and prime BV at both q endpoints with the fixed progression modulo W, give conditional mean
\[
 \frac W{\varphi(W)}
 \prod_{\substack{R_0<r\le w\\r\nmid e}}\left(1-\frac1{(r-1)^2}\right)
 \prod_{\substack{r\mid e\\R_0<r\le w}}\frac r{r-1}
                  = S_WG(e)\left(1+O(L/w)\right)
\]
up to \(o(1)\) additive error, with r prime. Indeed each modulus occurs once per truncation and is \(Z^{o(1)}\), the r-reciprocal sum in the factorial tail is \(O(\log\ell)\), and \(\sum_{r\mid e,r>w}1/r\ll L/w\). The same formula works for every e with the required residue; **no** approximation \(G(e)=1+o(1)\) is made. Replacing actual prime logarithms by L costs a relative \(o(1)\). This proves (3).

## 3. Price, direction, and mass

Use [R49 near-half §1](../../round49/correlation/near-half.md) with \(N=P,\ M'=Q,\ X=PQ=x_*/C\) and multiplier e. For arbitrary subsets of relative sizes a′ and b′ in the two cells the restricted score, with full denominators in (3), is at most
\[
             \kappa\left(a'b'+1/(R_0-2)\right)+o(1),
                   \qquad \kappa=2/(1/2+.05\tau)<4 .                \tag{4}
\]
To justify this use without the additional hypothesis in that note's §3, divide (1) there by \(G(e)\), which is at least one. The projected low-character term is then the same as in [R43 one-change §2](../../round43/lead/one-change.md): all W factors are present since e is a unit modulo W, and excluded conductors sharing e only delete terms in the upper bounds by sums of squares. For each permitted conductor the phase involving e is a unit, and on the complete W part the resulting multiplier is \(S_W/S\) since \(epq-2uv\equiv-uv\bmod W\). The remaining Bessel error is unchanged: on each axis fixed log-power cell widths allow arbitrary fixed log savings in off-diagonal prime character sums, and the omitted partial W factors at \(f>T_{\rm char}/W\) cost \(O_W(f^{-1/2})\) per primitive character before Cauchy. Thus the calculation gives (4) uniformly. As in R49 harmonic §3 any sequence of P has a subsequence with \(\log P/\log X\to1/2-t\), \(t\in[\tau,2\tau]\); the price at t is no larger than the one displayed. Also \(e=X^{o(1)}\) uniformly.

In each dyad retain squarefree e with \(e\equiv1\bmod W\) satisfying (3) and \(|\Omega(e)-\rho\ell|\le C_1\sqrt\ell\). There are \(\gg_W D\) such rows with \(C_1\) sufficiently large depending on W. Indeed the number in the progression divisible by a square \(r^2\), r prime, is at most
\((D/W)\sum_{r>R_0}1/r^2+O(\sqrt{2D})\) in total. The distinct prime count up to \(D^{.05}\) on **all** e has mean \(\log\log D+O(1)=\rho\ell+O(1)\) and variance \(O(\ell)\) by the elementary one- and two-prime divisibility calculation (each product \(\le D^{.1}\)); the remaining at most twenty factors cause bounded error. Chebyshev with large \(C_1\) therefore suffices even after imposing the progression and squarefreeness.

For each retained e and P use (3)–(4) with counts normalized by \(S_WG(e)\) and color each p or q vertex by the larger of its two degrees. If in each of the four vertex cells at most a fraction \(\lambda_0\) had both normalized degrees at least \(\lambda_0\), each rectangle's two correct fractions would have product at least
\[
        1/\kappa-2\lambda_0/\kappa-2\lambda_0-3/(R_0-2)-o(1)>1/4
\]
for \(R_0\) large and \(\lambda_0\) small (depending only on \(\tau\)). This follows by charging the mixed vertices using (4) against the whole opposite cell and the other wrong-color vertices by their small degree, as in R49 harmonic §3. Multiplying the four inequalities is impossible since each vertex-cell fraction appears once and its complement once. Choose **one** successful vertex cell for this \((e,P)\), either the p or q side and one class. Each mixed vertex r in that cell gives \(a=er\); its two degrees imply (2) because \(G(e)\ge1\), and its size and its partners' sizes have strict power slack. Whichever side was chosen, the harmonic mass is
\[
                  \sum_r 1/(er)\gg \Delta/(e L).
\]

Use disjoint dyads \(D<e\le2D\) contained in the stated e range; there are \(\asymp L^\rho\) of them. For a given e the P cells are disjoint and the Q cells are disjoint in reverse order; the two scales never meet. The sole large prime of a recovers r and e, and their values recover P, so no multiplier is charged twice. Summing first in P gives \(\gg 1/e\), then in retained e gives \(\gg1\) per dyad. This proves (1). An input ay has exactly two power-size prime factors; the smaller and larger recover p and q and then e. Since we chose only one side for \((e,P)\), there is no duplication in the count of inputs. No part of this argument forces a particular side to succeed in an individual rectangle.
