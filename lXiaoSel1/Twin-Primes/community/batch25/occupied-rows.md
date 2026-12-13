# Saturation of the two neighbouring residue classes

**Working project note.** This is a nonlinear follow-up to [the prime-indexed covariance](prime-index.md). We establish the transfer of all fixed orders avoiding repeated columns and, in the sparse range, a transfer of the entire statistic. The saturation-accuracy question **ND** below remains open. We do not claim that its affirmative answer alone would give twin primes.

## 1. Observable and the order of accuracy

For integer \(X\to\infty\) put \(L=\log X,\ z=\log L,\ W=\prod_{\ell\le z}\ell,\ w=\exp(z^2)\) (products indexed by \(\ell\) run over primes). Let
\[
 1\le K\le L/\log z,\quad R=X/(KW),\quad
 r\text{ uniform prime in }(R,2R],\quad q=Wr,\quad Y=X/q,\quad
 \lambda_r=\frac{YW}{L\phi(W)}.
\]
Represent each column by its lower integer \(n\in I_0=(X,2X-2]\); row a consists of \(n\equiv a\bmod q\). For \(j\in I=(X,2X]\) let
\[
 f(j)=1_{j\ {\rm prime}},\qquad g(j)=W_w(j)/\log j,\qquad
 W_w(j)=\prod_{\ell\le w}\frac{\ell 1_{\ell\nmid j}}{\ell-1}.
\]
Both functions take values in [0,1] for X large. In each row write \(P_i(v)=\prod_n(1-v(n+i))\) for \(i=0,2\); set
\[
 T_v=\sum_{a\bmod q}(1-P_0(v))(1-P_2(v)),\qquad
 N_v=\sum_{a\bmod q}\left(1-P_0(v)-P_2(v)+\prod_n(1-v(n)-v(n+2))\right).
 \tag{1}
\]
An empty product is 1. A row with either a or a+2 a nonunit modulo W has zero contribution to both totals. \(T_f\) counts occupied edges, \(T_g\) is the expected number with independent inclusions of probability g. In \(N_v\) the last product is **signed**, not a probability. After expansion all its surviving monomials use both signs but at most one site per column. The terms corresponding to a coincident pair in one column have disappeared, not been estimated. All comparisons use the exact position-dependent g; replacing \(\log j\) by L at saturation can affect the required precision.

Let \(\mathfrak S,D(X)\) be as in [switch](switch.md). We prove
\[
 \mathbb E_r\left|\frac{L^2}{X}\left(T_f-T_g-N_f+N_g\right)
 - e^{-2\lambda_r}\left(D(X)/X-\mathfrak S\right)\right|=o(1)
 \tag{2}
\]
in [the anchored calculation](anchored-saturation.md), even at saturation. In this file we prove
\[
 \begin{array}{ll}
 \mathbb E_r|N_f-N_g|=o(X/L^2),&1\le K\le L^{1-\epsilon}\quad(0<\epsilon<1\ \text{fixed}),\\
 \mathbb E_r|N_f-N_g|=o(X/(L\log z)),& K=L/\log z.
 \end{array}                                                        \tag{3}
\]
The second assertion is just first-order accuracy, **not** the missing power of L.

## 2. A fixed number of distinct columns

For any fixed integer j and fixed A, the mixed degree-j terms of N transfer in mean absolute error \(O_{j,A}(X L^{-A})\). To see this, use one selected column n as base point; the other columns are \(n+t_iWr\), where \(|t_i|\le K+2\) and all slopes \(t_i\) including 0 are distinct. A prescribed signed selection gives one factor \(v(n+t_iWr+b_i)\), \(b_i\in\{0,2\}\), for each i. Require \(n+t_iWr\in I_0\) throughout. We may integrate over all n, since its factor enforces this condition. There is only a fixed factorial multiplicity from ordering and \(O_j((1+K)^{j-1})\) shift lists.

Here and below there is also this variant: keep the base n with arbitrary coefficient \(|c(n)|\le1\) on \(I_0\), **instead** of a factor at 0, and transfer factors at j distinct nonzero slopes from f to the model with cutoff \(w_0=L^D\), D sufficiently large in terms of j and the requested accuracy. Denote that model by \(g_0=W_{w_0}/\log\). At this step do not transfer the base to a larger cutoff. Use [batch21 §1](../batch21/quantitative-shifts.md) with the following explicit adaptations.

* For each target use the Teräväinen v2 long-interval estimate there on I, with arbitrarily deep log accuracy and sufficiently large **fixed** D. Transfer von Mangoldt weights with the factor \(1/\log\) on the target, removing proper prime powers at cost \(O(\sqrt X L^2)\) per r and list. An arbitrary phase of r times its prime indicator is allowed. To implement the Cauchy–Schwarz argument take a prime cyclic group of length between \(100X\) and \(200X\). Raw outputs for allowed n,r satisfy \(|n+t_iWr+b_i|<10X\), so there is no wrap into I. Include the base restriction and arbitrary coefficients only on the base direction. In the unanchored case the base input n is enforced by its factor, and no additional base cutoff is used when replacing it. Thus r and all other directions are nonparallel to the target modulo the group prime. Each is eliminated in one Cauchy–Schwarz step along its kernel. The embedded target norm is bounded by the interval norm, up to the cost \(O(L)\) for the bounded-variation target cutoff as in batch21. Order two or higher suffices (for a single unanchored label use the ordinary prime number theorem instead). Restoring the r average loses \(O(X/\#r)=L^{O(1)}\), since \(W=L^{1+o(1)}\). This proves the mean absolute claim with \(g_0\) also in the anchored variant with \(O_j((1+K)^j)\) lists.
* **Only for the unanchored claim** we next replace \(g_0\) by g. Fix r. The local mean in n up to either cutoff is obtained by CRT, removing the roots of the j shifts, and then partial summation for the reciprocal logs. Bonferroni at consecutive orders near \(C\log L\) suffices for any fixed desired log accuracy: \(\sum_{\ell\le w} j/\ell=O_j(\log z)\), the full normalizing multiplier is \(O_j(z^{2j})\), and rounding costs \(\exp(O_{C,j}(z^3))=X^{o(1)}\). Past \(w_0\) all but \(O_j(L)\) primes give local factors \(1+O_j(\ell^{-2})\), by the nonzero shift differences; exceptional factors are \(1+O_j(1/\ell)\). A zero local factor is shared. Increasing D therefore proves the asserted transfer with g, to any fixed accuracy.

## 3. Two very different truncations

For a true row with x lower hits and y upper hits, the mixed elementary sum of order j *allowing* repetitions of a column but not of a site is \(B_j=\binom{x+y}j-\binom xj-\binom yj\), the quantity of [BM](finite-interfaces.md). The restricted version used by N is no larger. Fix a truncation at order k. For T, the truncation error in each row is bounded by \(B_{k+1}\), from BM or direct inclusion-exclusion. For N, each of the three products in (1) has Taylor remainder at 1 bounded by its unsigned elementary sum of order \(k+1\): each parameter lies in [0,2], so all undifferentiated factors \(1-tx\) have absolute value at most one when \(0\le t\le1\). Consequently the absolute error per row for N is bounded by three times
\[
 e_{k+1}\big((v(n)+v(n+2))_{n\text{ in row}}\big).
\]
Only columns, not sites, enter this last elementary sum.

For \(j=k+1\), summing it over rows costs, for true v=f,
\(O_j(X(1+K)^{j-1} L^{-j} z^{O_j(1)})\) uniformly in r. Indeed there are j distinct shifts of n, diameter \(O(X)\) when the windows meet, and the ordinary dimension-j upper sieve gives \(O_j(XL^{-j}z^{O_j(1)})\). In detail, the primes dividing the nonzero product of differences contribute at most a fixed power of z by Mertens (split at \(L^2\)); all others give j roots, with a local obstruction giving zero actual tuples here. A Selberg level \(X^{1/(20j)}\) suffices as in [batch22 §3](../batch22/uniform-row.md). For g use \(g\ll z^2/L\) trivially. Thus any fixed \(k>1/\epsilon\) proves the first part of (3) via §2.

At saturation use §2 on the elementary sum itself and evaluate the model to first order for **each fixed j**. For a list and prescribed site choices, the local factor through z is at most \((W/\phi(W))^{j-1}\): there is at least one forbidden class per small prime. Above z the local product has r-averaged excess over 1 at most \(o_j(1)\), uniformly **per list**, also with any overlap factor bounded by 1. Here are details. Each difference is \(dWr+c\) with \(0<|d|\le 2K+4,\ c=0,\pm2\). Primes above z dividing some d have total reciprocal \(O_j(1/\log z)\). All remaining excess is bounded by products of \(1+C_j/\ell\) over primes dividing a difference with nonzero c. For any fixed power one may average an individual such product: expand into squarefree divisors a, the coefficient at most \(C^{\omega(a)}/a\). For \(a\le R^{1/3}\) the congruence is one reduced class on r; Brun–Titchmarsh gives \(O(1/\phi(a))\). Hence the nonconstant contribution is \(O_j(1/z)\). For larger a the bound \(R^{-1/3+o(1)}\) per r follows from the elementary divisor estimate, since \(|dWr+c|=O(X)\) and \(R=X^{1-o(1)}\). Hölder over the fixed number of differences gives mean excess \(o_j(1)\). Negative deviations from 1 are \(O_j(1/z)\) by the generic j-root factors.

For each n in the overlap the number of ordered choices of the other columns is at most \((Y+1)^{j-1}\). There are \(2^j\) sign choices and every unordered set is counted \(j!\) times. Keeping the true overlap lengths for the leading term and using the preceding absolute error per list, the limsup of the error bound for N, divided by \(X/L\), is thus at most
\[
 3\,2^j(e^\gamma)^{j-1}/j!
\]
for either v, with \(\gamma\) Euler's constant. For the **mixed** error a further saving is needed. Single-sign terms cancel in the comparison of the three products only when their supports use one sign; to avoid any inference about cancellation of their remainders, restrict the entire N sum to rows with \((a(a+2),W)=1\) before truncation. On these rows the small-prime factor is precisely \(B(W)(W/\phi(W))^{j-2}\) even with just one sign selected. Insert the restriction for a true list by a bounded function of n; if n itself is the target, expand the W-periodic multiplier by Fourier series at cost at most W, absorbed by the log saving. In the CRT calculation include the extra marked positions only at primes through z. Since \(B(W)\to\mathfrak S\) and \(W/\phi(W)\sim e^\gamma\log z\), the sharper bound on the scale \(X/(L\log z)\) is \(3\,2^j\mathfrak S(e^\gamma)^{j-2}/j!\). Letting k grow **after** the inner limit proves the second part of (3).

## 4. The finite-versus-growing order issue

**ND (open).** At \(K=L/\log z\), prove or refute \(\mathbb E_r|N_f-N_g|=o(X/L^2)\). This goes beyond replacing a single new fixed degree or taking a qualitative iterated limit. One possible approach is to group the restricted mixed subsets into alternating blocks and prove a signed bound for their tail, while maintaining mean absolute accuracy in r. A uniform estimate at orders \(\asymp\log L/\log\log L\) and with the corresponding shift-list losses would be useful. No such estimate has been obtained here.

By (2), an affirmative answer **and** for infinitely many X a lower estimate \(\mathbb E_r (T_f-T_g)>-.01 X/L^2\) would imply a positive limsup of \(D(X)/X\), since \(\liminf e^{-2\lambda_r}\ge e^{-2e^\gamma}>.02\) uniformly and \(\mathfrak S>1\). The two inputs are unpaid and may not be treated as independent evidence. Indeed the latter test with ND measures the missing twin term. This is an exposure of an arithmetic obstacle, not a proof by a finite model.
