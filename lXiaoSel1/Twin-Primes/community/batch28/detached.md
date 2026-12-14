# A prime in the middle modulus slot, with a freely split remainder

**Local paper candidate.** Uses [Pascadi v2, Def. 4.3 and Prop. 4.4 (4.15)](https://arxiv.org/html/2505.00653v2#S4), not its triply well-factorable corollary. All exponents are fixed before \(X\to\infty\). No claimed numerical saving towards twins.

## 1. Statement and a genuinely different support

Use \(X,L,I,h,P,w_c,A_c\) of [smooth-tail §1](smooth-tail.md). For an odd integer b, let \(T_2(b)=\max_i r_i^2\prod_{j<i} r_j\) on its descending prime factors, \(T_2(1)=1\). Let
\[
 \mathcal D=\{d=pb:\ 2\nmid d,\ \mu^2(d)=1,\ p\text{ prime},
       \ X^{.2499}<p\le X^{.2501},\ T_2(b)\le X^{.3745}\}.
\]
For any fixed real c and any \(A>0\), uniformly for an interval J,
\[
 \boxed{\ \sum_{d\in J\cap\mathcal D}\mu(d) A_c(d)
           \ll_{A,c} X(\log X)^{-A}.\ }                                \tag{1}
\]
We also use the following scope of (1): \(I\) may be replaced by any common subinterval of \(I\); the \(n\)-weight and the modulus weight may independently be \(1,\log n,\log(n+h)\) and \(1,\log d/L\), respectively, including products of these logarithms. Indeed §3 freezes the logarithms on the same rectangles with uniform endpoint error, and §2 separates the modulus logarithm. No endpoints depend on d.

This is an aggregate over moduli; do **not** insert absolute values around the b or p sums. The test concerns only the d-side, never a factor restriction on \(n/d\).

Here \(P^+(b)\le X^{.18725}\) so the marked p is unique. The full d fails every universal three-bin test to level \(X^{5/8}\): already \(p^3>X^{.7497}\). This does not prevent a *particular* family of allocations adapted to the prime input. Also d need not be near the square root. With p at exponent .2500 and successive b-exponents
\[
 .160,\ .100,\ .050,\ .030,\ .016,\ .009,\ .004,\ .002
\]
the total exponent is .621 and the largest square-prefix exponent is .374. Independent variations by \(10^{-5}\) on either side preserve the strict inequalities and \(d>X^{.620}\). This small box has positive limiting harmonic mass by Mertens' theorem, and all its Möbius signs are negative. This box itself can be imposed in (1). It is outside the previous universal support and the \(X^{.518}\) marker deletion, not asserted new against every other distribution result.

## 2. The allocations

Take \(\sigma=10^{-6},\ \epsilon=10^{-9}\). As in [smooth-tail §1](smooth-tail.md), handle each b-prime above \(X^\sigma\) as a singleton, and close successive blocks of smaller primes on first reaching \(X^\sigma\), with one possible shorter last block. Within each block the terminal prime is its minimum. Sorting by the two prime extrema, requiring squarefreeness and checking the preceding product times the block's own \(T_2\) gives one tuple per b, with exact cutoffs. There are at most 374501 slots. At every grouped slot the preceding exponent plus twice its own is at most \(.3745+2\sigma\), by the upper bound for the total and the size of this block; for a singleton use .3745. Subdivide b-slot exponents at mesh \(10^{-12}\). For any nonempty box the same prefix bounds at upper corners are \(<.37451\). This is a fixed finite decomposition, not a practical grid size.

Use [LD4 §1](../../round86/long-divisors/factor-block.md) to clip each slot to \(\Omega\le C_A\log L\) before separation, and to separate the finite product comparisons (including J) with total absolute cost \(L^{O(1)}\). The clipping costs any required log saving with the original weights. After clipping a normalized convolution in any group has bounded coefficients at a fixed log-power cost, also when the order restrictions have been Fourier separated. Empty groups give the unit sequence. Write \(\log d\) as the sum of slot logs. Apart from the indicated restrictions, arbitrary bounded weights on p and products of bounded slot weights may be used.

For a rough SW axis of dyadic length \(N=X^u,\ 2\sigma\le u\le1/3+\sigma\), assign p alone to group 2, and fill the other two groups greedily from the b slots in their original order. Their capacities, with that for p included, are
\[
 x_1=u-\sigma,\qquad x_2=.2501,\qquad x_3=.3746-u+\sigma .
\]
Both free capacities are nonnegative and sum to .3746. On reaching any slot at least one has enough remaining capacity by the square-prefix inequality at the upper corner. Dyadically localize the three modulus products after assignment. If \(Q_i\) are the dyadic scale parameters (lower endpoints), \(Q_i\le X^{x_i}\); take \(Q_i=1/2\) for the singleton 1. The exact exponents controlling (4.15) are
\[
 x_1-u=-10^{-6},\qquad
 2u+x_2+2x_3=.999302,\qquad
 2u+5x_2+2x_3=1.999702 .
\]
These obey \(-\epsilon,1-15\epsilon,2-40\epsilon\) respectively, with spare room for fixed endpoint factors. There is no assumption of arbitrary factorization of p. Each modulus is odd, as required by \(h=\pm2\).

## 3. Restoring the prime input

Here are details to specify the exact scope of the application. They adapt [R19 §§2–4](../../round19/lead/balanced-axis.md) from two prime factors to one. Write \(m=n+h\). Use the discrepancy
\[
 K_d(m)=1_{m\equiv h\bmod d}-1_{(m,d)=1}/\phi(d).
\]
It agrees with the bracket in \(A_c\) on primes since \(d\le X^{.6246}<m\). Before splitting, replace the prime indicator on \(I+h\) by
\(\Lambda(m)1_{P^-(m)\ge z_0}/\log m\), \(z_0=X^{1/(\log L)^3}\). Extra proper powers cost \(X^{1/2+o(1)}\) since \(\sum_d|K_d(m)|\ll \tau(m-h)+L\) over the original support. Insert Heath-Brown's identity
\[
 \Lambda=\sum_{j=1}^3(-1)^{j-1}{3\choose j}
       \mu_{\le (3X)^{1/3}}^{*j}*\mathbf1^{*(j-1)}*\log
              \qquad(m\le 3X),
\]
and impose the same roughness on each variable. This identity follows by expanding the convolution cube of \(\delta_1-\mu_{\le(3X)^{1/3}}*\mathbf1\), which vanishes there. Divide the at most six variables into dyads and then intervals of ratio \(1+L^{-J_0}\). Retain boxes wholly inside the m cut, and freeze \(1/\log m,\log(m-h)\) on them. The endpoint losses come from \(O(XL^{-J_0}+1)\) integers; their weighted cost and the variations are negligible for suitably large fixed \(J_0\) by Cauchy and the fixed divisor moments of \(L^2\tau_6(m)(\tau(m-h)+L)\). At these error steps keep the original modulus coefficients recombined.

If a dyad supplies a medium axis as in §2, it carries a clipped rough \(1,\mu\) or log coefficient. [R5 §2.3](../../round05/repository/prime-support-transfer.md) verifies Def. 4.3, including the auxiliary coprimality test, for this coefficient after normalization. The complementary convolution is at most \(L\tau_5\). In the original sum omit complements with \(\tau_5>L^{C'}\), an arbitrarily small aggregate by the same divisor moments and Markov, taking \(C'\) large. Then normalize, split the complement dyadically, and use §2 and Prop. 4.4 for the two input variables with product of scales \(\asymp X\). All fixed log losses are chosen before the final log-saving exponent in that proposition.

Without a medium axis there are one or two long axes, each free (1 or log, with roughness), since three long variables exceed \(3X\), no Möbius variable is long, and the short product \(a\ll X^{12\sigma}\). Fix the short variables. If \((a,d)>1\) both terms vanish. For one free axis and unit a the unrestricted interval discrepancy is \(O(1+\tau(d))\) by floor counting. For two such axes the unrestricted rectangular discrepancy is \(O(d^{1/2+o(1)})\) by the complete-period removal and Weil argument of [R19 §4](../../round19/lead/balanced-axis.md). Logs cost only fixed powers by partial summation.

Restore roughness on the free axes via successive Bonferroni upper and lower polynomials on primes below \(z_0\), through even order \(2\lceil C''\log L\rceil\) and the next odd order j. Denote the upper by U and the width by E. The error in a two-axis product is at most \(E_1U_2+U_1E_2\), and E alone suffices in one axis. Apply the same comparison also to these nonnegative errors with the absolute original coefficients. Each divisor costs at most \(z_0^j=X^{o(1)}\) in range; nonunits again vanish, units rescale the intervals and residue. Total comparison errors are
\[
 \ll X^{12\sigma+o(1)}\sum_{d\le X^{.6246}}d^{1/2+o(1)}
       \le X^{.94}
\]
for large X. In the principal terms the mass of E on a free dyad of scale V is at most \(O(V(\sum_{\ell<z_0,\ \ell\ {\rm prime}}1/\ell)^j/j!+X^{o(1)})\). Thus it saves any fixed power of L by choosing \(C''\) last, and U has mass \(O(V)\). Drop coprimality only in this nonnegative upper estimate; the product of free scales is \(O(X/a)\), while the remaining harmonic sums on short variables and \(\sum 1/\phi(d)\) cost only fixed log powers. This proves (1). ∎

## 4. A negative test for this particular certificate

If instead \(p\) has exponent in \((.320,.325]\) and b has exponent in \((.270,.290]\) with \(T_2(b)\le X^{.300}\), the absolute values of the earlier margins are not usable. At \(u=.20\), p cannot be put whole in any slot: slot 1 would require \(p<X^{.20}\), slot 2 would require \(.4+5(.320)<2\), and slot 3 would require \(.4+2(.320)<1\). Five axes each at exponent .20 really can occur in the support of the threefold identity (five large variables and one unit), so one cannot cite this proof without a new grouping or a substitute argument.
A stricter test takes \(d>X^{.603}\) as well. At \(p\) exponent .3225 and b exponents .130, .075, .045, .020, .010, .005, .001 the total is .6085 and \(T_2(b)\) has exponent .295. On a sufficiently small open neighborhood the **five entire axes cannot be regrouped** to use (4.15). Indeed suppose their exponent errors from .20 are each below .0001. With no such axis in the SW group, the group consists of at most the unit so \(Q_1\le N/X^\epsilon\) fails. With one, even \(.3998+5(.3224)>2\), and the other slots are still impossible. With two or more, \(u\ge.3998+o(1)\) whereas the first two bounds on the \(Q_i\) imply
\[
 \log_Xd\le x_1+x_2+x_3+o(1)\le 1-u+o(1)\le.6002+o(1),
\]
a contradiction. Here \(x_i\) are the actual dyadic size exponents, allowing \(O(1/L)\) for a unit. To see that the box of input axes is not vacuous, take two truncated Möbius arguments, two free arguments and one log argument to be distinct primes between \(1.005X^{.2}\) and \(1.01X^{.2}\); put the third Möbius argument equal to 1. Their product is strictly in the required shifted dyad when X is large. The **combined** Heath-Brown identity of course vanishes on this composite m. This is a certificate against termwise grouping of whole axes in (4.15), not against recombination, a new factorization, or any estimate for genuine primes.

## 5. Joining a two-divisor ledger

Set \(D_*=\sqrt X\exp(L^{1/4})\). One may append \(\mathcal D\cap(D_*,X^{.532}]\) to the optional rows \(\mathcal E\) of [moving-wall §4](../../round86/long-divisors/moving-wall.md). In its notation the required estimate is
\[
 \sum_{X<n\le2X,\ 2\nmid n}
 \Lambda(n+h)\sum_{d\in\mathcal D\cap(D_*,X^{.532}],\ d\mid n}
    \mu(d)\log(n/d)
 =\int_X^{2X}\sum_{d\in\mathcal D\cap(D_*,X^{.532}]}
    \frac{\mu(d)\log(y/d)}{\phi(d)}\,dy+o(X).
\]
Indeed replace \(\Lambda(n+h)\) by \(P(n+h)\log(n+h)\), costing \(X^{1/2+o(1)}\). Primality here forces odd n, so apply the preceding logarithmic variant. The PNT with log weights, partial summation and \(\sum 1/\phi(d)\ll L\) convert the principal term to that displayed. Interchanging sides only translates the dyad by h and reverses h, with a negligible endpoint correction. This family and the \(T_3\) family are disjoint. Apply both signed estimates before the absolute Maynard estimates on what is left. Do **not** impose independent exclusions on the second modulus inside the Möbius zero-mode proof.

A concrete instance beyond the two Maynard ranges also lies in this intersection: \(p\) at exponent .2500 and b exponents .130, .075, .046, .025, .004. Their sum with p is .530; the square-prefix bound on b is .301. As before sufficiently small fixed open boxes preserve these strict inequalities. The same two-sided row deletion is **not** asserted for \(.532<\log_Xd\le.6246\); that would require a fresh estimate on the overlap of two long arms.
