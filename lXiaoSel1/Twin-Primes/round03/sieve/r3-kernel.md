# R3: a locally centered two-prime kernel, with the logarithm accounted for

RIGOROUS_PARTIAL_RESULT / BLOCKED_REDUCTION. Paper derivation for independent review. The off-diagonal excess (K) below remains open. There is no unproved RCI or twin-prime input in the diagonal, cross-term or absolute-order estimates.

## 1. A concrete statement and fixed parameters

Use [R2 notation](../../round02/sieve/r2-bfi.md): \(I=(X,2X]\), \(L=\log X\), \(a=.175=7/40\), \(S=2\prod_{p>2}(1-(p-1)^{-2})\), \(M_0=X/L,\ t=S/L,\ H=tM_0\). Let \(E_k=\{m\in I:P^-(m)>X^a,\Omega(m)=k\}\), \(E=E_2\cup E_3\), \(B=N(E_1)\). Throughout this note \(\Lambda\) is von Mangoldt. Define
\[
 w=L^{10},\quad W=\prod_{p\le w}p,\quad
 \Lambda_w(n)=\frac W{\varphi(W)}1_{(n,W)=1},\quad
 S_w=2\prod_{2<p\le w}(1-(p-1)^{-2})=S+O(1/w).
\]
The primorial is notation only, not an AP modulus for a distribution theorem.

Use disjoint dyadic blocks \(Q<q\le2Q\), \(Q\) a power of two. Write \(Y=X/Q\) and
\[
 {\cal H}(q)=\{h\ {\rm prime}:X^a<h\le X^{.49},\ X<qh\le2X\},\qquad
 T(q)=|{\cal H}(q)|,\quad D_Q=\sum_{q\sim Q}T(q)^2.
\]
Only blocks with \(X^{.51}/2\le Q\le2X^{.825}\) need consideration. For these, \(Y\gg X^a\) and \(h\in(Y/2,2Y]\). Use \(\sigma=1/3200\), \({\cal R}=\{q\sim Q:P^-(q)>X^\sigma\}\), and for any collection of rows \(\mathcal U\) put
\[
 K(\mathcal U)=\sum_{q\in\mathcal U}\sum_{\substack{h,h'\in{\cal H}(q)\\h\ne h'}}\Lambda(qh+2)\Lambda(qh'+2)
\]
with ordered pairs. The **single missing upper bound**, required on all nonempty blocks of an unbounded common sequence of scales, is
\[
 \boxed{K({\cal R})\le \frac{S^2e^{-\gamma}}{\sigma L}D_Q
                    + .00008\,\frac{QY^2}{L^3}.}\tag{K}
\]
If proved this implies \(p(E)<1.22t\) and hence \(B>.01869H\) on those scales, for large \(X\). It is an estimate of an **excess over the correct local main term**, not a bound of order \(O(QY^2/L^3)\) alone. We prove that order unconditionally, but not with the coefficient in (K).

## 2. Label choice avoids an inadmissible distribution range

Rotate the marked label: \(h\) is a small prime divisor, not necessarily the least; the external row \(q=m/h\) is a prime or a two-prime product. For \(E_3\), a prime factor at most \(X^{.49}\) must exist since \(3\cdot.49>1\). For \(E_2\), only its balanced edge with both factors above \(X^{.49}\) is missed. Put
\[
 \alpha(q)=\frac{1_{P^-(q)>X^a,\,\Omega(q)\in\{1,2\}}}
 {1+\#\{p\le X^{.49}:p\mid q,\ p\ {\rm prime}\}}.
\]
For squarefree \(m\) with \(r\ge1\) prime factors at most \(X^{.49}\), each of its \(r\) labels has weight \(1/r\). Repeated prime factors in the rough set cost \(O(X^{1-a})\) integers by summing \(2X/r^2\) over \(r>X^a\); the possible error even weighted by \(O(L)\) is \(o(X/L)\). Thus no row weight depends on \(h\), and the enlarged rows do not have to satisfy any ordering constraint. This rotation is essential: leaving \(q\) the least factor can make the AP modulus \(h\) exceed \(X^{1/2}\).

Let \(A_q=\sum_{h\in{\cal H}(q)}\Lambda(qh+2)\), \(M_q=\sum_{h\in{\cal H}(q)}\Lambda_w(qh+2)\). For the actual row weights, \(P^-(q)>X^a\) makes the local factor in section 3 exactly \(S_w\). The omitted balanced semiprimes satisfy the [R1 product-box upper bound](../../round01/repository/two-shell.md) with lower prime cutoff .49: their limiting mass coefficient is \(\log(51/49)\), so their number of hits is at most \((4\log(51/49)+o(1))H<.161H\). This uses only the product-upper-sieve part, not the positive lower sieve at .49. It follows that
\[
 L N(E)\le S|E|+.161S X/L +\sum_Q\sum_{q\sim Q}\alpha(q)(A_q-M_q)+o(X/L).\tag{1}
\]
Indeed \(\Lambda(n)\ge L\) on the relevant primes and all weights are nonnegative. The model on the omitted edge was not subtracted, so (1) errs on the safe side.

## 3. Model evaluation by one-prime progressions

Define
\[
 C_w(q)=1_{q\ {\rm odd}}S_w\prod_{\substack{2<p\le w\\p\mid q}}\frac{p-1}{p-2}.
\]
For every fixed \(A>0\), uniformly in all rows of these blocks,
\[
 M_q=C_w(q)T(q)+O_A(Y/L^A). \tag{2}
\]
For even \(q\) the model is zero. For odd \(q\), each \(2<p\le w\) not dividing \(q\) rules out one reduced class \(h=-2/q\bmod p\); a prime dividing \(q\) rules out none. Apply Bonferroni at successive parities \(2J,2J+1\) with \(J=\lceil\log L\rceil\). All moduli \(d\le w^{2J+1}=\exp(O((\log L)^2))\) are admissible for maximal Bombieri-Vinogradov at scale \(2Y\). Each d occurs once at most per parity; the omitted elementary symmetric sums are at most \((O(1+\log\log w))^{2J+1}/(2J+1)!\), smaller than any fixed inverse power of \(L\). Multiplying by \(W/\varphi(W)\ll\log w\) gives (2), as in the [R1 local-model proof](../../round01/literature/rough-candidate-prime-model.md). Replacing \(M_q\) in any square here by \(C_w(q)T(q)\) therefore costs \(O_A(QY^2/L^A)\), since \(A_q\ll YL\).

For the maximal progression estimate see [Wu (2018), (2.1), printed p. 135](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/72EAECCAFD5999EB571250462322EF91/S144678871800023Xa.pdf/on-values-taken-by-the-largest-prime-factor-of-shifted-primes.pdf#page=3). To pass to the corresponding bound for \(\psi(u;d,2)-u/\varphi(d)\) on \(u\le 3X\) and \(d\le X^{.495}\), partially sum the prime-counting version with the logarithm, use PNT with arbitrary log savings and \(\sum_{d\le X}1/\varphi(d)\ll L^2\), and bound the total proper-prime-power error trivially by \(O(X^{.495}\sqrt X L^2)\). These estimates work also for fixed \(A\) as large as needed. All powers .495 below are strict relative to \(1/2\).

## 4. What the full-row cross term really equals

For comparison first take **all** integer rows \({\cal Z}=(Q,2Q]\cap\mathbb Z\). The diagonal \(\sum_{q,h}\Lambda(qh+2)^2\ll QYL^2=o(QY^2/L^A)\) for every fixed \(A\). Define \(J_w=2\prod_{2<p\le w}(1+(p-1)^{-3})\). Then
\[
 \sum_{\mathcal Z}M_q^2=J_wD_Q+O_A(QY^2/L^A),\qquad
 \sum_{\mathcal Z}A_qM_q=J_wD_Q+O_A(QY^2/L^A). \tag{3}
\]
Proof: \(T(q)\le 20Y/L\) by PNT and its total variation is \(O(Y/L)\) since it is a difference of two monotone prime counts after clipping the moving interval to the fixed prime range. For the square expand \(C_w^2\) on odd rows using the divisor coefficients \(\beta(p)=((p-1)/(p-2))^2-1\) supported on the odd primes \(\le w\), extended multiplicatively to squarefree integers. The sum on odd multiples of \(d\) of \(T(q)^2\) equals \(D_Q/(2d)+O((Y/L)^2)\) by partial summation. The total coefficient mass is \(O((\log w)^2)\), and
\[
 (S_w^2/2)\prod_{2<p\le w}(1+\beta(p)/p)=J_w.
\]

For the cross term expand \(C_w\) instead with divisor coefficients \(b(p)=1/(p-2)\) on the same support. Even rows may be restored inside this expansion: only powers of two could contribute to \(\Lambda\) there, with negligible cost by the divisor bound on \(2^j-2\). Truncate at \(d\le L^K\); the cost from larger d is bounded by \(O(QY^2 \sum_{d>L^K} b(d)/d)\ll QY^2 L^{-K/2}\), since \(\sum b(d)/\sqrt d\) converges uniformly and there are at most \(2Q/d\) multiples. Choose K sufficiently large for A. For each prime h the row condition is an interval; \(d\mid q\) is the fixed reduced progression \(qh+2\equiv2\bmod dh\). The pairs \((d,h)\) give **distinct moduli**, because d is w-smooth and \(h>X^a>w\); all are \(\le X^{.495}\) eventually. By maximal BV and partial summation against \(T(q)\), their summed error is \(\ll_A(Y/L) X/L^{A+2}\) after choosing the BV exponent. The main term for each \((d,h)\) is
\[
 \frac{h}{\varphi(hd)}\sum_{\substack{q\sim Q\\ h\in{\cal H}(q)}}T(q).
\]
The endpoint roundings cost \(O((Y/L)h/\varphi(hd))\) each, harmless even after summation with \(b(d)\). Since \(h/\varphi(h)=1+O(X^{-a})\), the total coefficient of \(D_Q\) is
\[
 S_w\prod_{2<p\le w}\left(1+\frac1{(p-1)(p-2)}\right)=J_w,
\]
again up to arbitrary log savings. This proves (3). Thus the unrestricted variance is \(K({\cal Z})-J_wD_Q+O_A(QY^2/L^A)\). Replacing \(C_w(q)\) by \(S_w\) for all rows would give the wrong main term.

## 5. Fixed-power rough rows: pay all mixed terms to sufficient precision

For \({\cal R}\) take \(D=X^{1/200}=X^{.005},\ z=\lfloor X^\sigma\rfloor+1\), so \(s=\log D/\log z\to16\). Put \(P_Q=e^{-\gamma}D_Q/(\sigma L)\), \(f=f(16),F=F(16)\). The following two quantities lie in the interval \([fP_Q,FP_Q]\) up to additive \(o(QY^2/L^3)\):
\[
 \sum_{{\cal R}}T(q)^2,\qquad
 S^{-1}\sum_{{\cal R}}T(q)A_q. \tag{4}
\]
All errors are uniform in the stated dyadic blocks. Apply the [classical linear sieve](../../round01/sieve/r1-bv.md) at the indicated depth to **nonnegative** row weights. For \(T^2\) the density is \(1/d\), exact mass \(D_Q\), remainder \(O((Y/L)^2)\) per d by variation. The sum of remainders costs \(O(D(Y/L)^2)=o(QY^2/L^3)\).

For \(T A_q\) take mass
\[
 Y_*=\sum_{q\sim Q}T(q)\sum_{h\in{\cal H}(q)}h/\varphi(h)
     =(1+O(X^{-a}))D_Q,
\]
density \(1/\varphi(d)\) for odd d and zero for even d. Only squarefree d dividing the small-prime product matter for Rosser's weights. Even q contribute only at powers of 2 and may be dropped at negligible cost; for odd d, \(d\mid q\) is precisely the modulus \(dh\) used in section 4. Now \(d\le D\), \(h>X^a>D\), \(hd\le X^{.495}\), and even if we sum over **all** odd \(d\le D\), distinct pairs still give distinct moduli. Partial summation uses \(\|T\|_\infty+\mathrm{Var}(T)\ll Y/L\), so the summed BV remainders are \(O_A((Y/L)X/L^A)=o(QY^2/L^3)\) for \(A>2\). Endpoint O(1) costs after weighting sum to \(O((Y/L)^2 L^2)\), also negligible. Even d have total discrepancy bounded by \(O(D(Y/L)L^2X^{o(1)})\) from powers of two. The Mertens ratio between the two sieve products is \(S+o(1)\). This proves (4). The proof uses no arbitrary signed external q coefficients: the exact weight is the deterministic, bounded-variation \(T(q)\); an indicator that q is prime could not be inserted here.

On rough rows \(C_w(q)=S_w\). Thus with \(V_Q=\sum_{\cal R}|A_q-M_q|^2\), (2),(4) and the negligible diagonal give
\[
 |V_Q-(K({\cal R})-S^2P_Q)|\le 2(F-f)S^2P_Q+o(QY^2/L^3). \tag{5}
\]
Indeed \(F\ge1\ge f\) and \(\max\{1-2f+F,\,2F-f-1\}\le2(F-f)\). From the [linear-sieve difference identity](../../round01/lead/BV-sharp-and-limit.md), \(F-f=2e^\gamma\rho(15)/16\) with Dickman's \(\rho(15)\le1/15!\) by \(v\rho(v)=\int_{v-1}^v\rho(t)\,dt\) and monotonicity. As \(S\le2,\ D_Q\le400QY^2/L^2\), the first error in (5), measured in \(QY^2/L^3\), is at most \(4\cdot4\cdot400\cdot3200/(16\cdot15!)<10^{-6}\). Condition (K) therefore ensures \(V_Q\le.0001QY^2/L^3\) eventually.

## 6. Transfer to 1.22, and why the off-diagonal remains hard

Uniformly on these blocks \(\sum_{q\sim Q}\alpha(q)^2\le40Q/L\) for large X: primes cost at most \(5Q/L\), and two-prime products cost at most \(\sum_{X^a<p\le\sqrt{2Q}}\pi(2Q/p)\le(9Q/L)\sum 1/p\) by PNT since \(2Q/p\ge\sqrt{2Q}\gg X^{.255}\); the prime harmonic sum is \(<2\) by Mertens. The actual q support lies in \({\cal R}\). Cauchy-Schwarz and fewer than \(2L\) blocks yield
\[
 |\sum_Q\sum_{q\sim Q}\alpha(q)(A_q-M_q)|
 \le 2\sqrt{40\cdot.0001}\,X/L.
\]
Since \(S\ge1\) by comparing its Euler product with all integers \(\ge3\), and \(|E|>2X/L\) by [the shell certificate](../../round02/lead/two-shell-independent.json), (1) gives
\[
 \frac{p(E)}{t}\le 1+\frac{.161+2\sqrt{40\cdot.0001}}{2}+o(1)<1.22.
\]
The relaxed coefficient .22 is a safety margin. With the ordinary BV product-tail certificate and BFI lower sieve in [R2b](../../round02/sieve/r2-175.md), \(B/H>.01869\) follows under (K). More generally, if \(V_Q\le\nu QY^2/L^3\), the same argument gives rate \(1+(.161+2\sqrt{40\nu})/2+o(1)\); it suffices that \(\nu<(.44-.161)^2/160\).

For all rows, a direct dimension-two upper sieve gives only \(K({\cal Z})\ll QY^2/L^2\), losing a full log relative to the needed additive \(QY^2/L^3\), hence \(\sqrt L\) after Cauchy. Keeping only odd q changes constants, not the loss. For \(P^-(q)>X^\sigma\), a dimension-three upper sieve yields \(K({\cal R})\ll_\sigma QY^2/L^3\), the right scale but not the main term plus small excess in (K). Here is a proof of both order estimates.

For fixed distinct \(h,h'\), keep only primes \(\ell\ge5\) not dividing \(hh'(h-h')\) and below \(z_0=D_0^{1/(4k)}\), \(D_0=X^{\sigma}\), \(k=2\) or 3. The two forms \(qh+2,qh'+2\) have exactly two distinct forbidden residues; include q as a third form for rough rows. Proper prime powers in either shifted form cost \(O(X^{1/2+o(1)}Y L^2)\) after summing all labels (each value has at most \(\tau(n-2)\) representations), negligible at the stated scale. For the remaining pairs both primes exceed \(z_0\). The count of q avoiding these residues is
\[
 \ll Q\prod_{\ell\ {\rm kept}}(1-k/\ell)+O(D_0^6)
 \ll_\sigma QL^{-k}\prod_{\ell\mid hh'(h-h')}(1+8/\ell)+O(D_0^6).
\]
For completeness, on squarefree divisors of the kept product take \(g(d)=k^{\omega(d)}/d,\ j(d)=\prod_{\ell\mid d}g(\ell)/(1-g(\ell))\), and \(G=\sum_{r\le D_0}j(r)\). The Selberg square with \(\lambda_1=1\) and \(\sum_{r\mid d}\lambda_d g(d)=\mu(r)j(r)/G\) (sum over multiples \(d\le D_0\) of fixed r) has quadratic main term \(1/G\) since \(1/g((d,e))=\sum_{r\mid(d,e)}1/j(r)\). Inversion gives \(|\lambda_d|\le1/g(d)\le d\), and residue-count rounding contributes at most \(D_0^6\). Under the probability measure proportional to \(j(r)\) over all divisors, \(\mathbb E\log r=\sum_{\ell\ {\rm kept}}k\log\ell/\ell\le(\log D_0)/4+O(1)\); hence \(G\gg\prod(1-g(\ell))^{-1}\) by Markov. Apply Mertens; the deleted-prime loss uses \((1-k/\ell)^{-1}\le1+8/\ell\) at \(\ell\ge5\).

Finally the exceptional product is bounded on average over \(h,h'\) by an absolute constant. Their own prime factors cost \(O(1)\). Expand the difference factor as \(\sum_{d\mid h-h'}\mu^2(d)8^{\omega(d)}/d\). For \(d\le L^{10}\), Siegel-Walfisz (or maximal BV with sufficiently large exponent) counts the second prime in its reduced residue class with \(O(Y/(\varphi(d)L))\) possibilities. The resulting Euler product \(\sum \mu^2(d)8^{\omega(d)}/(d\varphi(d))\) converges. For \(d>L^{10}\), dropping primality leaves \(O(Y^2/d)\) distinct pairs, and \(\sum_{d>L^{10}}\mu^2(d)8^{\omega(d)}/d^2\ll L^{-5}\). Multiplying by the \(O(L^2)\) logarithmic weights proves both order estimates. The upper sieve deliberately loses constants. No cancellation between the two prime indicators follows from it.
