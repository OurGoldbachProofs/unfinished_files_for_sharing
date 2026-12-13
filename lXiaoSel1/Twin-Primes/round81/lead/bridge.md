# R81 · The signed Chen test on the actual one-fifth sample

**Paper audit and a new upper sieve on disjoint parts of the true triple layer.** This does not change R80's two-composite statistic, or prove an upper bound on the signed test of the strength needed for twins. The analytic inputs are those of R28, R74, R76c, R77 and R80. Only axis.py is new numerical work. Its companion [parity-ledger.md](parity-ledger.md) gives a limitation of the transferred first moments, not an arithmetic counterexample.

Let \(M=X/\log X,\ H=\mathfrak S_2 X/\log^2X,\ \mathfrak S_2=2\prod_{p>2}(1-1/(p-1)^2)\). Write \(m_X(f)=\sum_{X<n\le2X} f(n)/M\) and
\[
 [f,g]=H^{-1}\sum_{X<n\le2X} f(n)g(n+2),\quad P=1_{\mathbb P},\quad B=[P,P].
\]
Brackets are **oriented** throughout. For \(Y_t=1_{P^->X^t}\) write \(F_t,G_t,E_t\) for its two-, three-, four-prime parts, with multiplicities. Put \(N_t=[P+F_t,P]\); this is the normalized R77 count. Neither \(N_t\) nor the test below counts decompositions.

## 1. Audit: what survives the truncation?

I read [signed-interface](../../round80/repository/main/signed-interface.md) (4D30285D) against the pinned [Visio-Vanitas source, lines 36–55, 198–301](https://github.com/Visio-Vanitas/goldbach-sieve-parity-toolkit/blob/45d84ca2e8d1cbf91c205cdf0f42d087002edae4/lean/SieveParity/ZeroZ0ChenWeightedLiouville.lean#L198-L301), SHA-256 444c14cd…dd5. The finite inequality zero_z0_chen_weighted_goldbach_sum accepts an arbitrary finite subset below \(z_1^3\), not just a Goldbach fibre. It requires lower and upper inequalities for the two weights, including the upper inequality and nonnegativity for **all** q. It neither requires nonnegative combined W nor proves cancellation. This is source inspection, not a Lean check.

Take \(a=.161,\ b=.46,\ z_i=\lfloor X^{t_i}\rfloor+1\) for \(t_0=a,t_1=b\), and \(S=\{X<n\le2X:P(n+2)=1\}\). Use \(w^-=Y_a,\ w^+(n,q)=Y_a(\lfloor n/q\rfloor)\) with \(Y_a(0)=0\) and quotient zero at q=0. Each distinct band divisor \(X^a<q\le X^b\) removes a factor allowed by \(Y_a\), so \(W=Y_a(1-k/2)\) where k is the number of these divisors. The inequalities \(3b>1,\ a+2b>1\) remove the out-of-range and single-band-prime triple cases for large X, and repeated band factors cost \(O(X^{1-a})=o(H)\). Before truncation \(W(1-\lambda)\) loses 1 per three-band-prime triple and 3 per rough quintuple (all five in band since \(4a+b>1\)), outside that error. Here \(\lambda=(-1)^\Omega\). The positive-part estimate cannot simply be inserted for W there.

Apply the inequality instead on \(S\cap\{k\le1\}\). On the original S this is \(W_+=Y_a(1-k/2)_+\). Since \(2b<1\), a semiprime on the dyad cannot have both factors in band. With at least three factors and at most one in band the product exceeds \(2X\), barring repetitions already discarded. Thus, up to \(o(1)\) in normalized brackets,
\[
 W_+=P+\tfrac12(F_a+F_b),\quad
 A_X=[W_+,P],\quad D_X=[\lambda W_+,P],\quad
 D_X+\tfrac32 B=A_X-\tfrac12 B
     =\tfrac12\{B+[F_a,P]+[F_b,P]\}.                               \tag{1}
\]
This equality uses the shape calculation, not equality in the external theorem. Equivalently the three distinct weights on \(P,F_a-F_b,F_b\) are \(1,1/2,1\) before and \(-1,1/2,1\) after applying \(\lambda\).

[The R77 input](../../round77/lead/fifth.md) (D9EB5CE3) applies in this orientation. Its .2 lower polynomial starts with \(\frac72\log3-4\log(3/2)\), not the expression continued backwards from \(1/4\); the six increments retain entire parent branches ending with first marked exponent below .2. The R78 stored .2 column reproduces \(>2.36972764\) by rational lower/upper logs. For the original upper prices the opposed cutoff can approach .2 from below on the true three- and four-factor cells: the least genuine prime supplies the medium prime axis, and the other two/three give a bounded-multiplicity convolution. The three-prime mass is the R28 integral. For the four-prime bound the R77 secant at \(0,3/8\) has slope \(-4/19\) and \(\mathbb E e_2=3/10\); this gives \(<.049195\) after the multiplier in §2. A five-factor dyadic end sliver, not identically empty, is \(O(X/\log^5 X)\). Hence the older \(N_{.2}\) floor \(2.3697276-1.317082-.049195=1.0034506\) is valid on the project inputs. In (1), \(F_a\ge F_{.2}\) and the remaining \(F_b\) is nonnegative. This verifies the repository's \(>.5017253\) lower limit, including the subsequence direction; it gives no signed upper estimate.

## 2. True three-prime axis selection at .2

Let \(K=\frac{10}3-(14699938849160+52407103242165+16631354715032+6285022905990)/Q,\ Q=10^{15}\), the [R76c](../../round76/correlation/cap.md) price. On the triple input write \(x<y<z,\ x+y+z=1\) for the limiting exponents. Its density on \(x>.2\) is \(dx\,dy/(xyz)\), with no factorial on this ordered region. On each fixed cell separately use the cheapest of the following **entire majorants** for the opposite prime. Each multiplier acts on the same ordinary input mass. No gains from different majorants are added.

* Always allow K with the R77 extension just checked.
* At **either** \(u=x\) or \(u=y\) in \([.279,.309)\) use [R74 §3](../../round74/lead/two-prices.md) with the finer [R72 §2](../../round72/lead/fourth-slots.md) fourth table. It is the exponent of a genuine prime, not the condition of being least, that is used in the slots of [R71 §2](../../round71/lead/three-slots.md). On a fixed ordered cell the two other primes still give at most two ordered representations; the comparisons with them are interval cuts or separated order tests. Both exceed all opposed sieve primes. The medium axis remains a true SW prime; the other two need not themselves be medium. In slot order the three offers still use \((u,t,D-u-t)\), \((u,D-u-t,t)\), or \((t,.25,.375-u)\) according as the detached group t goes in slot 2, 3 or 1. For instance a detached singleton in slot 3 still sees \(D=\min(1-u-t,.4+.6(u+t))\); no least-factor property is part of that test. This switch allows the second prime even when \(x<.279\). The largest z cannot be such an axis. In units Q the discount relative to \(A_0=10/3-65011441946548/Q\) is
\[
 h_i=14699938849160+\mathrm{rows}_{\lfloor i/2\rfloor-279}
              +\mathrm{rows4}_{\lfloor i/5\rfloor-111}-65011441946548,
 \qquad i=\lfloor2000u\rfloor .
\]
  Here rows and rows4 are the R74 30 and 13 certified values, respectively, restricted to this physical axis range as in R72.
* Only for **\(x>.21\)** use [R28 §§2–3](../../round28/lead/triple.md) on y or z, at thousandth levels \(d=.606,\ldots,.624\) with \(d\le\min(1-u,.4+.6u)\). The unaltered base through .21, using u in \((1/3,.4)\), has cost \(2/d\) and the two placements use \(u+d\le1,\ 5d-3u\le2\). For the changed terms only first positions \(p<.2\) enter, switching the SW input to x; \(x\le1/3\), and the remaining level at a strict marked gain exceeds \(1/3\). These are exactly the size conditions in R28. The .21 cutoff is allowed because the tested endpoint here is **prime**, not merely .2-rough; \(x>.21\) also ensures disjointness with every base sieve prime. The R28 bound used here is not asserted on the full \([G_{.2},Y_{.2}]\).

In all cases take slack on a common strict refinement first, then remove it as in R28. Boundary slabs cost arbitrarily little using K. Repeated factors in the original input cost \(O(X^{4/5})\) integers. The \(O(1/\log X)\) endpoint shift of z is handled before removing the fixed-cell margins.

For verification use \(R=18000,\ (i,j)=(\lfloor Rx\rfloor,\lfloor Ry\rfloor),\ k=R-i-j\). Keep \(i\ge R/5,\ j\ge i+2,\ j+1\le k-2\). For the last option the supported level index is
\[
 \left\lfloor\frac{1000}{5R}
 \max\{\min(5(R-j-1),2R+3j),\ \min(5(R-k),2R+3(k-2))\}\right\rfloor .
\]
The R72 array old records the R28 discounts from \(A_0\) taking the best smaller available level. In both options subtract \(Q(A_0-K)=25011977765799\) from each offered discount and take the maximum w with zero. Sum the integers \(\lfloor Rw/((i+1)(j+1)k)\rfloor\); this is a lower bound in Q units by upper endpoints in the harmonic denominator. Elsewhere keep K. Products \(Rw\) are below \(1.8\cdot10^{18}\), and row sums are checked before adding in Python integers. The medium-only, R28-only and combined discounts are respectively
\[
 1145925635534,\quad1339496823256,\quad \mathbf{2313253508784}.
\]

## 3. Layer masses, resulting lower and upper bounds

For \(j=3,4\) put \(b_j=5-j\). Use [R77c fifth_cut.py](../../round77/correlation/fifth_cut.py): substituting \(x_i=(1+b_j w_i)/5\), \(\sum w_i=1\), gives the mass
\[
 m_j=\frac{5 b_j^{j-1}}{j!}\int_{\sum w_i=1,\ w_i\ge0}
             \prod_{i=1}^j (1+b_j w_i)^{-1}\,dw_1\cdots dw_{j-1}.
\]
Approximate each reciprocal by \(\frac2{2+b_j}\sum_{h=0}^{80} (b_j(1-2w_i)/(2+b_j))^h\). Its **relative** error is at most \((b_j/(2+b_j))^{81}\). Integrate monomials by \(\prod r_i!/(j-1+\sum r_i)!\) and divide the resulting integral by the product of the lower relative factors to bound the mass above. This gives \(m_3<.4060916334951,\ m_4<.0148863467274\). With the combined discount only on triples this proves
\[
 \limsup [G_{.2},P]<1.314767768,\qquad
 \limsup [E_{.2},P]<.048281036,\qquad
 \boxed{\liminf N_{.2}>1.0066788.}                                       \tag{2}
\]
The unrounded enclosure for the last lower bound is \(1.00667883751\ldots\). In particular, as a separate **true band** statement,
\[
 \liminf\{B+[F_{.2}-F_b,P]\}>.4866379:
\]
indeed \(\limsup[F_b,P]\le K\log((1-b)/b)<.520040907\) on the balanced pair by the actual two-long-axis treatment of R76c. This lower bound retains the prime alternative; it is not asserted for the bare semiprime band.

For the other direction use \([P+F_a,P]\le[Y_a,P]\), and the [clipped R80](../../round80/lead/clip.md) upper profile on the left endpoint with true prime input on the right. With \(u_*\le3.62656751-.033040937948637\) the result is
\[
 \boxed{.5033394<\liminf(D_X+\tfrac32B)
 \le\limsup(D_X+\tfrac32B)\le\tfrac12(u_*+K\log((1-b)/b))<2.056784.}
\]
In particular \(\liminf D_X\le .5017253\) would give \(\limsup B>.001076\); \(\liminf D_X\le.50333\) would still suffice. Neither hypothesis is known. This is improved coverage of the **same** one-fifth count and the same signed test, not a change of sample or a proof of twins.

Reproduce with **py -3 -B round81/lead/axis.py** from the report directory. Python 3, NumPy and PowerShell 7, assertions on. The new grid and the rational checks are run; the stored upstream grids are inputs as in R72, R74, R76c, R78 and R80, with separate replay instructions in those notes. No locked file was changed.
