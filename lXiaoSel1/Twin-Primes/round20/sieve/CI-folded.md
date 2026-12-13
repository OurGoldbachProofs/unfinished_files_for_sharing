# R20 · A clipped two-composite statistic with a paid overlap

**Paper reduction, not a lower bound on the required correlation.** This replaces the weights in [M5](../../community/batch03/M5-switching.md) and [R19](../../round19/lead/balanced-axis.md). It uses two separately controlled transfers of a signed sieve; it does not assume a bilinear estimate for two long moduli. The actual retained statistic is nonnegative. The first-moment upper estimate that inspired the weight is [R16](../../round16/lead/folded-upper.md), not a lower estimate on a two-composite correlation.

## 1. Statement

Use \(V,L,H,[f,g],b_X\) from [M4 §1](../../community/batch03/M4-two-composites.md), with \(V\ge0\) smooth, compactly supported in \((1,2)\), integral one, \(H=S X/L^2\). Put \(m_X(F)=(L/X)\sum_j V(j/X)F(j)\), \(P=1_{\mathbb P}\),
\[
 \alpha=.154,\quad b=.260,\quad
 k(j)=\#\{q\mid j:q\text{ prime},\ X^\alpha<q\le X^b\},\quad
 T(j)=1_{P^-(j)>X^\alpha},\quad E=T(k-2)_+/2.
\]
The k counts **distinct** primes. Define an actual signed sieve W in §2 with \(W\ge T(1-k/2)\), equality on T. Let
\[
 R=W+E-P,\quad D=R(1-T),\qquad U=1_{\{j\ {\rm composite},\ P^-(j)>X^{.4}\}}.
\]
Then R is nonnegative and supported only on composites. On T it equals 1 on composites with \(k=0\), \(1/2\) on those with \(k=1\), and zero elsewhere. In particular \(R=1\) on U. Write
\[
 Z^\circ=[R,R]-[D,D]-[U,U],\qquad
 r_X=m_X(R),\qquad e_X=m_X(E).
\]
The two subtractions remove disjoint supports; they **do not** subtract lower bounds on some unrelated statistics.

There are fixed, X-independent choices of the auxiliary parameters in §2 for which
\[
 \begin{split}
 \limsup e_X&<.035282,\qquad \limsup r_X<2.1335,\\
 \limsup\{Z^\circ-b_X-r_X^2+1-3e_X+e_X^2\}&<.00001.                 \tag{1}
 \end{split}
\]
These hold for all sufficiently refined parameter choices in the **successive** sense of §2. Two sufficient, unproved alternatives for infinitely many twins are
\[
 Z^\circ\ge3.657-o(1)\quad\text{or}\quad
 Z^\circ\ge .805\,r_X^2-o(1)                                      \tag{2}
\]
along an unbounded sequence X, for one such fixed choice. The latter would give \(b_X>.0077\) there eventually. No lower estimate in (2) is claimed.

## 2. The signed sieve, with exact clipping

All construction is performed on the integer j being tested. Use a fixed small cutoff exponent \(\eta>0\), and the **true** indicator \(I_y=1_{P^-(j)>y}\), \(y=X^\eta\). Unless otherwise specified all selected primes in this paragraph exceed y. A Rosser upper (lower) tail on a list of eligible primes means the signed sum of its descending distinct divisor tuples with the odd (even) prefix cube tests, including the empty term 1. Its level exponent is that of the tail alone. The unmodified large polynomial is
\[
 B=A^+_{.6-50\delta}(\alpha)
 -\frac12\sum_{\substack{q\mid j\\X^\alpha<q\le X^b}}
          A^-_{t(u)-{\rm slack}}(\alpha)(j/q),\qquad u=\log_X q,
\]
where the cutoff argument is an upper prime exponent, and \(t(u)=\max(.6-u,\min((1-u)/2,1-5u/2))\). Use the fixed-cell implementation in [R15](../../round15/lead/three-mark-cap.md), with the harmless convention below. The first upper sum is on j. Every prime through \(\alpha\) passes its first cube test. In this term a first label q of exponent \(u\le\alpha\) therefore introduces a negative lower tail through q (strictly below q) at remaining level \(.6-50\delta-u\), with multiplier 1. In the second term the multiplier is \(1/2\); the cutoff is \(\alpha\). There is no common-prime power condition on the marked quotient other than these eligible primes.

For \(\alpha<u\le .2\) ordinarily use the precise old remaining exponent \(.6-50\delta-u\) when \(3u<.6-50\delta\). On an arbitrarily thin fixed strip adjoining .2 from the left, and for all \(.2\le u\le b\), use the detached level \(\min((1-u)/2,1-5u/2)\) reduced by the cell variation and \(50\delta\). This includes **all** marked q, and changes the limiting integral by zero as the strip narrows. The detached routing only requires a residual level strictly above \(1/3\), above \(2\alpha\), and the tests in §3. These hold throughout a small neighborhood of .2 and up to .26.

Use [R16 §§1–4](../../round16/lead/folded-upper.md)'s two improvements to B. For specificity take unions of the strict cells certified by prefix_budget.py at mesh \(1/3000\), subdividing for upper and lower envelopes; on boundaries use the valid baseline. In exponent order \(u>v>w\) of selected labels with \(v<\min(u,\alpha)\), let \(\theta(t)=\min((1+t)/2,1-3t/2)\).
* The upper tail after the first two labels may use total level \(d_1=\max(.6,\theta(u),\theta(u+v))\), subtracting \(u+v\) to obtain the tail level, on the improved cells.
* At the third label, take a higher total level from \(\theta(u+w)\) if \(u+w+2v<\theta(u+w)\), \(\theta(v+w)\) if \(v+w+2u<\theta(v+w)\), or \(\theta(u+v+w)\). Use only certified improvements over \(\max(d_1,u+v+3w)\); subtract \(u+v+w\) for the lower tail. A formerly omitted negative term is allowed only as described in R16.

All new levels use lower cell envelopes and fixed positive slack as there. These two changes are **replacements of admissible minorants or majorants of survival indicators**, not monotonicity assertions. Indeed
\[
 1_{\rm survive}=1-\sum_{p\mid j,\ p\ {\rm eligible}}
                   1_{\rm survive\ below\ p}
\]
by choosing the least eligible factor; apply this identity recursively. The signs of the upper and lower tails are respectively positive and negative. This proves the stated upper inequality for \(W=I_y B_{\rm modified}\). Equality on T holds because all internal large survival tests encounter no eligible prime there. Thus E corrects only the negative overshoot and R has exactly the support stated in §1. On inputs not passing the actual small presieve all three functions W,E,R vanish, on our dyadic range.

**Order of choices.** Refine the fixed closed interior cells supporting the certified gains and the baseline partition, shrinking any boundary exclusions. Take \(0<\delta<10^{-5}\) small relative to the strict margins; reduce levels as above. Take an integer \(K\ge50\) sufficiently large with \(\eta=\delta/K^2\). Evaluate means and discrepancies as X tends to infinity at fixed choices. Then send K to infinity, then \(\delta\) to zero, and finally refine the fixed cells and remove the strip near .2. If a certified third-level cell is subdivided differently from a second-level cell, take their common refinement, keeping the telescoping comparison in R16. The limiting estimates below refer to these iterated limits, not to a uniform approximation at changing parameters.

## 3. A transfer lemma for rough inputs, including the signed sieve itself

Write \(g_X=m_X(W)\). We need
\[
     [F,W]=m_X(F)g_X+\mathrm{err},\qquad
     [W,F]=m_X(F)g_X+\mathrm{err}
              \qquad(F=P,E,W).                                    \tag{3}
\]
Here and in §§3–5 each err has limsup in absolute value tending to zero as K tends to infinity at fixed earlier choices. We also use the same argument for a marked **upper** term against E below. We justify this claim for the actual signed lists above.

**Moduli.** For a large tuple in the old upper support or with the first q inserted into the upper support, use [R5 §2.1](../../round05/repository/prime-support-transfer.md), based on [Pascadi v2, Props. 4.4 and 5.2](https://arxiv.org/html/2505.00653v2#S4). If the first q is detached or a group of up to three labels is selected by the improvements, put their product of exponent t in slot 2. The remaining square-prefix list has residual capacity \(x=\min((1-t)/2,1-5t/2)\) reduced by \(50\delta\) and cell variations. For an isolated unmarked first prime its square test is ensured by the strict restrictions in §2. For an upper tail each prefix satisfies the square test from the odd cube tests. For a lower tail its first factor fits since twice its exponent is strictly below the residual level, and then use the even tests. At a compact improved cell \(x>1/3\) with slack; the isolated first-q cases have \(x\ge .35\). For an axis of exponent \(2\delta\le\rho\le1/3+\delta\), split greedily in slots 1 and 3 of exponent capacities \(\rho-\delta\) and \(x-50\delta-\rho+\delta\), using the frozen upper endpoint of t for x, and choosing \(\delta\) small enough for both nonnegative. Append the small modulus of exponent \(\le\delta/10\) in slot 1. The other tests use \(2x+t\le1,\ 2x+5t\le2\) with fixed slack after the reductions. Total level never exceeds \(5/8\). The same placements hold for unsigned expansions. Freeze each assignment on a dyadic witness; the [R2 §4](../../round02/repository/pascadi-upper.md) finite Fourier argument separates ordered and prefix tests. Each crossed comparison has integer products and a fixed cutoff after the cell choices. The recombined coefficient is bounded independently of X because descending positions and the small part are determined by their primes. For fixed \(\eta\) the list lengths and Fourier log powers are fixed.

**Inputs.** At fixed \(\eta\) each of P,E,W and their absolute values is a bounded function of the ordered list of prime factors above y, with at most \(2/\eta\) factors, vanishing unless the input is y-rough. On those lists only a fixed finite collection of monomial comparisons and order tests occurs. Use the distinct increasing prime boxes of [M5 §3](../../community/batch03/M5-switching.md); the multiplicative mesh \(1+L^{-J}\) may be taken with J arbitrarily large and fixed. Repetitions cost \(O_\eta(X/y)\). Boundaries have \(O_\eta(X(L^{-J}+1/y))\) support by freezing all but one participating prime, summing the interval length plus one and using the bounded prime harmonic mass. In a discrepancy sum with the **recombined** original modulus coefficients the absolute loss is negligible by Cauchy and divisor moments, since the pointwise kernel is \(O_\eta(\tau(j\pm2)+L)\). The smooth weight can be frozen on each rectangle. The retained inputs are therefore constant multiples of genuine prime-product boxes, including for \(F=W\).

If an individual true prime has dyadic exponent in \([2\delta,1/3+\delta]\), use it as the medium Siegel–Walfisz axis. If not but the combined small coordinates below \(2\delta\) reach \(2\delta\), greedily group enough of them into a product of exponent in \([2\delta,4\delta+o(1)]\). One can use the scales of the lower dyadic endpoints for these decisions and dyadically subdivide the products. The product is SW by [R17 §1](../../round17/repository/product-refund.md): hold all but one true prime fixed and apply prime SW on the remaining interval. Its scale is at least \(X^{\eta-o(1)}\); \(\eta\) is fixed. There is no restriction requiring a single least prime to exceed \(X^{2\delta}\).

Otherwise the entire small product is \(O_\eta(X^{2\delta})\) and at most two true primes are long. On each of the latter perform the HB3 decomposition of [R19 §§2–4](../../round19/lead/balanced-axis.md) imposing \(P^-\ge X^{1/(\log L)^3}\). Proper powers and repeated powers of factors have support \(O_{\eta}(X^{1-c})\) for fixed \(c>0\) by the reciprocal-power bound there. The original prime-product coordinates lie in fixed multiplicative intervals; after the HB expansions each of these interval restrictions becomes a product cut. Subdivide **again** at mesh \(1+L^{-J'}\) with \(J'\) chosen sufficiently large after J and the fixed list lengths. Clipping losses are controlled by the same boundary interval counts on integer products, now with fixed divisor moments as in R19 §2. This order absorbs even the total over the original prime boxes. One may bound the loss from a long-prime interval edge by \(O(XL^{-J'}+X^{1-c})\) before divisor factors by counting its integer products, uniformly per original box. Any medium HB axis is rough SW by R5 §2.3. Its bounded-divisor-power complement is truncated with the same moment argument as R19 §3, taking the threshold log exponent after all box counts. Contributions with no such axis have only one or two long, free variables (optional logarithms); the other product is \(O_\eta(X^{26\delta})\) since at most twelve HB variables were introduced. For one long axis the interval discrepancy costs \(O(d^{o(1)})\) per modulus. For two use the rectangular completion in R19 §4 at \(O(d^{1/2+o(1)})\), with both nonnegative Bonferroni errors as there. After summing the short product and all \(d\le X^{5/8}\), the larger cost is \(O(X^{15/16+26\delta+o(1)})=o(XL^{-A})\) for every fixed A. Thus every retained input permits the required discrepancy transfer, for either fixed sign of the shift.

**Means.** To insert \(I_y\) use the [R11 §2](../../round11/sieve/fixed-double-rough.md) upper approximation and unsigned error at order K. The small label is below \(X^{(4K+6)\eta}<X^{\delta/10}\) for \(K\ge50\). For the large coefficients \(\lambda_d\) in W we have
\[
       \sum_d|\lambda_d|/d\ll1/\eta.
\]
Indeed either the first selected prime is through \(\alpha\) or it is the marked larger prime; it is necessarily the largest, the remaining positions are decreasing, and the final prefix decisions are single choices. Thus coefficients have modulus at most 1 after recombination. Mertens gives the estimate. The small relative error is \(\Delta_K\) of [M6 §2](../../community/batch03/M6-exact-low-factors.md), with densities \(1/p\) for an integer mean and \(1/(p-1)\) for the progression transfer on odd primes. Integer rounding at level \(X^{5/8}\) is negligible. Applying the same integer comparison to the unsigned polynomial proves \(m_X(|W|)\ll\eta^{-2}\) in limsup. For the transfer, after recombination remove any large prime common to the original input at cost \(O_\eta(L/y)\) per input by M5 §3, and replace \(1/(p-1)\) by \(1/p\) only above y. These corrections are negligible at each fixed K. The main multiplier is the same as the single integer mean by Mertens, after the S factor in H and oddness in the integer mean. For signed F the absolute error is bounded by the small error polynomial times \(|F|\) and the unsigned large polynomial, all covered by the same transfer. In limsup it is \(O(\Delta_K\eta^{-4})\), tending to zero as required. This proves (3) without treating any unstructured two-modulus error or using a prime-pair hypothesis.

## 4. Remaining costs

In the iterated limits of §2 the signed first moment obeys
\[
 g_X\le 3.745996-\tfrac12(1.233344)-.0311498049+o_{\rm par}(1)
          <3.0982+o_{\rm par}(1).                                   \tag{4}
\]
The first two numbers are the **separate** upper and lower main coefficients U and M of [R15](../../round15/lead/three-mark-cap.md), not its final estimate on shifted primes. The cost here uses the large polynomials with the true small indicator; the principal multiplier is exactly the integer one by §3. The improvement is the ordinary plus half-marked two-step correction of [R16 §§3–4](../../round16/lead/folded-upper.md). Its old-tail evaluations by fixed-presieve first-failure integrals apply to the same large coefficients. For fixed cells and slack, \(\eta\to0\) via K. Only afterwards do the slack and cell widths vanish. The strip at .2 costs \(o_{\rm par}(1)\) since the limiting residual functions there are bounded and the strip shrinks. Even deleting all the refined changes gives \(g_X<3.13+o_{\rm par}(1)\), useful for auditing the improvement separately.

For E use the unweighted triple integral in [R15 §Charging the multiple counts](../../round15/lead/three-mark-cap.md). It bounds the ordinary \(X/L\)-normalized mass of \(T(k-2)_+\) by \(3/10\) times its displayed **integral cap**, since the factor \(10/3\) was inserted only for the sieve at the opposite prime. This is not an inference from an inequality on actual shifted hits. Equivalently the simplex prefactor \(10/18\) becomes \(1/12\) with the extra half in E. PNT with the smooth normalized weight gives the same simplex integral. Hence
\[
                 \limsup e_X \le (3/20)\cdot.235212<.035282.         \tag{5}
\]

We pay the genuinely double correction using a marked upper estimate, not independence:
\[
 [E,E]\ \le\ \tfrac13 [E,Tk]
 \ \le\ \left(\frac{2}{3\cdot.35}\log\frac{.260}{.154}
                  +o_{\rm par}(1)\right)e_X+\mathrm{err}
 \ \le\ e_X+\mathrm{err}.                                           \tag{6}
\]
For the first inequality \(k\le6\) on T, so \((k-2)_+/2\le k/3\). For the second, mark q on the right and upper-sieve its quotient through \(\alpha\), imposing the small presieve exactly. Use the detached slot 2 for **every** \(u\in(\alpha,b]\), taking \(x=\min((1-u)/2,1-5u/2)\ge .35>1/3\) for the unmarked list. The square-prefix proof of §3 works also for \(u<.2\) since \(2x+u\le1,\ 2x+5u\le2\) still hold. Only the true fixed prime-product boxes of E are needed, and a least factor has exponent at most \(1/4+o(1)\) because three marks cannot exhaust the input. The denominator never has a common mark with an unmarked prime as q is above \(\alpha\); a repeat of q in the quotient is allowed. Since \(2<x/\alpha<3\), the limiting upper multiplier is \(2/x\le2/.35\) as in R16. Integrate \(du/u\) over the mark, with no further symmetry divisor. The displayed numerical coefficient is less than .998, so there is strict slack for fixed choices. The bracket in (6) is an overlap internal to this test, not a second subtraction from a prime cap.

## 5. What the signed expansion pays

Write \(R=W+E-P\) only once in each coordinate. By (3) and \(m_X(P)=1+o(1)\),
\[
 [R,R]=b_X+g_X^2-2g_X+2g_Xe_X+[E,E]-[E,P]-[P,E]+\mathrm{err}.
\]
The last two terms have favorable signs. Since \(r_X=g_X+e_X-1+o(1)\), the first three terms after \(b_X\) equal \(r_X^2-1+2e_X-e_X^2+o(1)\). Apply (6) and remove the two nonnegative blocks from the left. This proves (1) by choosing fixed parameters sufficiently close to the iterated bounds, with total errors below .00001. In particular for such a choice
\[
 b_X\ \ge\ Z^\circ-r_X^2+.89538+o(1).
\]
The numerical comparisons in (2) use the same real \(r_X\) in both formulas. Without the improvements in (4) one may instead use \(r_X<2.166\) eventually; the first line of (2) then needs a larger constant, but \(Z^\circ\ge .81\,r_X^2-o(1)\) still suffices.

For a diagnostic only, under products of ordinary single masses we delete \(m_X(D)^2+m_X(U)^2\). The latter mass tends to \(\log(3/2)\). From semiprimes alone the part of R on T has mass at least
\[
 c_*=\log(.74/.26)+\tfrac12\log\frac{.26\cdot.846}{.154\cdot.74}>1.3747.
\]
Thus \(m_X(D)\le r_X-c_*+o(1)\). For \(1.3747\le r\le2.1335\), the quotient \(1-((r-1.3747)^2+\log^2(3/2))/r^2\) exceeds .837 by checking the two endpoints (concavity in \(1/r\)). This is **not** a prediction for genuine integers. It only confirms the threshold in (2) is not above the independent-product value. The degree of clipping changes both observable and gate; the reduction is not an additive gain of 0.84 on [R19](../../round19/lead/balanced-axis.md). The true lower estimates (2) are open.
