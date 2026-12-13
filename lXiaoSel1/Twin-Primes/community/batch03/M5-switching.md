# M5 · Changing both sieve levels without estimating a double long-divisor sum

**Paper reduction.** This is a replacement for, not an addition to, the M4 payment. This version uses ordinary Bombieri–Vinogradov at level .4985, elementary integer CRT, and [Pascadi, Props. 4.4 and 5.2](https://arxiv.org/html/2505.00653v2#S4) on *one* axis at a time. It does not require a two-long-modulus estimate, a prime distribution theorem past the half power, or a bound for prime pairs. It leaves an open lower bound for two actual composites.

## 1. A disjoint statistic

Keep \(V,L,S,H,m,n=m+2,[f,g],b_X\) from [M4 §1](M4-two-composites.md). In particular \(H=SX/L^2\) and \(b_X\) is the weighted number of prime pairs divided by H. On \(j\asymp X\), put
\[
 T(j)=1_{P^-(j)>X^{.2}},\qquad C=T-1_{\mathbb P},
 \qquad \sigma_i=.598-.01i\quad(0\le i\le10).
\]
Define \(A_i\) exactly as the upper polynomial A in M4, with the common \(\alpha=1/500000,\ y=X^\alpha,\ z=X^{1/4}\) but level \(X^{\sigma_i}\). Write \(D_i=A_i-T\). A star denotes index 10, i.e. \(\sigma_*=.498\). All \(D_i\) are nonnegative, supported on actual composites with \(y<P^-\le X^{.2}\), since the first cube has exponent below .6. The C support consists of actual composites with \(P^->X^{.2}\).

Partition C by \(u=\log_X P^-\) into \(C_0\) for \(u\le .4\); \(C_i\) for \(u_i<u\le v_i\), \(u_i=.39+.01i,\ v_i=.40+.01i\), \(1\le i\le9\); and \(C_{10}\) for \(u>.49\). Set \(U=\sum_{i=1}^{10}C_i\). Do not exclude repeated factors or a tiny upper spill past .5 from the definitions. The complete and trimmed tests are
\[
 \begin{split}
 Z&=[C,C]+[D_0,D_0]+\sum_{i=0}^{10}([C_i,D_i]+[D_i,C_i]),\\
 Z^\circ&=[C_0,C_0]+[U,C_0]+[C_0,U]
       +\sum_{i=0}^{10}([C_i,D_i]+[D_i,C_i]).
 \end{split}                                                     \tag{1}
\]
Thus \(Z-Z^\circ=[U,U]+[D_0,D_0]\ge0\). The terms in each statistic are disjoint by actual factor supports; the level of the low-end weight in a mixed pair is dictated by its **opposite** endpoint. The trimmed version excludes pairs where both least primes exceed \(X^{.4}\) and pairs where neither exceeds \(X^{.2}\). Neither test requires primes in its support.

Put
\[
 g_i=\frac{e^{-\gamma}}{\alpha}\lim_{X\to\infty}\sum_{d}\frac{\lambda_{i,d}}d,
 \qquad c_i=\log\frac{v_i(1-u_i)}{u_i(1-v_i)}\quad(1\le i\le10),\quad
 \kappa=\sum_{i=1}^{10}c_i=\log(3/2).
\]
Here \(v_{10}=.50\) is only a mass endpoint. Our reduction is
\[
 \boxed{\displaystyle
 \limsup_{X\to\infty}\left|b_X-Z+\mathcal B\right|<10^{-25},
 \qquad \mathcal B=g_0(g_0-2)+2\sum_{i=1}^{10}c_i(g_i-g_0)<4.777868 .}       \tag{2}
\]
Consequently \(Z^\circ\ge4.779-o(1)\) along an unbounded sequence would suffice for infinitely many twins. **That assertion is not proved.** It is not just (2) with a renamed left side; two regions with nonzero independent mass have been deleted.

## 2. Fixed parameters, integer means and the short baseline

For each i the positive-failure argument of [M4 §3](M4-two-composites.md) gives
\[
                    (2-(\log2)^{10})/\sigma_i\le g_i\le2/\sigma_i.       \tag{3}
\]
The first failed odd prefix up to length 21 has last exponent at least \(.498/3^{11}>\alpha\), and \(.598/3<.25\). Thus exactly the same ten retained integrals and tail estimates apply. Neither here nor later is the **pointwise** weight presumed monotone in its level.

For an actual nonnegative input F let \(m_X(F)=(L/X)\sum_j V(j/X)F(j)\), and \(h_X=m_X(T)\). Shifting V by \(2/X\) changes the mass by \(o(1)\) for our bounded inputs. In all estimates with a displayed precision the convention \(r\doteq s\) here means \(\limsup |r-s|\le10^{-29}\) for that individual estimate. Precision is not silently preserved when combining estimates.
\[
 m_X(A_i)\doteq g_i,\qquad
 m_X(D_i)\doteq g_i-h_X,\qquad
 m_X(C_i)=c_i+o(1)\ (i\ge1),\qquad
 m_X(C_0)=h_X-1-\kappa+o(1).                                          \tag{4}
\]
Indeed the \(C_i,\ i\ge1\), consist solely of semiprimes by the exponent bound. By PNT and partial summation the least-factor measure for two factors is \(du/(u(1-u))\) up to .5. A fixed strip of width \(\varepsilon\) against .5 costs \(O(\varepsilon)\) in mass by the PNT upper estimate on the other factor and Mertens on the first; then take \(\varepsilon\downarrow0\). Squares have negligible mass. This also justifies the upper spill. Every mass in (4), including \(h_X\), is eventually at most 5 by positivity.

For the single mean of \(A_i\), insert [R11 §2](../../round11/sieve/fixed-double-rough.md)'s upper polynomial and positive error for the small odd primes, with density \(1/p\), and impose oddness separately. That proof only needs the upper estimates for the band sum and the individual density and hence applies also to \(1/p\). The large signed sum multiplies the upper term; use its unsigned counterpart to bound the small-indicator error. The full modulus is at most \(X^{.5985}\), its small and large parts uniquely determined. Rounding per modulus is \(O_V(1)\) by partial summation; the independent main is the product of the small-prime probability \(e^{-\gamma}/(\alpha L)(1+o(1))\), including 2, and the large harmonic sum. The absolute harmonic sum on the large band is \(\le2/\alpha\) for large X by Mertens. The relative small-prime gap is bounded by \(\Delta=4\cdot 3^{24}8^{101}/101!\). This proves the first two estimates in (4).

With \(R_*=A_*-1_{\mathbb P}=C+D_*\), the baseline is
\[
                 [A_*,A_*]\doteq g_*^2,\quad
 [A_*,1_{\mathbb P}]\doteq g_*,\quad [1_{\mathbb P},A_*]\doteq g_* .   \tag{5}
\]
For the first estimate, impose oddness once and use the joint small-prime indicator on \(m(m+2)\) with density \(2/p\). The small part \(r\le X^{.0005}\) contributes \(2^{\omega(r)}\) disjoint choices of residue; the two large divisors are odd and must be relatively prime. CRT rounding costs at most \(O_V(X^{.9965+o(1)})\). The harmonic mass lost from a common large prime is \(O_\alpha(\sum_{p>y}p^{-2})=o(1)\) by assigning one common factor and summing the remaining unsigned divisors. The joint small probability with the factor \(1/2\) for oddness is asymptotic to \(S e^{-2\gamma}/(\alpha L)^2\).

For either mixed estimate, the prime makes its neighbor odd. The sieve asks for the prime in one reduced residue \(\pm2\) modulo each odd \(rd\le X^{.4985}\). Each coefficient, signed or unsigned, is bounded by one after unique recombination of disjoint prime bands. Ordinary Bombieri–Vinogradov with partial summation for unweighted primes, endpoints and the smooth function pays the summed errors to arbitrary fixed log saving. The main uses \(1/(p-1)\) and small probability asymptotic to \(S e^{-\gamma}/(\alpha L)\). Replacing \(1/(p-1)\) by \(1/p\) **only on the large band** changes the harmonic sum by \(O_\alpha(\sum_{p>y}p^{-2})=o(1)\). In each estimate through (5) the total normalized small error is bounded in limsup by \(100\Delta\alpha^{-4}<10^{-29}\), allowing both the upper main and unsigned error polynomial. In particular no twin estimate is used.

## 3. The one-axis switching lemma

For the following list only, we claim
\[
 [F,A_i]\doteq m_X(F)g_i,\qquad [A_i,F]\doteq m_X(F)g_i.              \tag{6}
\]
* \(F=D_*,D_0,C_0\), with \(i=*,0\).
* \(F=C_j,\ 1\le j\le9\), with \(i=*,j\).

**Parameters.** All \(\sigma_i,\alpha\), the presieve order 50 and exponent .0005, the input box mesh \(1+L^{-10}\), the auxiliary allocation exponents below and the analytic exponent \(10^{-9}\) are fixed *before* sending X to infinity. All bounded integer lengths, implicit constants and required log powers may depend on these fixed choices and V, not on X. The formula does not extend the second line to \(i=0,j=10\).

**Convert the weighted input to real prime products.** This is the reason the weight difference in §4 can be switched on *either* side. Each F vanishes unless the integer is a product of at least two primes above \(y\); eventually the number of factors is at most 500001. The complete indicators and polynomials are pointwise bounded by a constant depending only on \(\alpha\), since any large-divisor sum has at most \(2^{500001}\) terms and the unswitched small indicator is exact. Repeated prime factors cost \(O_\alpha(X/y)=o(H)\) by integer counting before inserting sieve expansions.

Use distinct increasing prime tuples for the input, with multiplicative cells of the specified mesh, so each actual tuple has unique ordering. All support boundaries and the indicators of every divisor subtuple in F are a *fixed finite list* of coordinate or monomial tests (including the odd-prefix cube tests for \(D_*,D_0\)). Discard any product boxes straddling a test or the tuple ordering, even if this discards more than necessary. For a monomial boundary fix all other factors and solve for a participating prime. Its possible range has relative width \(O_\alpha(L^{-10})\); summing the interval length plus one costs \(O_\alpha(X(L^{-10}+1/y))=o(H)\), since the product of the others is \(\ll X/y\) and their sum of reciprocal products is bounded by a fixed power of \(\sum_{y<p\le3X}1/p=O_\alpha(1)\). The order boundaries are identical for this purpose. Use the same argument for product endpoints and replace the smooth weight on a cell by a representative value at total cost \(o(H)\), since V has bounded derivative. These operations are made on the original, pointwise bounded products, not on individual error terms. The retained F is a constant nonnegative integer per cell. It need not equal 1.

Take the first (least) prime as a Siegel–Walfisz axis of dyadic size N with \(u=\log_X N\); the other factors give a bounded, at worst factorial, coefficient on a complementary dyad. The prime indicator on an interval satisfies [Pascadi Def. 4.3](https://arxiv.org/html/2505.00653v2#S4) by Siegel–Walfisz for the two endpoints for polylogarithmic moduli, trivial progression length above a sufficiently high log power, and loss at most a divisor function for removing primes dividing the auxiliary coprimality integer. It is supported above \(X^{1/(\log\log X)^3}\) eventually. This applies also to least primes near \(X^\alpha\) because \(\alpha>0\) is fixed. Normalize and restore the harmless bounded constants.

**Distribution in modulus products.** Insert the small upper and unsigned-error brackets as in (5), at reduced shift \(\pm2\). Put \(\varepsilon=10^{-9}\). For each occupied ordered dyadic cell in the large modulus primes, fix a valid witness in the upper support before separating the order and odd-prefix restrictions. The group indices are chosen on that witness. The conditions of [Pascadi Prop. 4.4, (4.15)](https://arxiv.org/html/2505.00653v2#S4) are
\[
 Q_1\le NX^{-\varepsilon},\qquad N^2Q_2 Q_3^2\le X^{1-15\varepsilon},
 \qquad N^2 Q_2^5Q_3^2\le X^{2-40\varepsilon}.                        \tag{7}
\]
Here are explicit margins for the label \(r\le X^{.0005}\) from the small sieve.

* For \(u\le .332\), use [Prop. 5.2](https://arxiv.org/html/2505.00653v2#S5.SS1) only for the combinatorial allocation, with \(x'=X^{.997},\ N'=NX^{-.0000005},\ \delta=4\cdot10^{-7}\). Then \(x'^{2\delta}\le N'\le x'^{1/3+\delta}\), since \(u\ge\alpha-o(1)\), and \(.997(.6-50\delta)>.598\). Take its three factors and append r to the **second**. The first product has exponent at most \(u-.0000005-.997\delta\). The exponents on the left of the other two inequalities are at most \(.997+.000001+.0005=.997501\) and \(1.994+.000001+.0025=1.996501\). These leave fixed power margins in (7).
* For \(u>.332\), use two bins of capacities \(N X^{-.0008}, X^{\sigma_i}/(NX^{-.0008})\), with the third factor equal to 1. The capacities are ≥1 on the stated list. The greedy assignment in decreasing prime order works: if neither bin had room for p, then the earlier product times \(p^2\) would exceed \(X^{\sigma_i}\), contradicting the prefix-square consequence of the odd cube tests. Append r to the **first**. The first exponent is at most \(u-.0003\); the other two are at most \(u+\sigma_i+.0008\le.9988+o(1)\) and \(5\sigma_i-3u+.004\le1.998\), since either \(u\le.4+o(1)\) or \(u\le v_j+o(1)\), \(\sigma_i\le .998-v_j\). The baseline \(\sigma_*=.498\) also works on every required input.

The witness placement holds throughout its dyadic cell up to fixed factors \(2^{O_\alpha(1)}\), absorbed by the strict powers above. Use [R2 §4](../../round02/repository/pascadi-upper.md)'s exact finite Fourier separation: keep internal orders, and for cross-group comparisons use half-integer thresholds and rounded logarithms of mesh \(X^{-10}\). Each inequality costs \(O_\alpha(\log X)\) in the sum of absolute Fourier coefficients. The strictly ordered primes in each group and the small label in its assigned group are recoverable from its product. The modulus coefficients are separately bounded after this separation; no pairwise coprimality assumption is inserted into (7). Unit groups use a bounded dyad containing 1. The list of cells, dyads and total Fourier norms cost a fixed power of L. Invoke the analytic estimate at X, not \(x'\), with an arbitrarily large fixed log saving chosen after these costs are known.

**Coprimality and normalization.** Recombine the cutoffs before removing coprimality from the main term. Unlike M4, the weighted D input and the large modulus can share primes. No small prime divides the input. For each input integer there are at most 500001 prime factors \(p>y\). The sum of \(1/\varphi(d)\) over admissible large d divisible by a specified p is \(O_\alpha(1/(p-1))\) by the product over the other primes. Also \(\sum_{r\le X^{.0005}}1/\varphi(r)\ll L\), by the identity \(r/\varphi(r)=\sum_{a\mid r}\mu^2(a)/\varphi(a)\). Thus dropping the coprimality condition costs \(O_\alpha(L/y)\) per weighted input, negligible after normalization. As in (5), the remaining signed large sum can be evaluated with \(1/p\) instead of \(1/(p-1)\). With \(m_X(F)\le5\) eventually, the same \(100\Delta\alpha^{-4}\) cap covers the small-sieve error in each orientation. This proves (6). In particular (6) is **not** a statement about primes in progressions with arbitrary modulus weights up to .598.

## 4. Cancellation of the switching terms

Write \(d=g_*-g_0\). All equalities in this paragraph involving a fixed tolerance have cumulative limsup error below \(10^{-25}\); a budget is given below. First,
\[
 [R_*,R_*]=b_X+g_*^2-2g_*+\text{error}.
\]
Since \(D_*-D_0=A_*-A_0\), we can replace *both* end weights using only (6):
\[
 \begin{split}
 [D_*,D_*]-[D_0,D_0]
 &=[D_*,A_*-A_0]+[A_*-A_0,D_0]\\
 &=d(g_*+g_0-2h_X)+\text{error}.
 \end{split}
\]
The mixed difference for \(C_0\) is \(2d(h_X-1-\kappa)+\text{error}\); those for \(C_i,\ 1\le i\le9\), sum to \(2\sum_{i=1}^{10}c_i(g_*-g_i)+\text{error}\), where i=10 costs identically zero. These are identities after transfer, not lower bounds on pointwise differences. Their sum has no \(h_X\) left and yields (2). There are three estimates in (5), four terms from (6) on D and at most 40 on the C bands. Replacing the two D masses costs at most \(2|d|10^{-29}\) in limsup, with \(|d|\le5\); the remaining mass errors tend to zero. Even \(1000\cdot10^{-29}<10^{-25}\) suffices. All are at the same scale X with the same V.

The function \(\mathcal B\) is increasing in each g in (3), since \(g_0>1+\kappa\). Hence its upper bound is obtained by inserting \(2/\sigma_i\) for every i, not by independently maximizing the separate signs. Directed rational bounds and deterministic support tests are in m5_check.py.

## 5. Why trim these two blocks?

For a **diagnostic only**, formally put products of the limiting one-axis masses in place of each bracket, disregarding the \(10^{-29}\) tolerances. Then \(Z_{\rm prod}=1+\mathcal B\) identically, and the amount deleted in (1) is \(\kappa^2+(g_0-h)^2\) with h a limiting rough mass. From the single, two- and three-prime parts of T, [M4 §4](M4-two-composites.md) gives
\[
 h\ge1+\log4+2\log2-1=\log16,\qquad h\le g_0+10^{-29}.
\]
The deleted product mass is below .493, while the lower value of \(\mathcal B\) from (3) still leaves room above 4.779. This calculation only screens out an implausibly high request; it is not independence of shifted factorizations, a proved value of the trimmed statistic, or a rank of likely success. A productive attack would bound the two directions of the mixed terms and the three remaining T-by-T products separately, always using their actual disjoint supports; a factorization of the input marginals alone cannot do so.
